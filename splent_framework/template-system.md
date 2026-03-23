---
layout: default
title: Template system
parent: SPLENT Framework
permalink: /framework/template-system
nav_order: 7
---

# Template system
{: .no_toc }

SPLENT extends Flask's Jinja2 engine with two mechanisms: **context processors** that inject variables into every template automatically, and **template hooks** that let features contribute HTML fragments to named slots in layouts.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## JinjaManager

**File:** `managers/jinja_manager.py`

Initialized in `create_app()` after all managers but before features:

```python
context = {"SPLENT_APP": os.getenv("SPLENT_APP")}
JinjaManager(app, context)
```

### What it does

1. **Registers a context processor** — merges the base context dict with every feature's `inject_context_vars()` return value. The result is available in every Jinja template without passing anything to `render_template`.

2. **Registers Jinja globals** — exposes `get_template_hooks(name)` as a global function callable from any template.

### Context processor pipeline

On every request, Flask calls all registered context processors to build the template context. `JinjaManager` registers one that:

1. Starts with the base context passed at construction (e.g., `{"SPLENT_APP": "sample_splent_app"}`)
2. Iterates over all registered feature context processors
3. Calls each feature's `inject_context_vars(app)` and merges the returned dict
4. Returns the merged dict

If a feature's `inject_context_vars` raises an exception or returns a non-dict, a warning is logged and that feature's contribution is skipped — it does not crash the request.

---

## inject_context_vars

**Defined in:** each feature's `__init__.py`

```python
def inject_context_vars(app):
    return {
        "is_redis_enabled": True,
        "app_version": "1.1.0",
    }
```

The dict returned here becomes available in every Jinja template in the application, not just templates from that feature. Use it for:

- Feature flags (`auth_enabled`, `profile_enabled`)
- Configuration values that templates need (`mail_sender`, `app_name`)
- Current user utilities
- Any computed value that is expensive to re-pass on every `render_template` call

### Naming collisions

If two features return the same key, the last feature in the topological load order wins. Prefix your keys with the feature name to avoid collisions:

```python
# Risky — "enabled" is too generic
return {"enabled": True}

# Safe
return {"notes_enabled": True}
```

### Access in templates

{% raw %}
```html
<!-- No argument needed in render_template — available automatically -->
{% if auth_enabled %}
  <a href="{{ url_for('splent_feature_auth.login') }}">Login</a>
{% endif %}
```
{% endraw %}

---

## Template hooks

**File:** `hooks/template_hooks.py`

Template hooks are named slots in layouts that features can contribute HTML to. They let features inject navigation items, scripts, styles, or any other HTML into any layout without modifying the layout file.

### How it works

```
Feature A registers a hook → "nav_items"
Feature B registers a hook → "nav_items"

Layout template calls: get_template_hooks("nav_items")
→ returns [result_of_A, result_of_B]
→ template renders each one
```

### Registering a hook

In a feature's `init_feature(app)` or `init_app()`:

```python
from splent_framework.hooks.template_hooks import register_template_hook

def init_feature(app):
    register_template_hook("nav_items", render_nav_item)

def render_nav_item():
    return '<li><a href="/notes">Notes</a></li>'
```

`register_template_hook(name, func)` adds `func` to the list for slot `name`.

### Calling hooks in a template

{% raw %}
```html
<!-- base.html or any layout -->
<ul class="nav">
  {% for item in get_template_hooks("nav_items") %}
    {{ item | safe }}
  {% endfor %}
</ul>
```
{% endraw %}

`get_template_hooks(name)` is injected as a Jinja global by `JinjaManager`. It returns the list of return values from all functions registered under `name`, in registration order (which follows the topological feature load order).

### Hook registry API

| Function | Description |
|----------|-------------|
| `register_template_hook(name, func)` | Add `func` to the hook list for slot `name` |
| `get_template_hooks(name)` | Return the list of hook results for slot `name` |
| `clear_hooks()` | Reset the entire registry (used in tests) |

{: .note }
The registry is a module-level dict and is not thread-safe for concurrent writes. Populate hooks only during app startup (inside `init_feature`), never during request handling.

---

## Summary: variables available in every template

By default, every SPLENT template has access to:

| Variable | Type | Source |
|----------|------|--------|
| `SPLENT_APP` | `str` | Base context in `create_app()` |
| `get_template_hooks(name)` | `function` | `JinjaManager` global |
| Everything returned by each feature's `inject_context_vars(app)` | varies | Feature context processors |
| Standard Flask globals | varies | `request`, `session`, `g`, `url_for`, `config`, … |

---

## See also

- [Feature loading](/framework/feature-loading) — when `inject_context_vars` is collected
- [Application initialization](/framework/application-initialization) — where `JinjaManager` is called
- [Base classes](/framework/base-classes) — `BaseBlueprint` for template folder resolution
- [`feature:hooks`](/cli/feature/hooks) — list all hooks registered by a feature
- [`feature:hook:add`](/cli/feature/hook-add) — add a new hook to a feature
- [`feature:hook:remove`](/cli/feature/hook-remove) — remove a hook from a feature
