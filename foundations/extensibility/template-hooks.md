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

A hook is a named slot in a template. Features register callbacks for it, and the template renders whatever they return, so a feature adds UI to a page without editing the page's file.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## How a slot fills

<figure class="splent-figure">
<svg viewBox="0 0 760 236" role="img" aria-labelledby="th-fig-title">
  <title id="th-fig-title">Three features fill the home.section slot of the public homepage</title>
  <defs>
    <marker id="th-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">FEATURES REGISTER</text>
  <text x="290" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">THE TEMPLATE RENDERS</text>
  <text x="560" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">THE PAGE</text>

  <rect x="20" y="40" width="210" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="36" y="61" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_events</text>
  <text x="36" y="80" font-size="11" fill="var(--fg-muted)">hooks.py, order=20</text>

  <rect x="20" y="104" width="210" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="36" y="125" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_partners</text>
  <text x="36" y="144" font-size="11" fill="var(--fg-muted)">hooks.py, order=30</text>

  <rect x="20" y="168" width="210" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="36" y="189" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_media</text>
  <text x="36" y="208" font-size="11" fill="var(--fg-muted)">hooks.py, order=40</text>

  <path d="M 232 66 C 258 66, 262 112, 286 118" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#th-arrow)"/>
  <line x1="232" y1="130" x2="286" y2="130" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#th-arrow)"/>
  <path d="M 232 194 C 258 194, 262 148, 286 142" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#th-arrow)"/>

  <rect x="290" y="70" width="220" height="120" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="306" y="94" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">public/index.html</text>
  <text x="306" y="124" font-size="14" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">home.section</text>
  <text x="306" y="152" font-size="12" fill="var(--fg)">every callback, by order,</text>
  <text x="306" y="170" font-size="12" fill="var(--fg)">then by feature load order</text>

  <line x1="512" y1="130" x2="556" y2="130" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#th-arrow)"/>

  <rect x="560" y="40" width="180" height="180" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="576" y="62" font-size="12" font-weight="600" fill="var(--fg-strong)">The homepage</text>
  <rect x="576" y="74" width="148" height="20" rx="4" fill="var(--fg-muted)" fill-opacity="0.18"/>
  <text x="650" y="88" text-anchor="middle" font-size="11" fill="var(--fg-muted)">its own content</text>
  <rect x="576" y="104" width="148" height="30" rx="4" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="650" y="123" text-anchor="middle" font-size="12" fill="var(--fg)">Events</text>
  <rect x="576" y="140" width="148" height="30" rx="4" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="650" y="159" text-anchor="middle" font-size="12" fill="var(--fg)">Partners</text>
  <rect x="576" y="176" width="148" height="30" rx="4" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="650" y="195" text-anchor="middle" font-size="12" fill="var(--fg)">Latest photos</text>
</svg>
<figcaption>The homepage knows only the slot's name. A product without one of these features simply renders one section fewer.</figcaption>
</figure>

| Level | Slot lives in | Example |
|-------|---------------|---------|
| **Product hooks** | The product's `base_template.html`, listed in its `pyproject.toml` | `layout.navbar.authenticated` |
| **Inter-feature hooks** | A feature's own templates | `home.section`, `notes.create.form_extra` |

Both use the same API. Only the place of the slot differs.

---

## Product layout hooks

The product's `base_template.html` declares the slots, and its `pyproject.toml` lists them.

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
| `layout.head.css` | `<head>` | Feature CSS |
| `layout.sidebar.top` | Sidebar, above the first section | Home link (the `public` feature registers it) |
| `layout.anonymous_sidebar` | Sidebar, logged out | Login and signup links |
| `layout.authenticated_sidebar` | Sidebar, logged in | Logout link, admin screens |
| `layout.sidebar.authenticated.items` | Sidebar, logged in, below the main items | Edit profile, settings |
| `layout.navbar.anonymous` | Navbar, logged out | Sign in button |
| `layout.navbar.authenticated` | Navbar, logged in | User name, avatar |
| `layout.footer` | Footer | Footer links |
| `layout.scripts` | Before `</body>` | Feature JavaScript bundles |

