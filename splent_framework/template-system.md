---
layout: default
title: Template system
parent: SPLENT Framework
permalink: /framework/template-system
nav_order: 7
---

# Template system
{: .no_toc }

SPLENT extends Flask's Jinja2 engine with two mechanisms. **Context processors** inject variables into every template automatically, and **template hooks** let features contribute HTML fragments to named slots in layouts.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## JinjaManager

**File**. `managers/jinja_manager.py`

Initialized in `create_splent_app()` as step 11 of the pipeline, after the locale manager and before features. Sessions and CSRF come after the features.

### What it does

1. **Registers a context processor**. Merges the base context dict with every feature's `inject_context_vars()` return value. The result is available in every Jinja template without passing anything to `render_template`.

2. **Registers Jinja globals**. Exposes `get_template_hooks(name)`, `render_template_hooks(name)`, `get_assets(kind)`, `localized(raw, default)`, `feature_setting(feature, key)`, `feature_settings(feature)` and `has_endpoint(name)` as global functions callable from any template. See the [summary table](#summary-of-variables-available-in-every-template) below.

### Context processor pipeline

On every request, Flask calls all registered context processors to build the template context. `JinjaManager` registers one that does the following.

1. Starts with the base context passed at construction (e.g., `{"SPLENT_APP": "sample_splent_app"}`)
2. Iterates over all registered feature context processors
3. Calls each feature's `inject_context_vars(app)` and merges the returned dict
4. Returns the merged dict

A feature's `inject_context_vars` that returns something other than a dict logs a warning. One that raises an exception logs an error with the traceback. In both cases that feature's contribution is skipped and the request goes on.

---

## inject_context_vars

**Defined in** each feature's `__init__.py`

```python
def inject_context_vars(app):
    return {
        "is_redis_enabled": True,
        "app_version": "1.1.0",
    }
```

The dict returned here becomes available in every Jinja template in the application, not just templates from that feature. Use it for the following.

- Feature flags (`auth_enabled`, `profile_enabled`)
- Configuration values that templates need (`mail_sender`, `app_name`)
- Current user utilities
- Any computed value that is expensive to re-pass on every `render_template` call

### Naming collisions

If two features return the same key, the last feature in the topological load order wins. Prefix your keys with the feature name to avoid collisions.

```python
# Risky. "enabled" is too generic
return {"enabled": True}

# Safe
return {"notes_enabled": True}
```

### Access in templates

{% raw %}
```html
<!-- No argument needed in render_template, available automatically -->
{% if auth_enabled %}
  <a href="{{ url_for('auth.login') }}">Login</a>
{% endif %}
```
{% endraw %}

A feature's blueprint is named without the `splent_feature_` prefix, so the endpoint is `auth.login`, not `splent_feature_auth.login`.

---

## Template hooks

**File**. `hooks/template_hooks.py`

Template hooks are named slots in layouts that features can contribute HTML to. They let features inject navigation items, scripts, styles, or any other HTML into any layout without modifying the layout file.

### How it works

```
Feature A registers a hook → "nav_items"
Feature B registers a hook → "nav_items"

Layout template calls: get_template_hooks("nav_items")
→ returns [callback_of_A, callback_of_B]
→ template calls and renders each one
```

### Hook registry API

| Function | Description |
|----------|-------------|
| `register_template_hook(name, func, order=100)` | Add `func` to the hook list for slot `name`. Lower `order` renders first |
| `replace_template_hook(name, func, order=100)` | Called by a refiner that declares `name` in `overrides.hooks`. Remove the callbacks its base registered in slot `name`, keep everyone else's, and add `func`. Called from outside any feature, replace every callback of the slot |
| `resolve_pending_replacements()` | Apply the replacements asked for while the features loaded. `FeatureManager` calls it after the last feature |
| `unreplaced_hook_overrides(registry)` | Declared hook overrides whose refiner never called `replace_template_hook` |
| `remove_template_hook(name, func)` | Remove one callback from slot `name` |
| `get_template_hooks(name)` | Return the callbacks for slot `name`, sorted by `order` (templates call them) |
| `render_template_hooks(name)` | Call every callback of slot `name` with no arguments and return their joined output as `Markup` (empty when nothing rendered) |
| `clear_hooks()` | Reset the entire registry, pending and applied replacements included (used in tests) |

{: .note }
The registry is a module-level dict and is not thread-safe for concurrent writes. Populate hooks only during app startup (inside `init_feature`), never during request handling.

### Registering a hook

In a feature's `init_feature(app)` or `hooks.py`, register the hook.

```python
from splent_framework.hooks.template_hooks import register_template_hook

def init_feature(app):
    register_template_hook("nav_items", render_nav_item)

def render_nav_item():
    return '<li><a href="/notes">Notes</a></li>'
```

`register_template_hook(name, func)` adds `func` to the list for slot `name`. The callback remembers the feature whose code registered it, which is what lets a refiner later replace only its base's callbacks.

### Replacing a hook

A refiner can replace the callbacks its base registers in a slot using `replace_template_hook`, after declaring the slot in its `pyproject.toml`.

```toml
[tool.splent.refinement.overrides]
hooks = [{ target = "nav_items" }]
```

```python
from splent_framework.hooks.template_hooks import replace_template_hook

def init_feature(app):
    replace_template_hook("nav_items", custom_nav_item)

def custom_nav_item():
    return '<li><a href="/custom-notes">Custom Notes</a></li>'
```

`replace_template_hook(name, func)` removes the callbacks the caller's base registered in that slot (and earlier ones of the caller itself), keeps every other feature's, and adds `func`. A feature that calls it without the declaration stops startup with `FeatureError`, and only one refiner of a base may replace a given slot. During startup the replacement waits until every feature has loaded, then takes the place of the call in the render order. A call from outside any feature, such as a test or the product's own code, replaces every callback of the slot. See [Template hooks](/foundations/extensibility/template-hooks#hook-replacement).

### Calling hooks in a template

{% raw %}
```html
<!-- base.html or any layout -->
<ul class="nav">
  {% for item in get_template_hooks("nav_items") %}
    {{ item() | safe }}
  {% endfor %}
</ul>
```
{% endraw %}

`get_template_hooks(name)` is injected as a Jinja global by `JinjaManager`. It returns the callbacks registered under `name`, sorted by their `order` (ties keep registration order, which follows the topological feature load order). The template calls each one and marks the result safe. `render_template_hooks(name)` does both steps in one go and returns the joined output as `Markup`, which is empty when no callback rendered anything.

---

## Product layout hooks

The product's `base_template.html` defines 9 standard hook slots. Features fill these slots to contribute UI fragments to the shared layout.

| Hook name | Purpose |
|-----------|---------|
| `layout.head.css` | Extra stylesheets in `<head>` |
| `layout.sidebar.top` | Sidebar, above the first section |
| `layout.anonymous_sidebar` | Sidebar items shown to unauthenticated users |
| `layout.authenticated_sidebar` | Sidebar items shown to authenticated users |
| `layout.sidebar.authenticated.items` | Individual menu items inside the authenticated sidebar |
| `layout.navbar.anonymous` | Navbar content for unauthenticated users |
| `layout.navbar.authenticated` | Navbar content for authenticated users |
| `layout.footer` | Footer content |
| `layout.scripts` | Extra `<script>` tags before `</body>` |

### How features register hook callbacks

A feature registers callbacks during `init_feature(app)` or in its `hooks.py`.

```python
from flask import url_for
from splent_framework.hooks.template_hooks import register_template_hook

def init_feature(app):
    register_template_hook("layout.anonymous_sidebar", render_login_link)
    register_template_hook("layout.scripts", render_auth_scripts)

def render_login_link():
    return f'<li><a href="{url_for("auth.login")}">Login</a></li>'

def render_auth_scripts():
    src = url_for("auth.assets", subfolder="dist", filename="auth.bundle.js")
    return f'<script src="{src}"></script>'
```

### Feature-defined hook slots

Features are not limited to the product layout hooks listed above. Any feature can define its own hook slots in its templates, and other features can register callbacks for them. This is how optional features extend each other without coupling.

**Example of auth exposing `auth.login.form_footer`**

The auth feature's login template renders a hook slot.

{% raw %}
```html
<!-- splent_feature_auth/templates/auth/login_form.html -->
<form method="post">
  ...
  <button type="submit">Login</button>

  {% for hook in get_template_hooks("auth.login.form_footer") %}
    {{ hook() | safe }}
  {% endfor %}
</form>
```
{% endraw %}

**Example of signup hooking into auth's slot**

The signup feature registers a "Sign up" link into that slot, and into the anonymous navbar and sidebar. Here is its `hooks.py` (module docstring omitted).

```python
# splent_feature_signup/hooks.py
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template


def signup_login_footer():
    return render_template("hooks/login_footer.html")


def signup_navbar():
    return render_template("hooks/navbar_signup.html")


def signup_sidebar():
    return render_template("hooks/sidebar_signup.html")


register_template_hook("auth.login.form_footer", signup_login_footer)
register_template_hook("layout.navbar.anonymous", signup_navbar)
register_template_hook("layout.anonymous_sidebar", signup_sidebar)
```

If `splent_feature_signup` is not installed, the hook slot renders nothing, and auth works normally without the link. There is simply no public registration, and the admin grants access. If signup is installed, the link appears automatically.

This pattern works for three reasons.
- Auth does not import or reference signup in any way.
- Signup depends on auth (declared in the UVL), so it loads after auth and its hooks register into auth's slots.
- Removing signup from the product removes the link with no code changes.

**Naming convention**. Feature-defined hook slots use the pattern `<feature_name>.<template>.<slot>` (e.g., `auth.login.form_footer`). This avoids collisions with the `layout.*` namespace used by the product.

---

### How refinement features replace hooks

A refinement feature that depends on a base feature can replace its hook output. For example, a `premium_auth` feature that refines `auth`.

```python
from splent_framework.hooks.template_hooks import replace_template_hook

def init_feature(app):
    replace_template_hook("layout.anonymous_sidebar", render_premium_login)

def render_premium_login():
    return '<li><a href="/premium-login">Premium Login</a></li>'
```

Because features load in topological order, the refinement feature always loads after the base feature, so `replace_template_hook` is guaranteed to see the existing registration.

---

## Frontend asset loading

Features include their compiled JS bundles via the `layout.scripts` template hook, not by overriding block-scripts tags in templates.

### Old pattern (avoid)

Previously, features loaded scripts by hardcoding asset references in their own templates.

{% raw %}
```html
<!-- feature template, creates coupling -->
{% block scripts %}
  <script src="{{ url_for('auth.assets', subfolder='dist', filename='auth.bundle.js') }}"></script>
  <script src="{{ url_for('profile.assets', subfolder='dist', filename='profile.bundle.js') }}"></script>
{% endblock %}
```
{% endraw %}

This created **invisible frontend coupling**. One feature's template referenced another feature's assets. Removing `profile` from the product would break `auth`'s template.

### New pattern (`layout.scripts` hook)

Each feature registers its own bundle in `hooks.py`.

```python
# splent_feature_auth/hooks.py (excerpt)
from splent_framework.hooks.template_hooks import register_template_hook
from flask import url_for


def auth_scripts():
    return (
        '<script src="'
        + url_for("auth.assets", subfolder="dist", filename="auth.bundle.js")
        + '"></script>'
    )


register_template_hook("layout.scripts", auth_scripts)
```

The callback builds the tag with `url_for("auth.assets", ...)`, the asset route every blueprint gets (see [Blueprints](/framework/architecture-layers/blueprints#asset-routes)).

The product's `base_template.html` renders all registered scripts automatically.

{% raw %}
```html
{% for hook in get_template_hooks("layout.scripts") %}
    {{ hook() | safe }}
{% endfor %}
```
{% endraw %}

### Convention

Features **never** reference another feature's assets directly. Each feature registers only its own bundle through `layout.scripts`. When a feature is added or removed from the product, its scripts appear or disappear automatically, with no template edits required.

---

## Summary of variables available in every template

By default, every SPLENT template has access to the following.

| Variable | Type | Source |
|----------|------|--------|
| `SPLENT_APP` | `str` | Base context in `create_splent_app()` |
| `get_template_hooks(name)` | `function` | `JinjaManager` global. The callbacks of a slot, sorted by `order` |
| `render_template_hooks(name)` | `function` | `JinjaManager` global. The joined output of a slot as `Markup` |
| `get_assets(kind)` | `function` | `JinjaManager` global. Resolved URLs of the registered `"css"` or `"js"` assets, ordered and deduplicated |
| `localized(raw, default="")` | `function` | `JinjaManager` global. A product-supplied string resolved against the active locale |
| `feature_setting(feature, key)`, `feature_settings(feature)` | `function` | `JinjaManager` global. Admin-editable settings, panel value first, then the environment |
| `has_endpoint(name)` | `function` | `JinjaManager` global. Whether an endpoint exists in this product |
| `html_lang`, `current_locale`, `supported_locales` | `str`, `str`, `list` | `LocaleManager` context processor |
| Everything returned by each feature's `inject_context_vars(app)` | varies | Feature context processors |
| Standard Flask globals | varies | `request`, `session`, `g`, `url_for`, `config`, ... |

---

## See also

- [Feature loading](/framework/feature-loading). When `inject_context_vars` is collected
- [Application initialization](/framework/application-initialization). Where `JinjaManager` is called
- [Architecture layers](/framework/architecture-layers). `BaseBlueprint` for template folder resolution
- [Extensibility](/foundations/extensibility). How refinement features extend and override base features
- [`feature:hooks`](/cli/feature/hooks). List all hooks registered by a feature
- [`feature:hook:add`](/cli/feature/hook-add). Add a new hook to a feature
- [`feature:hook:remove`](/cli/feature/hook-remove). Remove a hook from a feature
