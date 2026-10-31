---
layout: default
title: Content features
parent: Feature anatomy
grand_parent: Foundations
permalink: /foundations/feature-anatomy/content-features
nav_order: 5
---

# Content features
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Introduction

A content feature owns one content type, such as shop items, recipes or polls, with its own model and table. It renders public pages and admin screens for it. It is a `full` [archetype](/foundations/feature-anatomy/archetypes), and this page walks through one, `splent_feature_shop`.

```bash
splent feature:create splent-io/splent_feature_shop
```

<figure class="splent-figure">
<svg viewBox="0 0 760 252" role="img" aria-labelledby="cf-fig-title">
  <title id="cf-fig-title">The layers of the shop content feature</title>
  <defs>
    <marker id="cf-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="80" width="120" height="80" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="80" y="106" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Model</text>
  <text x="80" y="128" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">Item</text>
  <text x="80" y="146" text-anchor="middle" font-size="11" fill="var(--fg-muted)">its own table</text>

  <line x1="142" y1="120" x2="158" y2="120" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cf-arrow)"/>

  <rect x="162" y="80" width="120" height="80" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="222" y="106" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Repository</text>
  <text x="222" y="128" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">ShopRepository</text>
  <text x="222" y="146" text-anchor="middle" font-size="11" fill="var(--fg-muted)">the queries</text>

  <line x1="284" y1="120" x2="300" y2="120" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cf-arrow)"/>

  <rect x="304" y="80" width="120" height="80" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="364" y="106" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Service</text>
  <text x="364" y="128" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">ShopService</text>
  <text x="364" y="146" text-anchor="middle" font-size="11" fill="var(--fg-muted)">in the locator</text>

  <path d="M 426 108 C 436 108, 434 75, 442 75" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cf-arrow)"/>
  <path d="M 426 132 C 436 132, 434 165, 442 165" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cf-arrow)"/>

  <rect x="446" y="40" width="140" height="70" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="516" y="62" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Public routes</text>
  <text x="516" y="82" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">/shop</text>
  <text x="516" y="98" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">/shop/&lt;slug&gt;</text>

  <rect x="446" y="130" width="140" height="70" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="516" y="152" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Admin routes</text>
  <text x="516" y="172" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">/admin/shop/...</text>
  <text x="516" y="188" text-anchor="middle" font-size="11" fill="var(--fg-muted)">behind login</text>

  <line x1="588" y1="75" x2="604" y2="75" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cf-arrow)"/>
  <line x1="588" y1="165" x2="604" y2="165" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cf-arrow)"/>

  <rect x="608" y="40" width="132" height="70" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="674" y="62" text-anchor="middle" font-size="11" fill="var(--fg-muted)">extends</text>
  <text x="674" y="82" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">public_base.html</text>
  <text x="674" y="98" text-anchor="middle" font-size="11" fill="var(--fg-muted)">from the theme</text>

  <rect x="608" y="130" width="132" height="70" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="674" y="152" text-anchor="middle" font-size="11" fill="var(--fg-muted)">extends</text>
  <text x="674" y="172" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">base_template.html</text>
  <text x="674" y="188" text-anchor="middle" font-size="11" fill="var(--fg-muted)">the admin shell</text>

  <text x="20" y="232" font-size="12" fill="var(--fg)"><tspan font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">init_feature</tspan> adds the admin screens to the sidebar, and <tspan font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">seeders.py</tspan> ships demo content.</text>
</svg>
<figcaption>Routes talk only to the service, and the templates take their look from the product's theme, so the feature looks native in any product.</figcaption>
</figure>

Each content type is its own feature, with its own typed table. Shop items, recipes and polls are three features, never one generic table. A product gets a type by installing the feature, and you compose a site by selecting features.

---

