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

A content feature owns one content type, such as shop items, recipes or polls, with its own model and table, and renders public pages and admin screens for it.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## What is a content feature?

A content feature is a `full` [archetype](/foundations/feature-anatomy/archetypes). It bundles everything for its type, a model and table, a repository and a service, public routes with themed templates, admin screens of its own, and a seeder. This page walks through one, `splent_feature_shop`, file by file.

<figure class="splent-figure">
<svg viewBox="0 0 760 252" role="img" aria-labelledby="cf-fig-title">
  <title id="cf-fig-title">The layers of the events content feature</title>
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

  <text x="20" y="232" font-size="12" fill="var(--fg)"><tspan font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">hooks.py</tspan> links the admin screens from the sidebar, and <tspan font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">seeders.py</tspan> ships demo content.</text>
</svg>
<figcaption>Routes talk only to the service, and the templates take their look from the product's theme, so the feature looks native in any product.</figcaption>
</figure>


### One content type, one feature
{: .text-purple-000 }

**Each content type is its own feature.** Shop items, recipes and polls are three features (`splent_feature_shop`, `splent_feature_recipes`, …), each with its own table, never one generic collection or custom-post-type table.

- Each type has a **typed model** (`Item`, with `price`, `stock`, `available_from` …), with no `meta` blob and no string keys.
- Products share a type by **installing the feature**, not by copying rows between databases.
- You compose a site by **selecting features**, like any other capability of the SPL.

Every content type stays typed, versioned on its own and installable on its own.

---

## The model

`models.py` defines a plain SQLAlchemy model on `splent_framework.db.db`, with the real fields of the domain as columns.

```python
from splent_framework.db import db


class Item(db.Model):
    """Something the shop offers: a book, a course, a ticket or a gift card."""

    __tablename__ = "item"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    slug = db.Column(db.String(255), nullable=False, unique=True, index=True)
    kind = db.Column(db.String(64), default="book")  # book|course|ticket|gift_card
    summary = db.Column(db.Text, default="")
    description = db.Column(db.Text, default="")     # rich text / HTML
    price = db.Column(db.Numeric(10, 2), nullable=False, default=0)
    stock = db.Column(db.Integer, default=0)
    available_from = db.Column(db.DateTime)
    available_until = db.Column(db.DateTime)
    image = db.Column(db.String(512), default="")
    link = db.Column(db.String(512), default="")
    published = db.Column(db.Boolean, default=True)
    order = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"Item<{self.slug}>"
```

Three conventions are worth copying.

- A unique, indexed **`slug`** for clean public URLs (`/shop/<slug>`).
- A **`published`** flag, so editors hide drafts from the public site.
- An **`order`** column, so editors control the listing order.

---

## The repository

`repositories.py` extends `BaseRepository` with the queries the type needs.

```python
from __future__ import annotations

from splent_io.splent_feature_shop.models import Item
from splent_framework.repositories.BaseRepository import BaseRepository


class ShopRepository(BaseRepository):
    def __init__(self):
        super().__init__(Item)

    def list_published(self) -> list[Item]:
        return (
            Item.query.filter_by(published=True)
            .order_by(Item.order.asc(), Item.title.asc())
            .all()
        )

    def get_by_slug(self, slug: str) -> Item | None:
        return Item.query.filter_by(slug=slug).first()
```

{: .warning }
> **Start every repository with `from __future__ import annotations`.**
> `BaseRepository` defines a method named `list()`. Inside a subclass the bare name `list` is that method, not the built-in, so an annotation like `-> list[Item]` fails when the class is defined. With the import, annotations stay strings (PEP 563) and are never evaluated.

---

## The service

`services.py` extends `BaseService`, delegates to the repository, and is the only layer routes talk to. It is what the feature registers in the service locator.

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

---

## Public routes

Public routes render templates that extend the public shell, `public_base.html`, and reach the service through `service_proxy`, never by importing the class.

```python
from flask import abort, render_template

from splent_io.splent_feature_shop import shop_bp
from splent_framework.services.service_locator import service_proxy

shop_service = service_proxy("ShopService")


@shop_bp.route("/shop", methods=["GET"])
def index():
    items = shop_service.list_published()
    return render_template("shop/list.html", items=items)


@shop_bp.route("/shop/<slug>", methods=["GET"])
def detail(slug):
    item = shop_service.get_by_slug(slug)
    if item is None:
        abort(404)
    return render_template("shop/detail.html", item=item)
```

The usual pair is a **list** (`/shop`) and a **detail** (`/shop/<slug>`).

---

## Templates extend the theme

Templates live under `templates/<type>/` and {% raw %}`{% extends "public_base.html" %}`{% endraw %}, the layout of the public shell, which the product's theme feature ships (see [Theme system](/framework/theme-system)). They use the blocks the shell defines (`title`, `hero`, `content` here), the helpers the theme puts in the context and `_()` for translations. The contract does not record this dependency on the theme, as explained [below](#the-pyproject-contract).

Here is `templates/shop/list.html`.

