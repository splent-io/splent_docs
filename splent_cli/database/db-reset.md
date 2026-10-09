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
| `FEATURE_NAME` | Optional. Reset only this feature. Accepts the short name (`notes`), the package name (`splent_feature_notes`) or the pyproject form with org and version (`splent-io/splent_feature_notes@v1.2.0`). It must be one of the product's declared features. Any other name is refused before anything is dropped, with `Error: '<name>' is not a feature of <product>. Declared features: ...`. |
| `-y`, `--yes` | Skip the confirmation prompt. |

---

## Description

Performs a **full database reset** in this order.

1. **Drops ALL tables**, including data tables, `alembic_<feature>` version tables, and `splent_migrations`. Uses `SET FOREIGN_KEY_CHECKS = 0` to handle FK constraints.
2. **Recreates** the `splent_migrations` tracking table.
3. **Clears uploaded files** (the same directory as [`clear:uploads`](/cli/clear/uploads)). If they cannot be cleared, it prints `Uploads were not cleared. The reset continues.` and the migrations still run.
4. **Re-applies all existing feature migrations** via `alembic upgrade head`, respecting UVL dependency order (e.g., `auth` before `profile`). Features without a `models` module (e.g. config-only features like `admin` or `phpmyadmin`) are silently skipped.

If the product's `pyproject.toml` cannot be read (invalid TOML, a feature list that is not a list, one feature declared with two versions), the command stops with `Error: Cannot read the features of <product>/pyproject.toml: <reason>` before dropping anything.

{: .warning }
> This command destroys all data in the database. Feature migration **files** are NOT deleted. Only the database is wiped and rebuilt.

### Resetting a single feature

With `FEATURE_NAME`, only that feature is reset, and every other feature's data is left untouched. Useful after changing a model or a refinement.

1. Finds the tables whose model classes live in the feature's package (the package or its submodules, never a sibling such as `splent_feature_notes_tags`), and the declared features that refine it, directly or through another refiner (`[tool.splent.refinement].refines`).
2. Shows every table it will drop, the refiners' tables included, and asks for confirmation.
3. Drops the feature's tables and the tables its refiners own, since each refiner's migrations are replayed from the first one.
4. Deletes the `splent_migrations` rows and the `alembic_<feature>` version tables of the feature and its refiners.
5. Re-applies the migrations of the feature and then of its refiners, in the product's migration order.

```
Reset feature: splent_feature_events
  tables to drop : event, edition, edition_photo, edition_sponsor, edition_staff
  also re-applies: splent_feature_editions, splent_feature_edition_staff (refiners)
```

If the database fails while the tables are dropped or their tracking is cleared, the command reports what was dropped (`Dropped so far: ...`) and `Re-run splent db:reset <feature> once the database is reachable`, and exits with status 1. Drops use `DROP TABLE IF EXISTS`, so repeating it is safe.

A feature that owns no tables (for example a refinement, whose columns live in the base feature's table) is refused with a hint to reset the base feature instead. Uploads are not cleared in this mode.

---

## Migration order

Migrations are re-applied one feature after another in the UVL dependency order, the order [`feature:order`](/cli/feature/order) shows, so a feature migrates after the features it depends on (`auth` before `profile`) and a refiner after its base. Unlike [`db:upgrade`](/cli/database/upgrade), `db:reset` has no retry pass. A feature whose migration fails, an alembic error such as multiple heads included, is reported with `❌ <feature>: <error>` and the remaining features still run. The command then ends with `Error: Migration re-apply failed for: <features>` and exits with status 1 instead of printing `Database reset complete`. See [db:upgrade](/cli/database/upgrade#description) for how the order is resolved and when a retry is needed.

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
