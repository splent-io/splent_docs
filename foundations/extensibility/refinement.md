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

A refinement feature changes another feature without forking it. It can override services, templates and hooks, extend models, and add routes. It declares all of it in `[tool.splent.refinement]`, and the framework checks the declarations before anything loads.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## How it works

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
<figcaption>Steps 2 to 4 stop the start on any problem, in strict and non-strict mode alike. <code>product:validate</code> runs the checks of steps 2 and 3 before boot.</figcaption>
</figure>

Refinement is the last of three ways to change another feature. Read [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose) first. Most changes are better made by composing, through the base's hook slots and services, and a base that lacks a slot can usually open one.

A refiner refines a base that refines nothing. Chains of refiners are not supported, and a feature that others refine cannot refine anything itself.

---

## Example of notes_tags refining notes

`notes_tags` shows the smallest refinement, a `tags` column added to `Notes` and `NotesService` overridden. It is the refiner the [refinement tutorial](/tutorials/refinement) builds. A refiner that is a full feature of its own is in [collections refining shop](#worked-example-of-collections-refining-shop).

```toml
# splent_feature_notes_tags/pyproject.toml
[tool.splent.refinement]
refines = "splent_feature_notes"

[tool.splent.refinement.extends]
models = [{ target = "Notes", mixin = "NotesTagsMixin" }]

[tool.splent.refinement.overrides]
services = [{ target = "NotesService", replacement = "NotesServiceWithTags" }]
```

### The mixin

```python
# splent_feature_notes_tags/models.py
from splent_framework.db import db

class NotesTagsMixin:
    tags = db.Column(db.String(500), nullable=True, default="")

    def get_tags_list(self):
        if not self.tags:
            return []
        return [t.strip() for t in self.tags.split(",") if t.strip()]

    def has_tag(self, tag):
        return tag.lower() in [t.lower() for t in self.get_tags_list()]
```

At startup, `FeatureIntegrator._apply_model_extensions()` injects `tags`, `get_tags_list()` and `has_tag()` into `Notes`. `splent_feature_notes` does not change.

### The service override

```python
# splent_feature_notes_tags/__init__.py
from splent_framework.refinement import refine_model, refine_service
from .models import NotesTagsMixin
from .services import NotesServiceWithTags

def init_feature(app):
    refine_model("Notes", NotesTagsMixin)
    refine_service(app, "NotesService", NotesServiceWithTags)
```

Routes that use `service_proxy("NotesService")` get the merged class.

---

## Example of shop_coupons refining shop

`shop_coupons` lets a buyer apply a coupon at checkout. It uses every kind of override at once.

```toml
# splent_feature_shop_coupons/pyproject.toml
[tool.splent.refinement]
refines = "splent_feature_shop"

[tool.splent.refinement.overrides]
services  = [{ target = "CheckoutService", replacement = "CheckoutServiceWithCoupons" }]
templates = [{ target = "shop/checkout_form.html" }]
hooks     = [{ target = "layout.navbar.authenticated" }]

[tool.splent.refinement.extends]
models = [{ target = "Order", mixin = "OrderCouponMixin" }]
routes = [{ blueprint = "shop", module = "routes_coupons" }]
```

**Routes.** The module named in `routes` (`routes_coupons.py` in the refiner package) is imported right before the base registers its blueprint, because Flask accepts no new routes on a registered blueprint. It imports only the base blueprint (`from splent_io.splent_feature_shop import shop_bp`) and decorates it with `@shop_bp.route(...)`, as in `@shop_bp.route("/checkout/coupon", methods=["POST"])`. Startup stops with `FeatureError` when the module is missing or fails to import, and with `duplicate-route` when a rule repeats a URL of the base blueprint, or of another refiner, for an overlapping HTTP method.

**Models.** The framework applies every mixin declared under `extends.models` when the refiner loads, from its `models.py`, before its `init_feature`. Calling `refine_model()` in `init_feature` as well does no harm, since the same mixin from the same refiner is applied once.

### Override service

```python
def init_feature(app):
    refine_model("Order", OrderCouponMixin)
    refine_service(app, "CheckoutService", CheckoutServiceWithCoupons)
```

`refine_service` builds a class that inherits from both, so `super()` works. The service must be declared in `[tool.splent.refinement.overrides] services`, or startup stops with `FeatureError` asking for the declaration. Two refiners of the same service are an error too, declared or not. Calls from outside any feature package (a test, a script) are not checked. See [Service locator](/foundations/extensibility/service-locator#refiner-overrides) for the class shapes it accepts.

### Override template

Put the replacement at the same path and declare it in `overrides.templates`.

```
splent_feature_shop_coupons/templates/shop/checkout_form.html
```

Flask searches blueprint template folders in registration order, and a refiner registers after its base, so left to Flask the base's template would win. Once every feature has loaded, the framework puts a loader in front that serves **only the declared paths** from the refiner's `templates/` folder, found through the package. The product's own templates still come first, so a product can override a refiner. Every other file the refiner ships resolves the usual Flask way.

- A refiner that ships a file at a path its base also ships, without declaring it, stops startup (`undeclared-template`).
- A refiner that declares an override it does not ship stops startup (`missing-template`).

Prefer a slot to a template override when you can. Your copy must follow every change the base makes, and it hides every slot the base opens there. See [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose#refine).

### Override hook

```python
# splent_feature_shop_coupons/hooks.py
from splent_framework.hooks.template_hooks import replace_template_hook

replace_template_hook("layout.navbar.authenticated", navbar_with_coupon_badge)
```

`replace_template_hook` takes **the base's own callbacks** out of the slot and adds yours. Other features' callbacks in the slot stay. The slot must be declared in `overrides.hooks`, or startup stops with `FeatureError`. A declared override the refiner never applies logs a WARNING, since the base's callbacks then stay. See [Template hooks](/foundations/extensibility/template-hooks#hook-replacement).

### Extend model

```python
# splent_feature_shop_coupons/models.py
class OrderCouponMixin:
    coupon_code = db.Column(db.String(32), nullable=True)
    discount_percent = db.Column(db.Integer, default=0)

    def discounted_total(self):
        return self.total * (100 - (self.discount_percent or 0)) / 100
```

`refine_model` injects these attributes of the mixin and of its base classes.

- `db.Column`, and `mapped_column(...)` with an explicit type
- `relationship(...)`
- `@declared_attr` returning either
- methods, `@property`, `@classmethod` and `@staticmethod`, bound to the model, so `Model.make()` returns a model instance

Anything else (a plain constant, a nested class, a bare `Mapped[...]` annotation) is skipped with a warning in the log. Injected columns and relationships carry `info["splent_refiner"]` with the refiner's package name. Pass `refiner=` to `apply_model_mixin` to set it explicitly.

The framework records which refiner injected each attribute. Applying the same mixin again from the same refiner is a silent no-op. Anything else that would overwrite an attribute stops startup with `FeatureError`, and nothing of that mixin is applied.

- **Another refiner already added it** (`attribute-twice`). Two refiners of one base cannot add an attribute of the same name to the same model, nor two columns that map to the same table column. Rename it in one mixin, or declare the two features incompatible in the UVL with `!(a & b)`.
- **The base model defines it** (`shadows-base`). A refiner cannot replace a column, relationship or plain attribute of its base. A method, property, classmethod or staticmethod may replace the base's only when marked with `@typing.override`. For a property, put `@override` right above the `def`, below `@property`, because a property object cannot carry the mark. Even a marked method cannot replace a column or relationship.

```python
from typing import override

class OrderCouponMixin:
    @override
    def summary(self):            # replaces the base's summary on purpose
        return f"{self.reference} ({self.coupon_code})" if self.coupon_code else self.reference

    @property
    @override                     # below @property, so the mark survives
    def badge(self):
        return "Coupon" if self.coupon_code else ""
```

A declared refiner's model is looked up inside its base's package, so two features with a model of the same name do not confuse it. A `refine_model` call that no refinement declares looks the model up by class name across the product, fails when two mapped models share the name, and logs a WARNING asking to declare the refinement.

### Migrations for extended models

The refiner owns the migrations of the columns it injects. Migrate the base first, then run `db:migrate` on the refiner, which generates the `add_column`, index and foreign key of each injected column. Review the file before applying it.

```
splent db:upgrade splent_feature_shop
splent db:migrate splent_feature_shop_coupons
```

`FEATURE_TABLES = set()` covers the tables of the feature's own models and, for a refiner, the columns its mixins inject into the base table, with their indexes and foreign keys. The refiner never creates or drops the base table and never touches its own columns. An explicit set is added to that scope, not substituted for it. Own models are matched by package, exactly, so `splent_feature_shop` does not claim the tables of `splent_feature_shop_coupons`. The columns a mixin adds are tagged with the refiner, so the base feature's autogenerate never includes them, not even in the `create_table` of a fresh database.

{: .note }
> When you remove a column from a mixin, write its `drop_column` by hand in the refiner's migration. Autogenerate no longer sees it as the refiner's, so the refiner's `db:migrate` leaves it alone, while the base feature's `db:migrate` would drop it. Take that drop out of the base feature's next migration.

### UVL constraint

```
shop_coupons => shop
```

UVL names features by their short name, and the package lives in the `package` attribute (`shop_coupons {org 'splent-io', package 'splent_feature_shop_coupons'}`), so the constraint uses `shop_coupons` and `shop`. It keeps the SPL honest, so no product selects the refiner without its base.

The load order does not depend on it. The framework adds an edge from each refiner to its base, read from the refinement metadata (the feature's `pyproject.toml` in development, `splent.contracts.json` in a built image), on top of the UVL constraints. A refiner listed before its base in `pyproject.toml` still loads, migrates and seeds after it, with or without a UVL model. [`feature:order`](/cli/feature/order) shows the result.

---

## Collisions between refiners

Several refiners of one base are fine as long as they do not claim the same thing. Before any feature loads, the framework collects what each refiner declares and brings (the mixin classes, the base models, the template files) and runs the shared conflict rules on it. Any collision stops startup with one `FeatureError` that lists them all.

`sales` and `bundles` below are two more refiners of `shop`, next to `collections`.

```
The refiners of this product collide, so it cannot start.
  - splent_feature_bundles and splent_feature_sales both override the template shop/list.html of splent_feature_shop. Only one refiner may override it. Keep the override in one of them, or declare them incompatible in the UVL with !(bundles & sales).
  - splent_feature_collections and splent_feature_sales both add collection_id to the model Item of splent_feature_shop. Rename it in one of the mixins, or declare them incompatible in the UVL with !(collections & sales).
```

[`product:validate`](/cli/product/validate) runs the same rules before boot (phase 4), and so does the pre-flight of `product:derive` and `product:build`. The rules are listed in [Validation](/foundations/extensibility/validation#collisions-between-refiners).

To check this early, the framework imports each refiner's and each base's `models` module before the features load, so a refiner's package `__init__` runs before its base has loaded. Keep it free of work that needs the base, and do that work in `init_feature`, which still runs in load order.

---

## Worked example of collections refining shop

`splent_feature_collections` is a full content feature (its own `Collection` model, a public archive at `/collections`, an admin screen) that also refines `splent_feature_shop`, so the items of a shop can be grouped into collections without the shop feature knowing about them. Its only refinement is a model extension.

```toml
[tool.splent.refinement]
refines = "splent_feature_shop"

[tool.splent.refinement.extends]
models = [{ target = "Item", mixin = "ItemCollectionMixin" }]
```

Everything it shows on the shop pages goes through the slots `shop` opens (`shop.list.title`, `shop.list.hero`, `shop.list.content`, `shop.detail.before_meta`, `shop.admin.list.actions`, `shop.admin.list.item_meta` and `shop.admin.form.fields`), filled from its `hooks.py`. [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose#worked-example-of-shop-and-collections) walks through the choice.

Three details are worth copying.

- **The mixin adds a nullable foreign key** (`collection_id`, `ON DELETE SET NULL`). A product with a shop and no collections never sees the column, and a product that removes a collection keeps its items.
- **The base admin form maps by model columns.** `shop` builds the saved data from `Item.__table__.columns`, so the selector `collections` puts in the `shop.admin.form.fields` slot is saved with no route in the refiner.
- **Callbacks share one context per request.** `current_context()` builds one `CollectionsContext` per request, which the slot callbacks and `inject_context_vars` share. It answers the featured collection, its items or the collection of an item, and runs a query only when something asks. With no featured collection the callbacks return an empty string and `shop` renders its own markup.

Its first migration, `col0001_collections`, creates `collection` and adds `collection_id` to `item`.

---

## See also

- [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose). When to write a refiner at all
- [Validation](/foundations/extensibility/validation). Declaration rules and collisions between refiners
- [Service locator](/foundations/extensibility/service-locator). How services are registered and resolved
- [Extension points](/foundations/extensibility/extension-points). Declaring what can be overridden
- [Template hooks](/foundations/extensibility/template-hooks). The hook system
