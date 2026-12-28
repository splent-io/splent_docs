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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`db:status` shows, for each feature, the revision applied in the database and the latest one in its migration files.

```bash
splent db:status
```

```
📊 Migration Status

  Feature                      Applied         Latest          Status
  ---------------------------  --------------  --------------  ------------
  splent_feature_landing       -               -               none
  splent_feature_notes         990210b54b52    990210b54b52    ✔ synced
  splent_feature_reports       126da35a357f    126da35a357f    ✔ synced
  splent_feature_memos         2dbb28857263    -               ⚠ orphan

  1 orphan(s) in DB no longer declared: splent_feature_memos
  Their tables are still there. To drop them, add the feature back and run 'splent db:rollback <feature> --to-base'. Without adding it back, db:rollback only forgets the entry.
```

It lists every feature with a `migrations/` folder and every feature the database still tracks in `splent_migrations`.

| Status | Meaning | What to do |
|--------|---------|------------|
| synced | The applied revision is the latest file's | Nothing |
| pending | Some files are not applied yet | `splent db:upgrade` |
| not applied | The feature has migration files and none is applied | `splent db:upgrade` |
| no files | Declared and applied, with no migration files on disk | Bring the scripts back, since `db:upgrade` and `db:rollback` need them |
| orphan | Applied, but the feature left `pyproject.toml` | [Drop its tables](/cli/feature/remove#tables), or let [`db:rollback <feature>`](/cli/database/rollback) forget its entry |
| none | No migrations, applied or on disk | Nothing |

---

## Failing when the schema is behind

```bash
splent db:status --check
```

With `--check` it exits 1 when a feature is pending, not applied or with no files. These are the features counted in the closing `N feature(s) out of sync` line. Orphans are not counted.

The product's start runs it when `SPLENT_MIGRATE_ON_START=check`. See [Migrating when the product starts](/framework/database#startup-script-integration).

A feature with two heads is synced when the database is at either of them.

---

## Errors

| Message | What to do |
|---------|------------|
| `❌ Could not read splent_migrations: ...` | The database did not answer. Check it is reachable and run it again |
| `Error: Cannot read the features of <product>/pyproject.toml: <reason>` | Fix the TOML, or the feature list it names |

It needs a selected product (`SPLENT_APP`) and a reachable database.
