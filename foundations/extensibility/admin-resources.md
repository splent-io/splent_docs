---
layout: default
title: Admin resources
parent: Extensibility
grand_parent: Foundations
permalink: /foundations/extensibility/admin-resources
nav_order: 2
---

# Admin resources
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A content feature describes in the admin resource registry how its model appears in an admin panel, with a label, an icon, a menu group, list columns and field widgets. The data stays in the feature's own table.

{: .warning }
> The framework draws no screen from the registry. Its labels, groups, icons, columns and widgets show only in a panel that reads it. A panel that serves generic CRUD screens for every `db.Model` ignores them.

A content feature can also ship [admin screens of its own](/foundations/feature-anatomy/content-features#admin-screens-of-its-own).

---

## Registering a resource
{: #registering-a-resource }

Call `register_admin_resource` from your feature's `init_feature(app)`. Only the model is required.

```python
# splent_feature_shop/__init__.py
from splent_framework.admin import register_admin_resource

from splent_io.splent_feature_shop.models import Item


def init_feature(app):
    register_admin_resource(
        Item,
        name="item",
        label="Item",
        label_plural="Items",
        icon="shopping-bag",
        group="Catalogue",
        order=10,
        list_columns=["title", "kind", "price", "available_from"],
        field_widgets={"description": "richtext", "image": "image", "published": "bool"},
        feature="shop",
    )
```

Registering the same `name` again replaces the entry, so a refiner can change another feature's resource. Never call `register_admin_resource()` from a request handler, since the registry is read-only while requests are served.

### Backing several entries with one table
{: #scope-and-create_defaults }

`scope` filters the list, and `create_defaults` forces values on create, so a record made through an entry lands inside its scope.

```python
register_admin_resource(Page, name="news_page", label="News page",
                        scope={"collection": "news"},
                        create_defaults={"collection": "news"})
register_admin_resource(Page, name="info_page", label="Info page",
                        scope={"collection": "info"},
                        create_defaults={"collection": "info"})
```

Look such a model up with `get_admin_resource(name)`, since a lookup by model cannot tell the entries apart.

---

## Reading the registry
{: #reading-the-registry }

```python
from splent_framework.admin import get_admin_groups

for group, resources in get_admin_groups().items():
    ...
```

| Function | Returns |
|----------|---------|
| `get_admin_resource(name)` | One resource, or `None` |
| `get_admin_resource_for_model(model_name)` | The resource of that model class, or `None` (with a warning when several use it) |
| `get_admin_resources()` | Every resource by name, in insertion order |
| `get_admin_groups()` | Resources by menu group, each sorted by `(order, label)` |
| `clear_admin_resources()` | Empties the registry, for test teardown |

---

## Reference

### Fields
{: #adminresource-fields }

| Field | Default | Meaning |
|-------|---------|---------|
| `model` | Required | The SQLAlchemy model class |
| `name` | `model.__name__.lower()` | URL-safe key, and the registry key |
| `label` | `model.__name__` | Singular label |
| `label_plural` | `label` plus `s` | Plural label for the menu |
| `icon` | `"file"` | Feather icon name |
| `group` | `"Content"` | Menu section |
| `order` | `100` | Sort order within the group |
| `list_columns` | `None` | Columns of the list view. `None` lets the panel choose |
| `search_fields` | `[]` | Columns the search box queries |
| `field_widgets` | `{}` | Widget hint per column |
| `readonly_fields` | `[]` | Columns shown but not editable |
| `scope` | `{}` | Query filter of the list |
| `create_defaults` | `{}` | Values forced on create |
| `feature` | `None` | Short name of the owning feature |

### Widgets
{: #widgets }

`text`, `textarea`, `richtext`, `number`, `bool`, `date`, `datetime`, `select`, `fk` (a picker for the related record), `image`, `url`, `slug` and `color`. A column without a hint is meant to get a default from its type.
