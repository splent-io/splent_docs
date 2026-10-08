---
layout: default
title: db:reset
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/reset
nav_order: 5
---

# db:reset
{: .no_toc }

Drop all tables (or just one feature's) and re-apply migrations from scratch.

---

## Usage

```
splent db:reset [FEATURE_NAME] [-y]
```

### Examples

Full reset with confirmation prompt.

```
splent db:reset
```

Skip the confirmation.

```
splent db:reset -y
```

Reset only one feature's tables (and the features that refine it).

```
splent db:reset notes
```

---

## Options

| Option | Description |
|--------|-------------|
| `FEATURE_NAME` | Optional. Reset only this feature. Accepts the short name (`notes`) or the package name (`splent_feature_notes`). |
| `-y`, `--yes` | Skip the confirmation prompt. |

---

## Description

Performs a **full database reset** in this order.

1. **Drops ALL tables**, including data tables, `alembic_<feature>` version tables, and `splent_migrations`. Uses `SET FOREIGN_KEY_CHECKS = 0` to handle FK constraints.
2. **Recreates** the `splent_migrations` tracking table.
3. **Clears uploaded files**.
4. **Re-applies all existing feature migrations** via `alembic upgrade head`, respecting UVL dependency order (e.g., `auth` before `profile`). Features without a `models` module (e.g. config-only features like `admin` or `phpmyadmin`) are silently skipped.

{: .warning }
> This command destroys all data in the database. Feature migration **files** are NOT deleted. Only the database is wiped and rebuilt.

### Resetting a single feature

With `FEATURE_NAME`, only that feature is reset, and every other feature's data is left untouched. Useful after changing a model or a refinement.

1. Finds the tables whose model classes live in the feature's package, and the installed features that refine it (`[tool.splent.refinement].refines`).
2. Shows what it will drop and asks for confirmation.
3. Drops those tables.
4. Deletes the `splent_migrations` rows and the `alembic_<feature>` version tables of the feature and its refiners.
5. Re-applies the migrations of the feature and its refiners.

```
Reset feature: splent_feature_notes
  tables to drop : notes
  also re-applies: splent_feature_notes_tags (refiners)
```

A feature that owns no tables (for example a refinement, whose columns live in the base feature's table) is refused with a hint to reset the base feature instead. Uploads are not cleared in this mode.

---

## Migration order

Migrations are re-applied one feature after another in the UVL dependency order, the order [`feature:order`](/cli/feature/order) shows, so a feature migrates after the features it depends on (`auth` before `profile`). Unlike [`db:upgrade`](/cli/database/upgrade), `db:reset` has no retry pass. A feature whose migration fails is reported with `❌ <feature>: <error>` and the remaining features still run. See [db:upgrade](/cli/database/upgrade#description) for how the order is resolved and when a retry is needed.

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.
- Refuses to run while the product is deployed to production (`SPLENT_ENV=prod`). The CLI then reaches the production database, and this command would change it. Go back to development first with `splent product:down --prod` and `splent product:up --dev`. See [the CLI while production is deployed](/cli/product/deploy#the-cli-while-production-is-deployed).

## See also

- [db:migrate](/cli/database/migrate). Generate new migration scripts
- [db:upgrade](/cli/database/upgrade). Apply pending migrations
- [db:status](/cli/database/status). Show current migration status
- [db:seed](/cli/database/seed). Populate the database after reset
