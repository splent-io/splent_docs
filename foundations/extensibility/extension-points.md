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

Extension points are the parts of a feature that a [refiner](/foundations/extensibility/refinement) may override or extend. They are declared in `[tool.splent.contract.extensible]` of its `pyproject.toml`, and a refiner that targets anything else [stops the app at startup](/foundations/extensibility/validation).

```toml
[tool.splent.contract.extensible]
services  = ["CheckoutService", "ShopService"]
templates = ["shop/checkout_form.html", "shop/list.html"]
models    = ["Item", "Order"]
hooks     = ["shop.detail.before_meta", "shop.list.hero", "layout.navbar.authenticated"]
routes    = true
```

| Category | A refiner may | Inferred from |
|----------|---------------|---------------|
| `services` | Replace the service class through the [service locator](/foundations/extensibility/service-locator) | Class definitions in `services.py` |
| `templates` | Override the Jinja template | HTML files in `templates/` |
| `models` | Extend the model with mixin columns and methods | Class definitions in `models.py` |
| `hooks` | Replace the callbacks this feature registers in the slot. Any feature may add to a slot without it | `register_template_hook()` calls, and the slots templates open with `get_template_hooks()` and `render_template_hooks()` |
| `routes` | With `true`, add routes to this feature's blueprint | `true` when the feature defines a blueprint |
{: #categories }

You never write this section by hand. [`feature:contract --write`](/cli/feature/contract) and `feature:release` regenerate it from the source every time. To restrict what can be overridden, change the code, not the TOML.

{: .note }
> Before relying on a template override, open a slot. Only one refiner can replace a template, and it copies the whole file. Any number of features can fill a slot. See [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose).
