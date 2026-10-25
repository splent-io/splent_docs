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

Shows, for every declared feature and every feature still tracked in the database, the revision applied in `splent_migrations` next to the head revision of its migration files.

---

## Example

```
splent db:status
```

```
📊 Migration Status

  Feature                      Applied         Latest          Status
  ---------------------------  --------------  --------------  ------------
  splent_feature_landing       —               —               — none
  splent_feature_notes         990210b54b52    990210b54b52    ✔ synced
  splent_feature_reports       126da35a357f    126da35a357f    ✔ synced
  splent_feature_memos         2dbb28857263    —               ⚠ orphan

  1 orphan(s) in DB no longer declared: splent_feature_memos
  Run 'splent db:rollback <feature>' to clean up, or ignore if tables should be kept.
```

---

## Statuses

| Status | Meaning |
|--------|---------|
| `✔ synced` | The applied revision is the latest file's |
| `⚠ pending` | Files not applied yet. Run `db:upgrade` |
| `⚠ not applied` | The feature has migration files and none is applied. Run `db:upgrade` |
| `⚠ no files` | Declared, with a database entry, but no migration files on disk |
| `⚠ orphan` | A database entry for a feature removed from `pyproject.toml` |
| `— none` | No migrations, applied or on disk |

When any feature is `⚠ pending`, `⚠ not applied` or `⚠ no files`, the table is followed by `N feature(s) out of sync. Run 'splent db:upgrade' to apply pending migrations.` Orphans are not counted there, since `db:upgrade` cannot fix them. [`db:rollback <feature>`](/cli/database/rollback) offers to remove an orphan's entry.

The latest revision comes from the `revision` and `down_revision` lines of each script, the typed (`revision: str = ...`) and merge (`down_revision = ('a', 'b')`) forms included. A feature with two heads is synced when the database is at either of them.

## Options

| Option | Description |
|--------|-------------|
| `--check` | Exit 1 when a feature is `⚠ pending`, `⚠ not applied` or `⚠ no files`, after the table. An orphan does not count. The product's start runs it with `SPLENT_MIGRATE_ON_START=check`, so a web container never serves on a schema its code is ahead of. See [Startup script integration](/framework/database#startup-script-integration) |

## Special cases

- **An unreadable `pyproject.toml`** stops it with `Error: Cannot read the features of <product>/pyproject.toml: <reason>`.

## Requirements

- `SPLENT_APP` set, and a reachable database.
- The `splent_migrations` table, which `MigrationManager` creates when the app starts.
