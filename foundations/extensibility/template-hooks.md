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

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Introduction

A hook is a named slot in a template. Features register callbacks for it, and the template renders whatever they return, so your feature adds UI to a page without editing the page's file.

{% raw %}
```html
{% for hook in get_template_hooks("notes.create.form_extra") %}
    {{ hook() | safe }}
{% endfor %}
```
{% endraw %}

```python
# hooks.py of another feature
from splent_framework.hooks.template_hooks import register_template_hook

register_template_hook("notes.create.form_extra", tags_form_field)
```

A slot nobody fills renders nothing.

---

## How a slot fills
{: #how-a-slot-fills }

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
  <text x="36" y="61" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_shop</text>
  <text x="36" y="80" font-size="11" fill="var(--fg-muted)">hooks.py, order=20</text>

  <rect x="20" y="104" width="210" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="36" y="125" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_notes</text>
  <text x="36" y="144" font-size="11" fill="var(--fg-muted)">hooks.py, order=30</text>

  <rect x="20" y="168" width="210" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="36" y="189" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_gallery</text>
  <text x="36" y="208" font-size="11" fill="var(--fg-muted)">hooks.py, order=40</text>

  <path d="M 232 66 C 258 66, 262 112, 286 118" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#th-arrow)"/>
  <line x1="232" y1="130" x2="286" y2="130" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#th-arrow)"/>
  <path d="M 232 194 C 258 194, 262 148, 286 142" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#th-arrow)"/>

  <rect x="290" y="70" width="220" height="120" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="306" y="94" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">home/index.html</text>
  <text x="306" y="124" font-size="14" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">home.section</text>
  <text x="306" y="152" font-size="12" fill="var(--fg)">every callback, by order,</text>
  <text x="306" y="170" font-size="12" fill="var(--fg)">then by feature load order</text>

  <line x1="512" y1="130" x2="556" y2="130" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#th-arrow)"/>

  <rect x="560" y="40" width="180" height="180" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="576" y="62" font-size="12" font-weight="600" fill="var(--fg-strong)">The homepage</text>
  <rect x="576" y="74" width="148" height="20" rx="4" fill="var(--fg-muted)" fill-opacity="0.18"/>
  <text x="650" y="88" text-anchor="middle" font-size="11" fill="var(--fg-muted)">its own content</text>
  <rect x="576" y="104" width="148" height="30" rx="4" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="650" y="123" text-anchor="middle" font-size="12" fill="var(--fg)">Shop</text>
  <rect x="576" y="140" width="148" height="30" rx="4" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="650" y="159" text-anchor="middle" font-size="12" fill="var(--fg)">Latest notes</text>
  <rect x="576" y="176" width="148" height="30" rx="4" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="650" y="195" text-anchor="middle" font-size="12" fill="var(--fg)">Latest photos</text>
</svg>
<figcaption>The homepage knows only the slot's name. A product without one of these features simply renders one section fewer.</figcaption>
</figure>

Hooks add up. Any number of features can register for one slot. Callbacks run sorted by their `order` argument (default `100`), then in feature load order, and their HTML is joined.

```python
register_template_hook("home.section", latest_notes, order=30)
```

Slots live in two places, with the same API.

| Level | Slot lives in | Example |
|-------|---------------|---------|
| Product hooks | The product's `base_template.html` | `layout.scripts` |
| Feature hooks | A feature's own templates | `home.section`, `notes.create.form_extra` |

---

## Filling the product's layout
{: #product-layout-hooks }

The product's `base_template.html` renders the layout slots, and its `pyproject.toml` lists them.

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

A feature adds its compiled JavaScript through `layout.scripts`, so adding or removing the feature adds or removes its bundle.

```python
def notes_scripts():
    return render_template("hooks/scripts.html")

register_template_hook("layout.scripts", notes_scripts)
```

{: .note }
> Declare menu entries in the [menu registry](/framework/menus-and-shells#menu-entries) rather than in the sidebar and navbar slots. A shell draws the registry or the menu slots, never both. See [What the application shell provides](/framework/menus-and-shells#what-the-application-shell-provides).

---

## Opening a slot in your feature
{: #inter-feature-hooks }

Render `get_template_hooks(name)` where other features may add something. Name the slot `feature.view.slot`, starting with your feature's short name.

### Passing context
{: #passing-context }

Callbacks can take arguments.

{% raw %}
```html
{% for note in notes %}
    <h5>{{ note.title }}</h5>
    {% for hook in get_template_hooks("notes.index.note_extra") %}
        {{ (hook(note) or "") | safe }}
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

`or ""` tolerates a callback that returns `None`.

### Accepting form fields from a hook
{: #form-fields-from-a-hook }

When a hook injects a form field, the base route passes the extra data through without knowing it.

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

Without a feature filling the slot, `extra` is empty.

### Keeping your own markup until a feature fills the slot
{: #slots-with-a-fallback }

`render_template_hooks(name)` calls every callback and returns their joined output as one `Markup` string, empty when nobody rendered anything.

{% raw %}
```jinja
{% set hero = render_template_hooks("home.hero") %}
{% if hero %}{{ hero }}{% else %}…the page's own hero…{% endif %}
```
{% endraw %}

`feature:contract` records the slots you open with either function in your contract.

---

## Replacing a base's callbacks
{: #hook-replacement }

A refiner can swap what its base puts in a slot.

```python
from splent_framework.hooks.template_hooks import replace_template_hook

replace_template_hook("layout.navbar.authenticated", navbar_with_coupon_badge)
```

It removes the callbacks the caller's base registered there, keeps everyone else's, and adds yours.

- The refiner must list the slot in `[tool.splent.refinement.overrides] hooks`, or startup stops with `FeatureError`. One refiner of a base may replace a given slot.
- A replacement asked for while features load waits until every feature has loaded, so the base's callbacks are there to replace.
- A declared override never applied logs a warning, since the base's callbacks stay.
- A call from outside any feature, such as a test or a script, replaces the whole slot.

{: .warning }
> Prefer filling a slot to replacing it. A replacement claims the slot for one refiner, while any number of features can add to it.

---

## Reference

| Function | Does |
|----------|------|
| `register_template_hook(name, func, order=100)` | Adds `func` to the slot |
| `replace_template_hook(name, func, order=100)` | Swaps the base's callbacks for `func` |
| `remove_template_hook(name, func)` | Takes `func` out of the slot |
| `get_template_hooks(name)` | The slot's callbacks in order. A Jinja global |
| `render_template_hooks(name)` | Their joined output, empty when nothing rendered. A Jinja global |

| Layout hook | Where | Typical use |
|-------------|-------|-------------|
| `layout.head.css` | `<head>` | Feature CSS |
| `layout.sidebar.top` | Sidebar, above the first section | Home link |
| `layout.anonymous_sidebar`, `layout.authenticated_sidebar` | Sidebar, signed out or in | Sign-in links, admin screens |
| `layout.sidebar.authenticated.items` | Sidebar, signed in, below the main items | A feature's own pages |
| `layout.navbar.anonymous`, `layout.navbar.authenticated` | Navbar, signed out or in | Sign-in button, user name |
| `layout.footer` | Footer | Footer links |
| `layout.scripts` | Before `</body>` | Feature JavaScript bundles |

---

## See also

- [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose), when a slot is enough
- [Refinement](/foundations/extensibility/refinement), how a feature overrides another
- [`feature:xray`](/cli/feature/xray), see which features fill which slots
