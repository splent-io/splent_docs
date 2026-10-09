---
layout: default
title: Template hooks
parent: Extensibility
grand_parent: Foundations
permalink: /foundations/extensibility/template-hooks
nav_order: 1
---

# Template hooks
{: .no_toc }

Named insertion points where features inject HTML at runtime. A feature registers a callback and the template renders it. No file modifications needed.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Two levels

| Level | Declared in | Example |
|-------|------------|---------|
| **Product hooks** | Product's `pyproject.toml` + `base_template.html` | `layout.navbar.authenticated` |
| **Inter-feature hooks** | A feature's own templates | `notes.create.form_extra` |

Both use the same API. The only difference is where the slot lives.

---

## Product layout hooks

The product's `base_template.html` declares hook slots. Features register callbacks for these slots.

The hooks are listed in the product's `pyproject.toml`.

```toml
[tool.splent.layout]
base_template = "base_template.html"
hooks = [
    "layout.head.css",
    "layout.sidebar.top",
    "layout.anonymous_sidebar",
    "layout.authenticated_sidebar",
    "layout.sidebar.authenticated.items",
    "layout.navbar.anonymous",
    "layout.navbar.authenticated",
    "layout.footer",
    "layout.scripts",
]
```

### The 9 standard hooks

| Hook | Location in layout | Typical use |
|------|--------------------|-------------|
| `layout.head.css` | `<head>` | Feature-specific CSS |
| `layout.sidebar.top` | Sidebar, above the first section | Home link (the `public` feature registers it) |
| `layout.anonymous_sidebar` | Sidebar (logged out) | Login/signup links |
| `layout.authenticated_sidebar` | Sidebar (logged in) | Logout link |
| `layout.sidebar.authenticated.items` | Sidebar (logged in, below main items) | Edit profile, settings |
| `layout.navbar.anonymous` | Navbar (logged out) | Sign in button |
| `layout.navbar.authenticated` | Navbar (logged in) | User name, avatar |
| `layout.footer` | Footer | Footer links |
| `layout.scripts` | Before `</body>` | Feature-specific JS |

### How the template renders hooks

{% raw %}
```html
{% for hook in get_template_hooks("layout.navbar.authenticated") %}
    {{ hook() | safe }}
{% endfor %}
```
{% endraw %}

`JinjaManager` registers `get_template_hooks` as a Jinja global during app initialization.

### Registering a hook

```python
# splent_feature_auth/hooks.py
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template

def navbar_anonymous():
    return render_template("hooks/navbar_anonymous.html")

register_template_hook("layout.navbar.anonymous", navbar_anonymous)
```

### Multiple features, same hook

Hooks are **additive**. Both `auth` and `profile` can register for `layout.navbar.authenticated`. Both execute sorted by their `order` argument (default `100`), and in feature load order (UVL-determined) among equal orders. The HTML is concatenated.

---

## Inter-feature hooks

Product hooks live in the product layout. Inter-feature hooks live in a **feature's own templates**. They let other features inject UI into a base feature.

### The pattern

1. **Base feature** declares a slot in its template.

{% raw %}
```html
{% for hook in get_template_hooks("notes.create.form_extra") %}
    {{ hook() | safe }}
{% endfor %}
```
{% endraw %}

2. **Another feature** registers a callback.

```python
register_template_hook("notes.create.form_extra", tags_form_field)
```

If no feature registers for a slot, it renders nothing. Filling a slot needs no refinement declaration. It is composition, and any number of features can fill the same slot. See [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose).

### Passing context to hooks

Hook callbacks can receive arguments.

{% raw %}
```html
{% for note in notes %}
    <h5>{{ note.title }}</h5>
    {% for hook in get_template_hooks("notes.index.note_extra") %}
        {{ hook(note) | safe }}
    {% endfor %}
{% endfor %}
```
{% endraw %}

```python
def note_tag_badges(note):
    tags = note.get_tags_list()
    if not tags:
        return ""
    return render_template("hooks/note_tag_badges.html", tags=tags)

register_template_hook("notes.index.note_extra", note_tag_badges)
```

### Making form hooks work end-to-end

When a hook injects a form field, the base feature's route passes extra data through.

```python
FORM_BASE_FIELDS = {"title", "content"}

@notes_bp.route("/notes/create", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()
        extra = {k: v for k, v in request.form.items() if k not in FORM_BASE_FIELDS}
        notes_service.create(user_id=current_user.id, title=title, content=content, **extra)
```

The base route doesn't know about tags. It just passes extra form data through. Remove the refinement and `**extra` is empty.