## Writing the model
{: #the-model }

```python
from splent_framework.db import db


class Item(db.Model):
    __tablename__ = "item"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    slug = db.Column(db.String(255), nullable=False, unique=True, index=True)
    summary = db.Column(db.Text, default="")
    description = db.Column(db.Text, default="")     # rich text
    price = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    available_from = db.Column(db.DateTime)
    published = db.Column(db.Boolean, default=True)
    order = db.Column(db.Integer, default=0)
```

Give the model the real fields of the domain as columns. A unique `slug` gives clean public URLs, `published` hides drafts, and `order` lets editors sort the list.

---

## Writing the repository and the service
{: #the-repository }

```python
from __future__ import annotations

from splent_io.splent_feature_shop.models import Item
from splent_framework.repositories.BaseRepository import BaseRepository


class ShopRepository(BaseRepository):
    def __init__(self):
        super().__init__(Item)

    def list_published(self) -> list[Item]:
        return Item.query.filter_by(published=True).order_by(Item.order.asc()).all()

    def get_by_slug(self, slug: str) -> Item | None:
        return Item.query.filter_by(slug=slug).first()
```

{: .warning }
> Start every repository with `from __future__ import annotations`. `BaseRepository` defines a method named `list()`, so inside a subclass an annotation like `-> list[Item]` would fail when the class is defined.

```python
from splent_io.splent_feature_shop.repositories import ShopRepository
from splent_framework.services.BaseService import BaseService


class ShopService(BaseService):
    def __init__(self):
        super().__init__(ShopRepository())

    def list_published(self):
        return self.repository.list_published()

    def get_by_slug(self, slug: str):
        return self.repository.get_by_slug(slug)
```

The service is the only layer routes talk to.

---

## Registering the feature
{: #registering-the-feature }

```python
from splent_framework.blueprints.base_blueprint import create_blueprint
from splent_framework.nav.nav_registry import register_nav_item
from splent_framework.services.service_locator import register_service

from splent_io.splent_feature_shop.services import ShopService

shop_bp = create_blueprint(__name__)


def init_feature(app):
    register_service(app, "ShopService", ShopService)
    register_nav_item(key="shop", label="Shop", href="/shop", order=10)
```

`register_service` makes `service_proxy("ShopService")` resolve, and `register_nav_item` adds the public menu entry. `init_feature` is also where `register_settings` puts editorial settings in the admin panel. See [Feature settings](/foundations/feature-settings).

---

## Serving the public pages
{: #public-routes }

```python
from flask import abort, render_template

from splent_io.splent_feature_shop import shop_bp
from splent_framework.services.service_locator import service_proxy

shop_service = service_proxy("ShopService")


@shop_bp.route("/shop", methods=["GET"])
def index():
    return render_template("shop/list.html", items=shop_service.list_published())


@shop_bp.route("/shop/<slug>", methods=["GET"])
def detail(slug):
    item = shop_service.get_by_slug(slug)
    if item is None:
        abort(404)
    return render_template("shop/detail.html", item=item)
```

The usual pair is a list and a detail page.

### Extending the theme
{: #templates-extend-the-theme }

Templates live under `templates/shop/` and extend `public_base.html`, the public layout the product's theme ships. See [Theme system](/framework/theme-system).

{% raw %}
```jinja
{% extends "public_base.html" %}

{% block title %}{{ _('Shop') }}{% endblock %}

{% block content %}
<article class="container section">
    <h1>{{ item.title }}</h1>
    <div class="prose">{{ item.description | rich_text }}</div>
</article>
{% endblock %}
```
{% endraw %}

The styling comes from the theme, so the same feature looks native in any product. Stored HTML goes through the [`rich_text` filter](/framework/template-system#stored-rich-text), never through `| safe`, which would run any script stored in it.

---

## Adding admin screens of its own
{: #admin-screens-of-its-own }

Editors work in the admin panel. A content feature can ship its own screens under `/admin/<type>`, behind `@login_required`, rendering templates that extend `base_template.html`, the product's admin shell.

```python
@shop_bp.route("/admin/shop", methods=["GET"])
@login_required
def admin_index():
    items = Item.query.order_by(Item.order.asc()).all()
    return render_template("shop/admin/list.html", items=items)
```

Add `new`, `edit` and `delete` the same way. Build the saved data from `Item.__table__.columns`, so a column a refiner adds is saved by the same route, as [collections](/foundations/extensibility/refinement#worked-example-of-collections-refining-shop) does.

Link the screens from the admin sidebar through the [menu registry](/framework/menus-and-shells#menu-entries).

```python
from splent_framework.nav.menu_registry import register_menu_item

register_menu_item("shop_admin", "Shop", endpoint="shop.admin_index",
                   icon="shopping-bag", section="admin")
```

Or describe the model to the [admin resource registry](/foundations/extensibility/admin-resources) and let a panel draw the screens.

---

## Shipping demo content
{: #seeders }

```python
from splent_framework.seeders.BaseSeeder import BaseSeeder

from splent_io.splent_feature_shop.models import Item


class ShopSeeder(BaseSeeder):
    def run(self):
        self.seed([
            Item(slug="field-guide", title="A Field Guide to Software Lines",
                 price=24, order=1, summary="Variability, one feature at a time."),
        ])
```

A freshly derived product then has something to show.

---

## Checking the contract
{: #the-pyproject-contract }

```bash
splent feature:contract splent_feature_shop --write
```

Read what it inferred. The generator reads imports and `service_proxy` calls, not template inheritance, so nothing names the theme feature your templates extend. Put a dependency it cannot see in `requires.features_manual`. See [Contract and dependencies](/foundations/feature-anatomy/contract).

---

## Checklist

To build a new content feature, `recipes` say, copy the shape of shop.

1. A typed `Recipe` model with its own table, a unique `slug`, `published` and `order`.
2. A repository on `BaseRepository`, starting with `from __future__ import annotations`.
3. A service on `BaseService`, registered in `init_feature`.
4. Public `index` and `detail` routes through `service_proxy`, and admin screens behind `@login_required`.
5. Public templates extending `public_base.html`, admin ones extending `base_template.html`.
6. A menu entry for the admin screens.
7. A seeder with a few real records.
8. `splent feature:contract --write`, then read what it inferred.

---

## See also

- [Archetypes](/foundations/feature-anatomy/archetypes), content features are `full`
- [Contract and dependencies](/foundations/feature-anatomy/contract), the contract block
- [Directory structure](/foundations/feature-anatomy/directory-structure), where each file lives
