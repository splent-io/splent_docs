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

Runs `mariadb-dump --single-transaction --quick --default-character-set=utf8mb4` using the `MARIADB_*` credentials from the environment and writes the output to a `.sql` (or `.sql.gz`) file. If no filename is provided, one is generated as `dump_<database>_YYYYMMDD_HHMMSS.sql` in the current directory. A filename without an extension gets `.sql` (or `.sql.gz` with `--gzip`).

The database is MariaDB, whose tools are `mariadb-dump` and `mariadb`. The command uses `mariadb-dump` when it is on the `PATH` and falls back to `mysqldump`, the older name that Debian still ships as a compatibility link and that a MySQL client on a developer machine answers to. [`db:restore`](/cli/database/restore) and [`db:console`](/cli/database/console) pick their tools the same way.

If `FILENAME` is an existing directory, or ends in `/`, the generated `dump_<database>_YYYYMMDD_HHMMSS.sql[.gz]` name is used inside it, and `--retention` applies in that directory. If the directory does not exist, db:dump stops with `Error: Directory '<dir>' does not exist. Create it first or choose another path.` and writes nothing. The same error stops a `FILENAME` whose parent directory does not exist.

The dump is written to a temporary file first and only moved into place when it succeeds, so an existing file with the same name is never truncated by a failed dump. A result smaller than 1024 bytes is treated as truncated and discarded.

```
Database dump created successfully: dump_splentdb_20260930_120000.sql
```

`--retention` only ever deletes files matching `<prefix>_YYYYMMDD_HHMMSS.sql[.gz]`, and the prefix includes the database name, so one product's retention never deletes another product's dumps. Most recent means the timestamp in the file name, not the file's modification time, and the dump just written is never deleted. Each deleted file is reported as `Pruned old dump <name>`.

---

## Requirements

- An active product (`SPLENT_APP`). Without one the command prints `No product selected. Run: splent product:select <name>` and exits 1.
- The database must be reachable.
- `mariadb-dump` (or `mysqldump`) must be available where the command runs. The CLI image and the production image both install `mariadb-client`, which provides it. Without either, the command stops with `Install the MariaDB client tools (the 'mariadb-client' package provides 'mariadb' and 'mariadb-dump'; a MySQL client's 'mysql' and 'mysqldump' also work).`
