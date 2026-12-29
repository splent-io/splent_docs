---
layout: default
title: Refinement
parent: Extensibility
grand_parent: Foundations
permalink: /foundations/extensibility/refinement
nav_order: 2
---

# Refinement
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A refinement feature changes another feature, its base, without forking it. It declares every change in `[tool.splent.refinement]`. Here `notes_tags` adds a `tags` column to the `Notes` model of `notes` and overrides its service.

```toml
# splent_feature_notes_tags/pyproject.toml
[tool.splent.refinement]
refines = "splent_feature_notes"

[tool.splent.refinement.extends]
models = [{ target = "Notes", mixin = "NotesTagsMixin" }]

[tool.splent.refinement.overrides]
services = [{ target = "NotesService", replacement = "NotesServiceWithTags" }]
```

```python
# splent_feature_notes_tags/__init__.py
from splent_framework.refinement import refine_model, refine_service
from .models import NotesTagsMixin
from .services import NotesServiceWithTags

def init_feature(app):
    refine_model("Notes", NotesTagsMixin)
    refine_service(app, "NotesService", NotesServiceWithTags)
```

| To | Declare | Call |
|----|---------|------|
| [Extend a model](#extend-model) | `extends.models` | `refine_model` |
| [Add routes](#adding-routes) | `extends.routes` | None |
| [Override a service](#override-service) | `overrides.services` | `refine_service` |
| [Override a template](#override-template) | `overrides.templates` | None |
| [Replace a hook](#override-hook) | `overrides.hooks` | `replace_template_hook` |

The [refinement tutorial](/tutorials/refinement) builds this refiner step by step.

{: .note }
> Most changes are better made by composing, through the base's slots and services. Read [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose) first.

## Extending a model
{: #extend-model }

```python
# splent_feature_notes_tags/models.py
from splent_framework.db import db

class NotesTagsMixin:
    tags = db.Column(db.String(500), nullable=True, default="")

    def get_tags_list(self):
        if not self.tags:
            return []
        return [t.strip() for t in self.tags.split(",") if t.strip()]
```

The framework applies every mixin declared under `extends.models` when the refiner loads, before its `init_feature`. It injects columns (`db.Column`, or `mapped_column` with an explicit type), relationships, `@declared_attr`, methods, properties, classmethods and staticmethods. Anything else is skipped with a warning in the log.

Startup stops with `FeatureError` when

- another refiner already added the attribute (`attribute-twice`). Rename it in one mixin, or declare the two features incompatible in the UVL with `!(a & b)`,
- the base model defines it (`shadows-base`). A method or property may replace the base's only when marked with `@typing.override`. A column or relationship never can.

```python
from typing import override

class NotesTagsMixin:
    @override
    def summary(self):            # replaces the base's summary on purpose
        return f"{self.title} [{self.tags}]"

    @property
    @override                     # below @property, so the mark survives
    def badge(self):
        return "Tagged" if self.tags else ""
```

### Migrating the columns you add
{: #migrations-for-extended-models }

The refiner owns the migrations of the columns, indexes and foreign keys it injects. Migrate the base first, then generate the refiner's migration and review it.

```bash
splent db:upgrade splent_feature_shop
splent db:migrate splent_feature_shop_coupons
```

{: .note }
> When you remove a column from a mixin, write its `drop_column` by hand in the refiner's migration, and take the matching drop out of the base feature's next migration.

---

## Adding routes
{: #adding-routes }

```toml
[tool.splent.refinement.extends]
routes = [{ blueprint = "shop", module = "routes_coupons" }]
```

```python
# splent_feature_shop_coupons/routes_coupons.py
from splent_io.splent_feature_shop import shop_bp

@shop_bp.route("/checkout/coupon", methods=["POST"])
def apply_coupon():
    ...
```

The module is imported right before the base registers its blueprint. A rule that repeats a URL of the base, or of another refiner, for the same method stops startup (`duplicate-route`).

---

## Overriding a service
{: #override-service }

```python
refine_service(app, "NotesService", NotesServiceWithTags)
```

`refine_service` builds a class that inherits from both, so `super()` works. Routes that call `service_proxy("NotesService")` get the merged class. Declare the service in `overrides.services`, or startup stops. Two refiners of one service are an error. See [Service locator](/foundations/extensibility/service-locator#refiner-overrides).

---

## Overriding a template
{: #override-template }

Put the replacement at the same path and declare it.

```toml
[tool.splent.refinement.overrides]
templates = [{ target = "shop/checkout_form.html" }]
```

```
splent_feature_shop_coupons/templates/shop/checkout_form.html
```

The declared path is served from the refiner, ahead of the base. Your product's own templates still come first. A file at a base's path that you do not declare stops startup (`undeclared-template`), and so does a declared override you do not ship (`missing-template`).

{: .warning }
> Your copy must follow every change the base makes, and it hides every slot the base opens there. [Prefer a slot](/foundations/extensibility/refine-extend-or-compose#refine) when you can.

For one product only, copy the template into it with [`product:override`](/cli/product/override), which records the version it came from.

---

## Replacing a hook
{: #override-hook }

```python
# splent_feature_shop_coupons/hooks.py
from splent_framework.hooks.template_hooks import replace_template_hook

replace_template_hook("layout.navbar.authenticated", navbar_with_coupon_badge)
```

`replace_template_hook` takes the base's own callbacks out of the slot and adds yours. Other features' callbacks stay. Declare the slot in `overrides.hooks`, or startup stops. See [Template hooks](/foundations/extensibility/template-hooks#hook-replacement).

---

## Requiring the base in the UVL
{: #uvl-constraint }

```
shop_coupons => shop
```

With this constraint no product selects a refiner without its base. The load order does not depend on it. A refiner always loads, migrates and seeds after its base, which [`feature:order`](/cli/feature/order) shows.

---

## How the app applies a refinement
{: #how-it-works }

<figure class="splent-figure">
<svg viewBox="0 0 760 312" role="img" aria-labelledby="ref-fig-title">
  <title id="ref-fig-title">What the framework does with refiners when the app starts</title>
  <defs>
    <marker id="ref-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="20" width="520" height="276" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="40" y="46" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">AT STARTUP, IN THIS ORDER</text>

  <circle cx="50" cy="78" r="11" fill="var(--brand)"/>
  <text x="50" y="82" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">1</text>
  <text x="74" y="76" font-size="14" font-weight="600" fill="var(--fg-strong)">Order</text>
  <text x="74" y="93" font-size="12" fill="var(--fg-muted)">Each refiner loads after the feature it refines</text>

  <circle cx="50" cy="124" r="11" fill="var(--brand)"/>
  <text x="50" y="128" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">2</text>
  <text x="74" y="122" font-size="14" font-weight="600" fill="var(--fg-strong)">Validate</text>
  <text x="74" y="139" font-size="12" fill="var(--fg-muted)">Each declaration against the base's extension points</text>

  <circle cx="50" cy="170" r="11" fill="var(--brand)"/>
  <text x="50" y="174" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">3</text>
  <text x="74" y="168" font-size="14" font-weight="600" fill="var(--fg-strong)">Check collisions</text>
  <text x="74" y="185" font-size="12" fill="var(--fg-muted)">Every refiner against every other, before any feature loads</text>

  <circle cx="50" cy="216" r="11" fill="var(--brand)"/>
  <text x="50" y="220" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">4</text>
  <text x="74" y="214" font-size="14" font-weight="600" fill="var(--fg-strong)">Load</text>
  <text x="74" y="231" font-size="12" fill="var(--fg-muted)">Mixins applied, routes added, init_feature runs</text>

  <circle cx="50" cy="262" r="11" fill="var(--brand)"/>
  <text x="50" y="266" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">5</text>
  <text x="74" y="260" font-size="14" font-weight="600" fill="var(--fg-strong)">Finish</text>
  <text x="74" y="277" font-size="12" fill="var(--fg-muted)">Template overrides and hook replacements take effect</text>

  <rect x="580" y="106" width="160" height="128" rx="12" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="660" y="142" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">FeatureError</text>
  <text x="660" y="170" text-anchor="middle" font-size="12" fill="var(--fg)">lists every problem,</text>
  <text x="660" y="188" text-anchor="middle" font-size="12" fill="var(--fg)">and the app</text>
  <text x="660" y="206" text-anchor="middle" font-size="12" fill="var(--fg)">does not start</text>

  <line x1="508" y1="130" x2="576" y2="130" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#ref-arrow)"/>
  <line x1="508" y1="176" x2="576" y2="176" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#ref-arrow)"/>
  <line x1="508" y1="216" x2="576" y2="216" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#ref-arrow)"/>
</svg>
</figure>

A refiner refines a base that refines nothing, so chains are not supported. [`product:validate`](/cli/product/validate) runs the checks of steps 2 and 3 before boot.

### When two refiners collide
{: #collisions-between-refiners }

Several refiners of one base are fine as long as they do not claim the same thing. If they do, one `FeatureError` lists every collision.

```
The refiners of this product collide, so it cannot start.
  - splent_feature_bundles and splent_feature_sales both override the template shop/list.html of splent_feature_shop. Only one refiner may override it. Keep the override in one of them, or declare them incompatible in the UVL with !(bundles & sales).
```

[Validation](/foundations/extensibility/validation#collisions-between-refiners) lists the rules.

---

## A full example
{: #worked-example-of-collections-refining-shop }

`splent_feature_collections` is a content feature of its own that also refines `splent_feature_shop`, so shop items can be grouped into collections. Its only refinement is a model extension.

```toml
[tool.splent.refinement]
refines = "splent_feature_shop"

[tool.splent.refinement.extends]
models = [{ target = "Item", mixin = "ItemCollectionMixin" }]
```

Everything it shows on the shop pages goes through the slots `shop` opens, filled from its `hooks.py`.

- The mixin adds a nullable foreign key with `ON DELETE SET NULL`, so removing a collection keeps its items.
- The base admin form saves every column of `Item`, so the selector the refiner puts in the form slot needs no route of its own.
- One context object per request serves every slot callback, and queries only when asked.

[Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose#worked-example-of-shop-and-collections) walks through the choice.

---

## Advanced

- To check collisions, the framework imports each refiner's and base's `models` module before features load. Keep a refiner's package `__init__` free of work that needs the base, and do it in `init_feature`.
- Each injected column carries `info["splent_refiner"]`. Pass `refiner=` to `apply_model_mixin` to set it yourself.
- A `refine_model` call no refinement declares looks the model up by class name across the product and logs a warning asking you to declare it.