### Bundle registration via `layout.scripts`

Features register their compiled JS bundles through the `layout.scripts` hook.

```python
def auth_scripts():
    return render_template("hooks/scripts.html")

register_template_hook("layout.scripts", auth_scripts)
```

Adding or removing a feature automatically adds or removes its JS, with no manual edits needed.

### Hook naming convention

Use dot-separated names of the form `feature.view.slot`.

| Hook name | Where it renders |
|-----------|-----------------|
| `notes.index.before_list` | Above the notes list |
| `notes.create.form_extra` | Extra fields in the create form |
| `auth.login.form_footer` | Below the login form |
| `layout.sidebar.authenticated.items` | Product sidebar items |

Product-level hooks start with `layout.`. Feature-level hooks start with the feature's short name.

### Slots with a fallback (`render_template_hooks`)

Sometimes a page has its own default markup for a slot and only wants to
step aside when a feature contributes something. Iterating
`get_template_hooks` cannot tell an empty contribution from an absent one, so
the framework also exposes `render_template_hooks(name)`. It calls every hook
of the slot and returns their joined output as one `Markup` string. Empty
means nobody rendered anything (no feature registered, or every registered
hook returned `""` for this page).

{% raw %}
```jinja
{% set hero = render_template_hooks("home.hero") %}
{% if hero %}{{ hero }}{% else %}…the page's own hero…{% endif %}
```
{% endraw %}

The home page of `splent_feature_public` uses this for `home.hero` (the
`editions` feature renders the current edition there) next to the additive
`home.section` slot. Both are inferred into the feature contract by
`feature:contract`, which recognises `render_template_hooks(...)` as well as
`get_template_hooks(...)`.

### Slots a content feature opens

`splent_feature_events` opens slots on its own pages so other features can
add to them instead of copying its templates.

| Slot | Page | How it is rendered |
|------|------|--------------------|
| `events.list.title` | `events/list.html` | Fallback. Replaces the leading text of the page title |
| `events.list.hero` | `events/list.html` | Fallback. Replaces the whole hero block |
| `events.list.content` | `events/list.html` | Fallback. Replaces the whole content block |
| `events.detail.before_meta` | `events/detail.html` | Per event, `hook(event)`, above the meta row |
| `events.admin.list.actions` | `events/admin/list.html` | Additive header buttons next to **+ Add event** |
| `events.admin.list.event_meta` | `events/admin/list.html` | Per row, `hook(e)`, at the end of the meta line |
| `events.admin.form.fields` | `events/admin/form.html` | `hook(event)` after the Kind field, `event` is `None` on create |

When nobody contributes, or every callback returns an empty string, the pages
render exactly as before. The per-event slots use the pattern below, which
also tolerates a callback that returns `None`.

{% raw %}
```jinja
{% for hook in get_template_hooks("events.detail.before_meta") %}
    {{ (hook(event) or "") | safe }}
{% endfor %}
```
{% endraw %}

`splent_feature_editions` fills all seven to show the current edition's
programme, the edition of each event and the edition selector in the admin
form.

### Hook replacement

| Function | Behavior | Use case |
|----------|----------|----------|
| `register_template_hook(name, func)` | **Additive**, appends | Any feature contributes to a slot |
| `replace_template_hook(name, func)` | Removes the callbacks **the caller's base** registered in the slot, keeps everyone else's, then adds `func` | A refiner replaces what its base puts there |

Each callback remembers the feature that registered it (the feature whose code
calls `register_template_hook` or `replace_template_hook`). A replacement
follows these rules.

- The caller must be a refiner that lists the slot in
  `[tool.splent.refinement.overrides] hooks`, otherwise startup stops with
  `FeatureError`. Only one refiner of a base may replace a given slot.
- A replacement asked for while the features are loading (any `hooks.py`
  runs then) waits until every feature has loaded, so the base's callbacks
  are already there. The new callback takes the place of the call in the
  render order.
- A declared hook override that is never applied logs a WARNING at startup,
  since the base's callbacks then stay in the slot.
- A call from a feature that is not in the product is ignored with a
  WARNING. A call from outside any feature (the product's own code, a test,
  a script) still replaces the whole slot.

{: .warning }
> Prefer filling a slot to replacing it. A replacement claims the slot for one refiner of the base, while any number of features can add to it.

---

## See also

- [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose). When a slot is enough
- [Refinement](/foundations/extensibility/refinement). How features override other features
- [Extension points](/foundations/extensibility/extension-points). Declaring what can be overridden
- [`feature:xray`](/cli/feature/xray). Visualize hook usage
