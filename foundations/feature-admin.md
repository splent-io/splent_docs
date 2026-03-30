---
layout: default
title: Admin feature
parent: Foundations
permalink: /foundations/feature-admin
nav_order: 5
---

# Admin feature
{: .no_toc }

`splent_feature_admin` is a development-only feature that provides an auto-generated CRUD admin panel for all models registered in the product. It discovers SQLAlchemy models at runtime and renders list, create, edit, and delete views without any per-model configuration.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Overview

The admin feature introspects all `db.Model` subclasses loaded by the product's features and generates a web interface for browsing and managing records. It has **no models of its own** -- it operates entirely on models defined by other features.

Key characteristics:

- **Environment**: `dev` only (declared in the feature contract)
- **Dependency**: Requires `splent_feature_auth` (all routes are protected by `@login_required`)
- **Zero configuration**: Works automatically with any SQLAlchemy models

---

## Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/admin` | GET | Dashboard showing all discovered models with record counts |
| `/admin/<model_name>` | GET | Paginated list of records for a model |
| `/admin/<model_name>/create` | GET, POST | Create a new record |
| `/admin/<model_name>/<id>` | GET, POST | Edit an existing record |
| `/admin/<model_name>/<id>/delete` | GET, POST | Delete confirmation and execution |

All routes require authentication via the `@login_required` decorator from `splent_feature_auth`.

---

## How it works

### Model discovery

The admin service discovers models by querying SQLAlchemy's model registry:

```python
def get_models() -> dict[str, type]:
    return {cls.__name__: cls for cls in db.Model.__subclasses__()}
```

This returns every model class registered by any loaded feature (e.g. `User` from `splent_feature_auth`, `Profile` from `splent_feature_profile`).

### Column introspection

For each model, the service uses SQLAlchemy's `inspect()` to read column metadata:

```python
def get_columns(model: type) -> list[dict]:
    mapper = sa_inspect(model)
    cols = []
    for col in mapper.columns:
        cols.append({
            "name": col.name,
            "type": str(col.type),
            "primary_key": col.primary_key,
            "nullable": col.nullable,
            "foreign_key": ...,
        })
    return cols
```

The list view limits columns to 7 and skips `TEXT`, `BLOB`, and `JSON` types for readability.

### CRUD operations

The admin service handles record creation, update, and deletion by filtering form data against valid (non-primary-key) columns and applying the changes via SQLAlchemy sessions. Empty strings on nullable columns are converted to `None`.

---

## Template hooks

The admin feature registers a navbar hook so that authenticated users see an "Admin" link:

```python
from splent_framework.hooks.template_hooks import register_template_hook

def admin_navbar_link():
    return (
        '<li class="nav-item">'
        f'<a class="nav-link" href="{url_for("admin.dashboard")}">Admin</a>'
        '</li>'
    )

register_template_hook("layout.navbar.authenticated", admin_navbar_link)
```

This uses the `layout.navbar.authenticated` hook point, which is rendered in the product's base layout template for logged-in users.

---

## Seeder

The admin feature ships a seeder that creates a default admin user:

```python
class AdminSeeder(BaseSeeder):
    priority = 0  # Run before other seeders

    def run(self):
        admin = User(email="admin@admin.com", password="admin", active=True)
        self.seed([admin])
```

Run it with:

```bash
splent db:seed
```

---

## Feature contract

From `pyproject.toml`:

```toml
[tool.splent.contract]
description = "Auto-generated CRUD admin panel for all product models"
env = "dev"

[tool.splent.contract.provides]
routes = ["/admin", "/admin/<model_name>", ...]
blueprints = ["admin_bp"]
hooks = ["layout.navbar.authenticated"]

[tool.splent.contract.requires]
features = ["auth"]
```

The `env = "dev"` declaration means this feature is only loaded when `SPLENT_ENV=dev`. It should be listed under `features_dev` in the product's `pyproject.toml`.

---

## Templates

The feature includes four templates under `templates/admin/`:

| Template | Used by |
|----------|---------|
| `dashboard.html` | Dashboard route -- lists all models with record counts |
| `list.html` | Model list route -- paginated table of records |
| `form.html` | Create and edit routes -- dynamic form based on column metadata |
| `delete.html` | Delete route -- confirmation page |

---

## Adding to a product

Add the feature to the `features_dev` list in the product's `pyproject.toml`:

```toml
[tool.splent]
features_dev = [
    "splent-io/splent_feature_admin",
]
```

Since it depends on `splent_feature_auth`, the auth feature must be in `features` (or `features_dev`). The UVL-based load order resolver ensures auth is loaded before admin.
