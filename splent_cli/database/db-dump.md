---
layout: default
title: db:dump
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/dump
nav_order: 7
---

# db:dump
{: .no_toc }

Create a SQL dump of the MariaDB database.

---

## Usage

```
splent db:dump [FILENAME] [--gzip] [--retention N]
```

### Examples

Dump to a timestamped file.

```
splent db:dump
```

Dump to a specific file.

```
splent db:dump backup_2026.sql
```

Compressed, keeping only the 7 most recent timestamped dumps.

```
splent db:dump --gzip --retention 7
```

---

## Options

| Option | Description |
|--------|-------------|
| `--gzip` | Compress the dump with gzip. The file gets a `.sql.gz` extension. A `FILENAME` ending in `.sql.gz` implies it. |
| `--retention N` | After the dump, keep only the `N` most recent timestamped dumps with the same prefix in the target directory and delete the rest. `0` (the default) keeps everything. |

---

## Description

Runs `mysqldump --single-transaction --quick --default-character-set=utf8mb4` using the `MARIADB_*` credentials from the environment and writes the output to a `.sql` (or `.sql.gz`) file. If no filename is provided, one is generated as `dump_<database>_YYYYMMDD_HHMMSS.sql` in the current directory. A filename without an extension gets `.sql` (or `.sql.gz` with `--gzip`).

The dump is written to a temporary file first and only moved into place when it succeeds, so an existing file with the same name is never truncated by a failed dump. A result smaller than 1024 bytes is treated as truncated and discarded.

```
Database dump created successfully: dump_splentdb_20260930_120000.sql
```

`--retention` only ever deletes files matching `<prefix>_YYYYMMDD_HHMMSS.sql[.gz]`, and the prefix includes the database name, so one product's retention never deletes another product's dumps.

---

## Requirements

- An active product (`SPLENT_APP`).
- The database must be reachable.
- `mysqldump` must be available in the container.
