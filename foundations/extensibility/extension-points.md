---
layout: default
title: Extension points
parent: Extensibility
grand_parent: Foundations
permalink: /foundations/extensibility/extension-points
nav_order: 4
---

# Extension points
{: .no_toc }

Every feature declares which parts of itself are safe to override. This is the `[tool.splent.contract.extensible]` section in `pyproject.toml`.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## What it means

"These parts of my feature can be overridden or extended by a refinement feature." If a refiner tries to override something **not** listed here, the framework raises an error at startup.

---

## Example for auth

```toml
[tool.splent.contract.extensible]
services  = ["AuthenticationService"]
templates = ["auth/login_form.html", "auth/signup_form.html"]
models    = ["User"]
hooks     = ["layout.anonymous_sidebar", "layout.authenticated_sidebar",
             "layout.navbar.anonymous", "layout.navbar.authenticated"]
routes    = true
```

---

## Categories

| Category | Meaning |
|----------|---------|
| `services` | Service classes replaceable via the service locator |
| `templates` | Jinja templates overridable by a refiner's blueprint |
| `models` | SQLAlchemy models extendable with mixin columns/methods |
| `hooks` | Hook slots the feature renders or fills. Any feature may add to a slot. A refiner may also replace the callbacks this feature registers in it (`replace_template_hook`), and only one refiner of this feature may replace a given slot |
| `routes` | If `true`, refiners can add new routes to this feature's blueprint. The framework imports the refiner's routes module just before this feature registers its blueprint, and that module should import only this feature's blueprint. |

Before adding an extension point that refiners override, consider opening a slot. A template listed here can be replaced by one refiner, which then has to copy the whole file. A hook slot in that template lets any number of features add to the page, and costs the base one line. `events` lists its templates and also opens seven slots on its pages (`events.list.hero`, `events.detail.before_meta`, `events.admin.form.fields` and others), which is what `editions` uses. See [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose).

---

## Auto-inference

`feature:contract --write` and `feature:release` auto-generate the extensible section from source code.

- **services, models**. From class definitions in `services.py` and `models.py`
- **templates**. From HTML files in `templates/`
- **hooks**. From `register_template_hook()` calls and the `get_template_hooks()` and `render_template_hooks()` slots in templates
- **routes**. Set to `true` if the feature defines a blueprint

The section is always regenerated from source. To restrict what can be overridden, remove the code rather than editing the TOML.

---

## See also

- [Refinement](/foundations/extensibility/refinement). How features use extension points
- [Validation](/foundations/extensibility/validation). Guardrails that enforce extension points
- [`feature:contract`](/cli/feature/contract). Generate the extensible contract
