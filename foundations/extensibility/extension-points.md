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

Every feature declares which of its parts a refiner may override or extend, in `[tool.splent.contract.extensible]` of its `pyproject.toml`. A refiner that targets anything else stops the app at startup.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Example for auth

```toml
[tool.splent.contract.extensible]
services  = ["AuthenticationService"]
templates = ["auth/login_form.html", "auth/my_account.html"]  # plus ten more
models    = ["ThrottleFailure", "User"]
hooks     = ["auth.login.form_footer", "layout.anonymous_sidebar",
             "layout.navbar.anonymous", "layout.navbar.authenticated"]  # plus five more
routes    = true
```

---

## Categories

| Category | Meaning |
|----------|---------|
| `services` | Service classes a refiner may replace through the service locator |
| `templates` | Jinja templates a refiner may override |
| `models` | SQLAlchemy models a refiner may extend with mixin columns and methods |
| `hooks` | Slots the feature renders or fills. Any feature may add to a slot. A refiner may also replace the callbacks this feature registers there (`replace_template_hook`), and only one refiner of this feature may replace a given slot |
| `routes` | With `true`, refiners may add routes to this feature's blueprint. The framework imports the refiner's routes module just before this feature registers its blueprint, and that module imports only this feature's blueprint |

Before relying on a template override, consider opening a slot. A template listed here can be replaced by one refiner, which then copies the whole file. A hook slot in that template lets any number of features add to the page, and costs the base one line. `events` lists its templates and also opens seven slots on its pages (`events.list.hero`, `events.detail.before_meta`, `events.admin.form.fields` and others), which is what `editions` uses. See [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose).

---

## Auto-inference

[`feature:contract --write`](/cli/feature/contract) and `feature:release` generate the section from the source.

| Category | Inferred from |
|----------|---------------|
| `services`, `models` | Class definitions in `services.py` and `models.py` |
| `templates` | HTML files in `templates/` |
| `hooks` | `register_template_hook()` calls, and the `get_template_hooks()` and `render_template_hooks()` slots in templates |
| `routes` | `true` when the feature defines a blueprint |

The section is always regenerated from the source. To restrict what can be overridden, change the code, not the TOML.

---

## See also

- [Refinement](/foundations/extensibility/refinement). How refiners use extension points
- [Validation](/foundations/extensibility/validation). The checks that enforce them
- [`feature:contract`](/cli/feature/contract). Generate the contract