{% raw %}
```jinja
{% extends "public_base.html" %}

{% block title %}Shop — {{ SPLENT_APP }}{% endblock %}

{% block hero %}
    <header class="hero">
        <h1>{{ _('Shop') }}</h1>
        <p>{{ _('Books, courses and tickets.') }}</p>
    </header>
{% endblock %}

{% block content %}
<div class="container section">
    <div class="card-grid">
        {% for i in items %}
        <a class="card" href="{{ url_for('shop.detail', slug=i.slug) }}">
            {% if i.image %}<img class="card__img" src="{{ i.image }}" alt="">{% endif %}
            <span class="badge">{{ i.kind }}</span>
            <h3 class="card__title">{{ i.title }}</h3>
            {% if i.summary %}<p class="card__text">{{ i.summary }}</p>{% endif %}
        </a>
        {% else %}
        <p class="card__text">{{ _('Nothing for sale yet.') }}</p>
        {% endfor %}
    </div>
</div>
{% endblock %}
```
{% endraw %}

`templates/shop/detail.html` does the same for one record, with a `prose` container for the rich-text `description`. The description is stored HTML, so it goes through the [`rich_text` filter](/framework/template-system#stored-rich-text), which cuts it down to an allowlist, and never through `| safe`, which would run any script stored in it.

{% raw %}
```jinja
{% extends "public_base.html" %}

{% block hero %}
    <header class="hero">
        <h1>{{ item.title }}</h1>
        <p>{{ item.summary }}</p>
    </header>
{% endblock %}

{% block content %}
<article class="container section">
    <div class="prose">{{ item.description | rich_text }}</div>
    <p><a href="{{ url_for('shop.index') }}">← {{ _('Back to the shop') }}</a></p>
</article>
{% endblock %}
```
{% endraw %}

The styling comes from the theme, so the **same feature looks native in any product** that installs it.

---

## Admin screens of its own

Public routes are read-only, and editors work in the admin panel. A content feature can ship its own admin screens under `/admin/<type>`, the WordPress-plugin pattern, and link them through the `layout.authenticated_sidebar` hook, instead of describing its model to the [admin resource registry](/foundations/extensibility/admin-resources).

Here is `__init__.py`, trimmed to what every content feature has.

```python
from splent_framework.blueprints.base_blueprint import create_blueprint
from splent_framework.nav.nav_registry import register_nav_item
from splent_framework.services.service_locator import register_service

from splent_io.splent_feature_shop.services import ShopService

shop_bp = create_blueprint(__name__)


def init_feature(app):
    from splent_framework.assets.asset_registry import register_asset

    # The items are managed through the feature's OWN admin screens (routes.py
    # and hooks.py), the WordPress-plugin pattern, so it does not call
    # register_admin_resource.
    register_service(app, "ShopService", ShopService)
    label = app.config.get("SHOP_NAV_LABEL", "") or "Shop"
    register_nav_item(key="shop", label=label, href="/shop", order=10)
    # The public stylesheet of the shop pages.
    register_asset(
        "css", "shop.assets", order=100, subfolder="css", filename="shop.css"
    )
```

`register_service` is what makes `service_proxy("ShopService")` resolve. `init_feature` also registers the public nav entry and the feature's stylesheet, and it is where a call to `register_settings` puts the feature's editorial settings in the admin panel (see [Feature settings](/foundations/feature-settings)).

The admin screens are plain routes in `routes.py`, behind `@login_required`, rendering templates under `templates/shop/admin/` that extend `base_template.html`, the product's admin shell. Here are the list and create screens.

```python
@shop_bp.route("/admin/shop", methods=["GET"])
@login_required
def admin_index():
    items = Item.query.order_by(Item.order.asc()).all()
    return render_template("shop/admin/list.html", items=items)


@shop_bp.route("/admin/shop/new", methods=["GET", "POST"])
@login_required
def admin_new():
    if request.method == "POST":
        data = _form_to_data(request.form)
        if not data["title"]:
            flash("Title is required.", "danger")
            return redirect(url_for("shop.admin_new"))
        data["slug"] = _unique_slug(data["title"])
        db.session.add(Item(**data))
        db.session.commit()
        flash(f"Added {data['title']}.", "success")
        return redirect(url_for("shop.admin_index"))
    return render_template("shop/admin/form.html", item=None)
```

`/admin/shop/<int:item_id>/edit`, `/move` and `/delete` complete the set. `_form_to_data` builds the saved data from `Item.__table__.columns`, so a column a refiner adds to the model is saved by the same route. That is how [collections](/foundations/extensibility/refinement#worked-example-of-collections-refining-shop) gets its collection selector saved, after putting it in the form through the `shop.admin.form.fields` slot, which `admin/form.html` renders with `hook(item)`.

The link in the admin sidebar comes from `hooks.py`.

```python
def shop_admin_link():
    """Sidebar entry for the shop's management screen (the WP-plugin pattern)."""
    active = (
        "active"
        if request.endpoint and request.endpoint.startswith("shop.admin")
        else ""
    )
    return (
        f'<li class="sidebar-item {active}">'
        f'<a class="sidebar-link" href="{url_for("shop.admin_index")}">'
        '<i class="align-middle" data-feather="shopping-bag"></i> '
        '<span class="align-middle">Shop</span>'
        "</a>"
        "</li>"
    )


register_template_hook("layout.authenticated_sidebar", shop_admin_link)
```

---

## Seeders

A `BaseSeeder` ships demo content, so a freshly derived product has something to show. It builds real model instances and hands them to `self.seed()`.

```python
from datetime import datetime

from splent_framework.seeders.BaseSeeder import BaseSeeder

from splent_io.splent_feature_shop.models import Item


class ShopSeeder(BaseSeeder):
    def run(self):
        self.seed(
            [
                Item(
                    slug="field-guide", title="A Field Guide to Software Lines", kind="book",
                    price=24, stock=40, order=1, available_from=datetime(2026, 1, 15),
                    summary="An introduction to variability, one feature at a time.",
                    description="<p>Twelve chapters, each one a small product.</p>",
                ),
                Item(
                    slug="spring-workshop", title="Spring Workshop", kind="ticket",
                    price=60, stock=25, order=2, available_from=datetime(2026, 3, 1),
                    link="https://example.org/workshop",
                    summary="A day of hands-on sessions.",
                ),
            ]
        )
```

---

## The pyproject contract

The contract makes a content feature composable. `splent feature:contract --write` generates it from the source, so it records what the code does, and `check:contracts`, `product:validate` and the `product:derive` pre-flight check it. This is the contract of `shop`.

```toml
[tool.splent.contract]
description = "A shop (books, courses, tickets and gift cards) with public list/detail and admin CRUD"
archetype = "full"

[tool.splent.contract.provides]
routes     = ["/admin/shop", "/admin/shop/<int:item_id>/delete", "/admin/shop/<int:item_id>/edit", "/admin/shop/<int:item_id>/move", "/admin/shop/new", "/shop", "/shop/<slug>"]
blueprints = ["shop_bp"]
models     = ["Item"]
commands   = ["hello"]
hooks      = ["home.section", "layout.authenticated_sidebar"]
services   = ["ShopService"]
signals    = []
translations = ["en", "es"]
docker     = []

[tool.splent.contract.requires]
features = ["gallery"]
features_optional = ["reviews"]
env_vars = ["SHOP_NAV_LABEL", "SHOP_SHOW_SOLD_OUT"]
signals  = []

[tool.splent.contract.extensible]
services  = ["ShopService"]
templates = ["shop/admin/form.html", "shop/admin/list.html", "shop/detail.html", "shop/hooks/home_section.html", "shop/list.html"]
models    = ["Item"]
hooks     = ["home.section", "layout.authenticated_sidebar", "shop.admin.form.fields", "shop.admin.list.actions", "shop.admin.list.item_meta", "shop.detail.before_meta", "shop.list.content", "shop.list.hero", "shop.list.title"]
routes    = true
```

- **`provides.routes`** and **`provides.models`** are the public and admin surface and the `Item` table.
- **`requires.features = ["gallery"]`** comes from the seeder, which imports `GalleryService` to store the seed pictures. **`features_optional = ["reviews"]`** comes from a `service_proxy("ReviewsService")` call wrapped in `try`, which shows an item's rating when `reviews` is installed.
- **Extending `public_base.html` is invisible to the generator**, which reads imports and `service_proxy` calls, not template inheritance, so nothing here names the theme feature. A dependency that must be enforced and that static analysis cannot find goes in `requires.features_manual`, which survives regeneration.
- **`extensible.templates`** lists the templates a refiner may override, and **`extensible.hooks`** the slots the feature opens or fills. `collections` fills the seven slots `shop` opens on its pages, without overriding any template. See [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose#worked-example-of-shop-and-collections).

---

## Checklist

To build a new content feature, `recipes` say, copy the shape of shop.

1. **Model**. A typed `Recipe` model with its own `__tablename__`, a unique indexed `slug`, `published` and `order`.
2. **Repository**. Extends `BaseRepository`; **start the file with `from __future__ import annotations`**; add `list_published()` / `get_by_slug()`.
3. **Service**. Extends `BaseService`, delegates to the repository.
4. **Routes**. Public `index` + `detail`, resolved via `service_proxy`, rendering templates. Admin `list`, `new`, `edit` and `delete` under `/admin/recipes`, behind `@login_required`.
5. **Templates**. Public ones under `templates/recipes/`, extending `public_base.html`. Admin ones under `templates/recipes/admin/`, extending `base_template.html`.
6. **`init_feature`** and **`hooks.py`**. Call `register_service(...)` and `register_nav_item(...)`, and register a `layout.authenticated_sidebar` hook for the admin link.
7. **Seeder**. A `BaseSeeder` with a few real records.
8. **Contract**. Run `splent feature:contract --write` and read what it inferred. Put in `requires.features_manual` anything static analysis cannot see.

---

## See also

- [Archetypes](/foundations/feature-anatomy/archetypes). Content features are the `full` archetype
- [Feature contract](/foundations/feature-anatomy/contract). The `pyproject.toml` `[tool.splent.contract]` block
- [Directory structure](/foundations/feature-anatomy/directory-structure). Where each file lives
