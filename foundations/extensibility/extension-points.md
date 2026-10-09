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
| `hooks` | Template hooks that can be replaced (not just appended to) |
| `routes` | If `true`, refiners can add new routes to this feature's blueprint. The framework imports the refiner's routes module just before this feature registers its blueprint, and that module should import only this feature's blueprint. |

---

## Auto-inference

`feature:contract --write` and `feature:release` auto-generate the extensible section from source code.

- **services, models**. From class definitions in `services.py` and `models.py`
- **templates**. From HTML files in `templates/`
- **hooks**. From `register_template_hook()` calls and `get_template_hooks()` slots in templates
- **routes**. Set to `true` if the feature defines a blueprint

The section is always regenerated from source. To restrict what can be overridden, remove the code rather than editing the TOML.

---

## See also

- [Refinement](/foundations/extensibility/refinement). How features use extension points
- [Validation](/foundations/extensibility/validation). Guardrails that enforce extension points
- [`feature:contract`](/cli/feature/contract). Generate the extensible contract
