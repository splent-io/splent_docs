---
layout: default
title: db:migrate
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/migrate
nav_order: 1
---

# db:migrate
{: .no_toc }

Generates Alembic migration scripts from model changes, for every editable feature or for one. It never applies them. Review the files, then run [`db:upgrade`](/cli/database/upgrade).

---

## Example

```
splent db:migrate splent_feature_notes_tags -m "add tags column to notes"
```

A blank migration to write by hand, such as a data migration.

```
splent db:migrate splent_feature_notes --empty -m "backfill note titles"
```

## Options

| Option | Description |
|--------|-------------|
| `FEATURE` | Optional. Only this feature. `notes`, `splent_feature_notes`, `splent_feature_notes@v1.2.0` and `splent-io/splent_feature_notes@v1.2.0` all name `splent_feature_notes`. |
| `-m MESSAGE` | The migration message. Defaults to the feature name. |
| `--empty` | Write a blank migration and keep it for editing. Needs `FEATURE`. |

---

## What it does

1. Visits the features in the UVL dependency order that [`feature:order`](/cli/feature/order) shows, so `notes` comes before `reports` when the UVL says `reports => notes`, and a refiner after the feature it refines.
2. Skips a pinned feature with a dimmed `skipping <feature> (pinned, ...)` line. Its migrations ship with its release.
3. Runs `alembic revision --autogenerate` in the feature's `migrations/`, found through the product's `features/` links, or through `importlib` for a pip-installed feature.
4. Deletes a generated script that has no schema change, so no stub with only `pass` piles up.

Each feature writes to its own version table, `alembic_<feature>`, and reports one line.

| Line | Meaning |
|------|---------|
| `✔ <feature>: up to date` | No change |
| `📝 <feature>: new migration generated` | A script was written |
| `📝 <feature>: blank migration generated — edit upgrade()/downgrade() and run 'splent db:upgrade'` | With `--empty` |
| `❌ <feature>: migration generation failed (<alembic error>)` | The others still run. The command ends with `Error: Migration generation failed for: <features>` and exits 1 |

[Per-feature migration system](/framework/database#per-feature-migration-system) describes the `migrations/` layout and the `splent_migrations` table.

---

## Refinement features

A refiner adds columns to its base feature's table through a mixin injected at runtime (`refine_model`). The framework tags every injected column with the refiner that added it, so the two features' migrations never step on each other.

| Run on | What autogenerate writes |
|--------|--------------------------|
| The base feature | Its own columns. It leaves out every refiner column with its indexes, unique constraints and foreign keys, so it never adds one and never drops one already in the database |
| A refiner | The columns its mixins inject into the base table, with their indexes and foreign keys, plus the refiner's own tables. Never the base table or the base's own columns |

The base table has to exist first, so upgrade the base before you migrate the refiner.

```
splent db:upgrade splent_feature_notes
splent db:migrate splent_feature_notes_tags -m "add tags column to notes"
```

To remove a column from a mixin, write its `drop_column` by hand in the refiner's migration. Autogenerate then stops counting it as the refiner's, so the refiner's `db:migrate` leaves it alone and the base's next `db:migrate` would drop it. Take that drop out of the base's migration. [Tutorial 6 (Extend with refinement)](/tutorials/refinement) walks through the whole case.

---

## Special cases

- **An unreadable `pyproject.toml`** (invalid TOML, a feature list that is not a list, one package with two versions) stops it with `Error: Cannot read the features of <product>/pyproject.toml: <reason>`.

## Requirements

- `SPLENT_APP` set, and a reachable database.
- A `migrations/` directory in the feature.

## See also

- [db:status](/cli/database/status). Migration status of each feature
- [db:rollback](/cli/database/rollback). Rolls back migrations
- [db:reset](/cli/database/reset). Drops the tables and migrates again
