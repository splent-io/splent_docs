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

Drops every table of the active product's database and applies the migrations again from scratch, or does the same for one feature and its refiners. Use it when the schema needs rebuilding. For fresh data on the same schema, [`db:seed --reset`](/cli/database/seed) is enough.

---

## Example

```
splent db:reset
```

Only one feature's tables, and those of the features that refine it.

```
splent db:reset notes
```

## Options

| Option | Description |
|--------|-------------|
| `FEATURE_NAME` | Optional. Reset only this feature. `notes`, `splent_feature_notes` and `splent-io/splent_feature_notes@v1.2.0` all work. It must be a declared feature of the product, or it is refused before anything is dropped with `Error: '<name>' is not a feature of <product>. Declared features: ...`. |
| `-y`, `--yes` | Do not ask for confirmation. |

---

## What it does

1. Drops every table, the `alembic_<feature>` version tables and `splent_migrations` included, with `SET FOREIGN_KEY_CHECKS = 0`.
2. Recreates `splent_migrations`.
3. Empties the protected uploads, whose rows it has just dropped, as [`clear:uploads`](/cli/clear/uploads) does, in the directory the app reads (`PROTECTED_UPLOADS_DIR`, or its `instance/protected_uploads`). It does not ask again, since the reset has asked (`This will DROP all tables and empty the protected uploads. Are you sure?`). If that fails it prints `Uploads were not cleared. The reset continues.`
4. Runs `alembic upgrade head` for each feature in the UVL dependency order that [`feature:order`](/cli/feature/order) shows, so `auth` comes before `profile` and a refiner after its base. A feature without a `models` module, such as `admin` or `phpmyadmin`, is skipped.

{: .warning }
> Every row in the database is lost. The migration files stay.

### Resetting a single feature

With `FEATURE_NAME`, every other feature's data stays. Use it after changing a model or a refinement.

1. Finds the tables whose models live in the feature's package (never a sibling such as `splent_feature_notes_tags`), and the declared features that refine it, directly or through another refiner (`[tool.splent.refinement].refines`).
2. Lists every table it will drop, the refiners' included, and asks for confirmation.
3. Drops those tables, since each refiner's migrations are replayed from the first one.
4. Deletes the `splent_migrations` rows and `alembic_<feature>` tables of the feature and its refiners.
5. Applies the migrations of the feature, then of its refiners, in the product's migration order.

```
Reset feature: splent_feature_events
  tables to drop : event, edition, edition_photo, edition_sponsor, edition_staff
  also re-applies: splent_feature_editions, splent_feature_edition_staff (refiners)
```

Uploads are not cleared in this mode.

---

## Special cases

- **A migration fails.** `db:reset` has no retry pass, unlike [`db:upgrade`](/cli/database/upgrade#description). It prints `❌ <feature>: <error>`, an alembic error such as multiple heads included, runs the remaining features, and ends with `Error: Migration re-apply failed for: <features>` and exit 1 instead of `Database reset complete`.
- **The database fails during a single-feature reset.** It reports what was dropped (`Dropped so far: ...`) and `Re-run splent db:reset <feature> once the database is reachable`, and exits 1. Drops use `DROP TABLE IF EXISTS`, so running it again is safe.
- **A feature that owns no tables**, such as a refinement whose columns live in the base table, is refused with a hint to reset the base feature.
- **An unreadable `pyproject.toml`** (invalid TOML, a feature list that is not a list, one feature with two versions) stops it with `Error: Cannot read the features of <product>/pyproject.toml: <reason>` before anything is dropped.

## Requirements

- `SPLENT_APP` set, and a reachable database.
- The product is not deployed to production (`SPLENT_ENV=prod`). The CLI then reaches the production database, so the command refuses. Go back to development with `splent product:down --prod` and `splent product:up --dev`. See [the CLI while production is deployed](/cli/product/deploy#the-cli-while-production-is-deployed).

## See also

- [db:status](/cli/database/status). Migration status of each feature
- [db:seed](/cli/database/seed). Fills the database after a reset
