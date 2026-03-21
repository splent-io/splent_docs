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

Reset the database, optionally clearing all migration history and regenerating from scratch.

---

## Usage

```
splent db:reset [--clear-migrations] [-y]
```

### Examples

Reset data only (keep migrations, re-apply them):

```
splent db:reset
```

Full reset — drop all tracking tables, wipe version files, regenerate:

```
splent db:reset --clear-migrations
```

Skip confirmation prompt:

```
splent db:reset -y
```

---

## Options

| Option | Description |
|--------|-------------|
| `--clear-migrations` | Drop `alembic_<feature>` tables, clear `versions/*.py`, wipe `splent_migrations`, and regenerate all migrations. |
| `-y`, `--yes` | Skip the confirmation prompt. |

---

## Description

### Without `--clear-migrations`

1. Deletes all row data from every table (except Alembic tracking tables).
2. Clears uploaded files.
3. Re-applies existing migrations per feature via `alembic upgrade head`.

### With `--clear-migrations`

1. Deletes all row data.
2. Clears uploaded files.
3. Drops all `alembic_<feature>` version tables.
4. Deletes all `*.py` files from each feature's `migrations/versions/`.
5. Clears the `splent_migrations` table.
6. Regenerates and applies fresh migrations for every feature.

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.
