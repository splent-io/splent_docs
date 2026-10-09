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

db:seed finds its seeders before it changes anything. If `<feature_name>` matches no seeders, it prints `❌ No seeders found for '<feature_name>'. Nothing was cleared or seeded.` and exits 1, even with `--reset`, so a typo never empties the database. If a `seeders.py` exists but cannot be imported (for example, it imports a module that is not installed), the error names that module, the command prints `❌ N seeders module(s) could not be loaded. Nothing was cleared or seeded.` and exits 1. A feature with no `seeders.py` is simply skipped.

---

## Options

| Option | Description |
|--------|-------------|
| `<feature_name>` | Optional. Seed only this feature, or only the product's own seeders when it is the product name. Accepts the package name (`splent_feature_auth`), the short name (`auth`) and the pyproject forms (`splent-io/splent_feature_auth@v1.2.0`). The match is exact, so `projects` never also seeds `splent_feature_research_projects`. |
| `--reset` | Clear all row data before seeding (tables, migrations, and schema are preserved). |
| `-y`, `--yes` | Skip confirmation prompts. |

---

## Description

Discovers and runs `seeders.py` from each installed feature.

### Topological execution order

Seeders run in the **same topological order** as `feature:order`. Features that depend on others always seed after their dependencies. This matters when a seeder creates data that references models from another feature (e.g. `splent_feature_auth` creates `User` records before `splent_feature_profile` creates `UserProfile` records that reference them).

The order is resolved from the product's UVL constraints, and every refiner seeds after the feature it refines, read from the refinement metadata the boot uses. If no UVL is available, the `pyproject.toml` declaration order is used, with refiners still moved after their base.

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
There is no `priority` attribute. Execution order is determined by the UVL dependency constraints and the refinements, the same mechanism used at runtime and in `feature:order`.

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
forking the feature.

This also holds when you seed a single feature. `splent db:seed splent_feature_about` prints the `↷ splent_feature_about: seeder replaced by the product` line and runs the product seeders whose `replaces` names that feature instead. `splent db:seed <product>` runs only the product's own seeders.

```
  ↷ splent_feature_about: seeder replaced by the product
✔ AboutSeeder completed.
```

A product without `seeders.py` behaves exactly as before.

### Duplicate data

If the database already contains seeded data and you run `db:seed` without `--reset`, the first seeder that inserts a duplicate row stops the run. `self.seed()` raises `SeederError` around the database's `IntegrityError`, and `db:seed` reports that seeder as having found duplicate data, says the database already contains seeded data, and ends with the hint `Run: splent db:seed --reset`.

When a seeder fails (duplicate data or any other error), the run stops at that seeder and `db:seed` exits 1. It exits 0 only after `✅ Database successfully populated.`

Use `--reset` to clear all data before re-seeding. This only deletes row data. Tables, migrations, and schema stay intact.

### Automatic seeding on a fresh database

You rarely need to run `db:seed` by hand the first time. The product's
container entrypoint seeds a **fresh** database for you when its environment
sets `RUN_DB_SEED=true`, which the generated `.env.dev.example` does (the prod
example sets `RUN_DB_SEED=false`).

1. `scripts/03_initialize_migrations.sh` checks, **before** creating any
   table, whether the database is empty (no table other than
   `splent_migrations`). If it is, it leaves a marker
   (`/tmp/splent_fresh_db`) and runs `splent db:upgrade`.
2. `scripts/04_handle_migrations.sh` applies any pending migrations and, if
   the marker is there, removes it and runs `splent db:seed -y`.

```
    applying pending migrations...
    fresh database, seeding...
```

A database that already had tables when the container started is never
seeded automatically, so restarting a product does not duplicate data.

Because `04_handle_migrations.sh` runs under `set -e`, a failed seed stops the
container start instead of leaving a running app with no seeded data. The
script removes the marker before it seeds, so a restart does not retry the
seed. Fix the error and run `splent db:seed` by hand.

{: .note }
Products generated by an older CLI decided "fresh" in `04_handle_migrations.sh`,
after `03` had already created the tables, and so never seeded. If your
product was created before this fix, bring its scripts up to date with
[`product:sync-template`](/cli/product/sync-template) (see
[`product:drift`](/cli/product/drift) for what differs).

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
- Refuses to run while the product is deployed to production (`SPLENT_ENV=prod`). The CLI then reaches the production database, and this command would change it. Go back to development first with `splent product:down --prod` and `splent product:up --dev`. See [the CLI while production is deployed](/cli/product/deploy#the-cli-while-production-is-deployed).

---

## See also

- [`feature:order`](/cli/feature/order). Inspect the topological order before seeding
- [`db:reset`](/cli/database/reset). Wipe the database
- [`db:upgrade`](/cli/database/upgrade). Apply migrations before seeding
