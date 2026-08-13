---
layout: default
title: db:seed
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/seed
nav_order: 8
---

# db:seed
{: .no_toc }

Populate the database using feature-level seeders, in topological dependency order.
{: .fs-4 .fw-300 }

---

## Usage

```
splent db:seed [<feature_name>] [--reset] [-y]
```

---

## Examples

Run all seeders.

```
splent db:seed
```

Seed only one feature.

```
splent db:seed splent_feature_auth
```

Clear all data and re-seed from scratch.

```
splent db:seed --reset -y
```

This deletes all row data (using `DELETE`, not `DROP`). Tables, migrations, and schema stay intact.

---

## Options

| Option | Description |
|--------|-------------|
| `<feature_name>` | Optional. Seed only this feature module. |
| `--reset` | Clear all row data before seeding (tables, migrations, and schema are preserved). |
| `-y`, `--yes` | Skip confirmation prompts. |

---

## Description

Discovers and runs `seeders.py` from each installed feature.

### Topological execution order

Seeders run in the **same topological order** as `feature:order`. Features that depend on others always seed after their dependencies. This matters when a seeder creates data that references models from another feature (e.g. `splent_feature_auth` creates `User` records before `splent_feature_profile` creates `UserProfile` records that reference them).

The order is resolved from the product's UVL constraints. If no UVL is available, the `pyproject.toml` declaration order is used.

### Writing a seeder

Each feature's `seeders.py` must contain a class that extends `BaseSeeder` and implements `run()`.

```python
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_io.splent_feature_auth.models import User

class AuthSeeder(BaseSeeder):

    def run(self):
        users = [
            User(email="admin@example.com", password="secret"),
        ]
        self.seed(users)
```

`self.seed(data)` inserts a list of model instances and returns them with database IDs assigned. It raises `SeederError` on integrity violations.

{: .note }
There is no `priority` attribute. Execution order is determined exclusively by the UVL dependency constraints, the same mechanism used at runtime and in `feature:order`.

### Product seeders

Features seed the content every product of the line shares. Anything a single
product decides for itself (its about page, its own copy) belongs to the
product, in `src/<product>/seeders.py`. Product seeders run after all feature
seeders, once the shared content they build on is in place.

```python
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_io.splent_feature_about.models import AboutSection

class AboutSeeder(BaseSeeder):
    replaces = ("splent_io.splent_feature_about",)

    def run(self):
        self.seed([
            AboutSection(slug="who-we-are", title="Who we are", content="..."),
        ])
```

`replaces` names feature seeder modules the product takes over. Those feature
seeders are skipped entirely, so a product can own a feature's content without
forking the feature:

```
  ↷ about: seeder replaced by the product
✔ AboutSeeder completed.
```

A product without `seeders.py` behaves exactly as before.

### Duplicate data

If the database already contains seeded data and you run `db:seed` without `--reset`, seeders will fail on duplicate entries.

```
❌ AuthSeeder: duplicate data detected.
   The database already contains seeded data.
   Run: splent db:seed --reset
```

Use `--reset` to clear all data before re-seeding. This only deletes row data. Tables, migrations, and schema stay intact.

### `--reset` vs `db:reset`

| Command | What it does |
|---------|-------------|
| `db:seed --reset` | Clears row data (`DELETE`), then seeds. Schema untouched. |
| `db:reset` | Drops ALL tables (`DROP`), re-applies migrations, recreates schema. |

Use `db:seed --reset` for day-to-day development. Use `db:reset` only when the schema itself needs to be rebuilt from scratch.

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.
- Features must be installed (`splent product:resolve`).

---

## See also

- [`feature:order`](/cli/feature/order). Inspect the topological order before seeding
- [`db:reset`](/cli/database/reset). Wipe the database
- [`db:upgrade`](/cli/database/upgrade). Apply migrations before seeding