The six slots of the sidebar and the navbar are menu slots, on their way out. Features declare their entries in the [menu registry](/framework/menus-and-shells#menu-entries) and keep these hooks for one more minor, and a shell draws the registry or the menu slots, never both (see [From menu slots to the registry](/framework/menus-and-shells#from-menu-slots-to-the-registry)). A shell that draws the registry keeps `layout.head.css`, `layout.footer` and `layout.scripts`, and adds `layout.header.menu`, `layout.navbar.items` and `layout.navbar.user` (see [What the application shell provides](/framework/menus-and-shells#what-the-application-shell-provides)).

### Rendering a slot

{% raw %}
```html
{% for hook in get_template_hooks("layout.navbar.authenticated") %}
    {{ hook() | safe }}
{% endfor %}
```
{% endraw %}

`JinjaManager` registers `get_template_hooks` as a Jinja global when the app starts.

### Registering a callback

```python
# splent_feature_auth/hooks.py
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template

def navbar_anonymous():
    return render_template("hooks/navbar_anonymous.html")

register_template_hook("layout.navbar.anonymous", navbar_anonymous)
```

Hooks are **additive**. Any number of features can register for one slot. Callbacks run sorted by their `order` argument (default `100`), then in feature load order, and their HTML is concatenated.

Features add their compiled JavaScript the same way, through `layout.scripts`, so adding or removing a feature adds or removes its bundle with no manual edit.

```python
def auth_scripts():
    return render_template("hooks/scripts.html")

register_template_hook("layout.scripts", auth_scripts)
```

---

## Inter-feature hooks

A feature opens a slot in its own template, and other features fill it.

{% raw %}
```html
{% for hook in get_template_hooks("notes.create.form_extra") %}
    {{ hook() | safe }}
{% endfor %}
```
{% endraw %}

```python
register_template_hook("notes.create.form_extra", tags_form_field)
```

A slot nobody fills renders nothing. Filling a slot is composition and needs no refinement declaration. See [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose).

### Passing context

Callbacks can receive arguments.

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

### Form fields from a hook

When a hook injects a form field, the base route passes the extra data through.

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

The base route knows nothing about tags. Without the refinement, `**extra` is empty.

### Naming

Use dot-separated names, `feature.view.slot`. Product hooks start with `layout.`, feature hooks with the feature's short name.

| Hook name | Where it renders |
|-----------|------------------|
| `notes.index.before_list` | Above the notes list |
| `notes.create.form_extra` | Extra fields in the create form |
| `auth.login.form_footer` | Below the login form |
| `layout.sidebar.authenticated.items` | Product sidebar items |

### Slots with a fallback

A page that has its own markup for a slot, and steps aside only when a feature contributes, uses `render_template_hooks(name)`. It calls every callback of the slot and returns their joined output as one `Markup` string, empty when nobody rendered anything.

{% raw %}
```jinja
{% set hero = render_template_hooks("home.hero") %}
{% if hero %}{{ hero }}{% else %}…the page's own hero…{% endif %}
```
{% endraw %}

The homepage of `splent_feature_public` uses it for `home.hero`, which `editions` fills with the current edition, next to the additive `home.section`. `feature:contract` infers both `render_template_hooks(...)` and `get_template_hooks(...)` slots into the contract.

### Slots a content feature opens

`splent_feature_events` opens slots on its own pages, so other features add to them instead of copying its templates.

| Slot | Page | How it is rendered |
|------|------|--------------------|
| `events.list.title` | `events/list.html` | Fallback. Replaces the leading text of the page title |
| `events.list.hero` | `events/list.html` | Fallback. Replaces the whole hero block |
| `events.list.content` | `events/list.html` | Fallback. Replaces the whole content block |
| `events.detail.before_meta` | `events/detail.html` | Per event, `hook(event)`, above the meta row |
| `events.admin.list.actions` | `events/admin/list.html` | Additive header buttons next to **+ Add event** |
| `events.admin.list.event_meta` | `events/admin/list.html` | Per row, `hook(e)`, at the end of the meta line |
| `events.admin.form.fields` | `events/admin/form.html` | `hook(event)` after the Kind field, `event` is `None` on create |

When nobody contributes, or every callback returns an empty string, the pages render their own markup. The per-event slots use this pattern, which also tolerates a callback that returns `None`.

{% raw %}
```jinja
{% for hook in get_template_hooks("events.detail.before_meta") %}
    {{ (hook(event) or "") | safe }}
{% endfor %}
```
{% endraw %}

`splent_feature_editions` fills all seven, with the current edition's programme, the edition of each event and the edition selector of the admin form.

### Hook replacement

| Function | Behaviour | Use case |
|----------|-----------|----------|
| `register_template_hook(name, func)` | **Additive**, appends | Any feature contributes to a slot |
| `replace_template_hook(name, func)` | Removes the callbacks **the caller's base** registered in the slot, keeps everyone else's, then adds `func` | A refiner replaces what its base puts there |

Each callback remembers the feature whose code registered it. A replacement follows these rules.

- The caller must be a refiner that lists the slot in `[tool.splent.refinement.overrides] hooks`, or startup stops with `FeatureError`. Only one refiner of a base may replace a given slot.
- A replacement asked for while the features are loading (any `hooks.py` runs then) waits until every feature has loaded, so the base's callbacks are there to replace. The new callback takes the place of the call in the render order.
- A declared hook override that is never applied logs a WARNING at startup, since the base's callbacks stay in the slot.
- A call from a feature that is not in the product is ignored with a WARNING. A call from outside any feature (the product's own code, a test, a script) replaces the whole slot.

{: .warning }
> Prefer filling a slot to replacing it. A replacement claims the slot for one refiner of the base, while any number of features can add to it.

---

## See also

- [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose). When a slot is enough
- [Refinement](/foundations/extensibility/refinement). How features override other features
- [Extension points](/foundations/extensibility/extension-points). Declaring what can be overridden
- [`feature:xray`](/cli/feature/xray). Visualise hook usage
