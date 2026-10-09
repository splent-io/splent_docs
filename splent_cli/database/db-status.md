---
layout: default
title: db:status
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/status
nav_order: 4
---

# db:status
{: .no_toc }

Show the current migration status for all tracked features.

---

## Usage

```
splent db:status
```

---

## Description

Compares the `splent_migrations` table (the applied revision of each feature) against the migration files on disk (the head revision under each feature's `migrations/versions/`) for all declared features and any features still tracked in the database. `⚠ pending` means the applied revision differs from that head.

### Example output

```
📊 Migration Status

  Feature                      Applied         Latest          Status
  ---------------------------  --------------  --------------  ------------
  splent_feature_admin         —               —               — none
  splent_feature_auth          990210b54b52    990210b54b52    ✔ synced
  splent_feature_confirmemail  126da35a357f    126da35a357f    ✔ synced
  splent_feature_notes         2dbb28857263    —               ⚠ orphan

  1 orphan(s) in DB no longer declared: splent_feature_notes
  Run 'splent db:rollback <feature>' to clean up, or ignore if tables should be kept.
```

### Status values

| Status | Meaning |
|--------|---------|
| `✔ synced` | Applied revision matches the latest migration file. |
| `⚠ pending` | Migration files exist that haven't been applied yet. Run `db:upgrade`. |
| `⚠ not applied` | Feature has migration files but none have been applied. Run `db:upgrade`. |
| `⚠ no files` | Feature is declared and has a DB entry but no migration files on disk. |
| `⚠ orphan` | Feature has a DB entry but is no longer declared in `pyproject.toml`. |
| `— none` | Feature has no migrations (neither applied nor on disk). |

The latest revision is read from the `revision` and `down_revision` lines of each script, typed (`revision: str = ...`) and merge (`down_revision = ('a', 'b')`) forms included. If a feature has two heads, the feature counts as synced when the database is at either of them. A product `pyproject.toml` that cannot be read stops the command with `Error: Cannot read the features of <product>/pyproject.toml: <reason>`.

When any feature is `⚠ pending`, `⚠ not applied` or `⚠ no files`, the table is followed by `N feature(s) out of sync. Run 'splent db:upgrade' to apply pending migrations.`

### Orphan detection

When a feature is removed from the product but its `splent_migrations` entry remains in the database, it is shown as `⚠ orphan`. Orphans are **not** counted in the "out of sync" total because `db:upgrade` cannot fix them.

To clean up an orphan entry, run `splent db:rollback <feature>`. It will detect the orphan and offer to remove the database entry.

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.
- The `splent_migrations` table must exist (created automatically by `MigrationManager` on app startup).
