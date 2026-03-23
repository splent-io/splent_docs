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

Run all seeders:

```
splent db:seed
```

Seed only one feature:

```
splent db:seed splent_feature_auth
```

Reset the database before seeding:

```
splent db:seed --reset -y
```

---

## Options

| Option | Description |
|--------|-------------|
| `<feature_name>` | Optional. Seed only this feature module. |
| `--reset` | Run `db:reset` before seeding. |
| `-y`, `--yes` | Skip confirmation prompts. |

---

## Description

Discovers and runs `seeders.py` from each installed feature.

### Topological execution order

Seeders run in the **same topological order** as `feature:order` — features that depend on others always seed after their dependencies. This matters when a seeder creates data that references models from another feature (e.g. `splent_feature_auth` creates `User` records before `splent_feature_profile` creates `UserProfile` records that reference them).

The order is resolved from the product's UVL constraints. If no UVL is available, the `pyproject.toml` declaration order is used.

### Writing a seeder

Each feature's `seeders.py` must contain a class that extends `BaseSeeder` and implements `run()`:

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

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.
- Features must be installed (`splent product:sync`).

---

## See also

- [`feature:order`](/cli/feature/order) — inspect the topological order before seeding
- [`db:reset`](/cli/database/reset) — wipe the database
- [`db:upgrade`](/cli/database/upgrade) — apply migrations before seeding
