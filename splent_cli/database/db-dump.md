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

Writes a SQL dump of the active product's MariaDB database, optionally compressed and with old dumps pruned. [`db:restore`](/cli/database/restore) loads it back.

---

## Example

```
splent db:dump
```

```
Database dump created successfully: dump_splentdb_20260930_120000.sql
```

Compressed, keeping the 7 most recent timestamped dumps.

```
splent db:dump --gzip --retention 7
```

## Options

| Option | Description |
|--------|-------------|
| `FILENAME` | Optional. The file to write. Without it the name is `dump_<database>_YYYYMMDD_HHMMSS.sql` in the current directory. A name without an extension gets `.sql`. An existing directory, or a name ending in `/`, gets the generated name inside it. |
| `--gzip` | Compress with gzip, as `.sql.gz`. A `FILENAME` ending in `.sql.gz` implies it. |
| `--retention N` | After the dump, keep only the `N` most recent timestamped dumps with the same prefix in the target directory. `0`, the default, keeps everything. |

---

## What it does

1. Runs `mariadb-dump --single-transaction --quick --default-character-set=utf8mb4` with the `MARIADB_*` credentials of the environment, or `mysqldump` when `mariadb-dump` is not on the `PATH`.
2. Writes to a temporary file and moves it into place only when it succeeds, so a failed dump never truncates an existing file. A result under 1024 bytes counts as truncated and is discarded.
3. With `--retention`, deletes the older dumps, each reported as `Pruned old dump <name>`.

`--retention` only ever deletes files named `<prefix>_YYYYMMDD_HHMMSS.sql[.gz]`, and the prefix includes the database name, so one product's retention never deletes another's dumps. Most recent means the timestamp in the name, not the file's modification time, and the dump just written is never deleted.

## Special cases

- **The target directory does not exist.** It stops with `Error: Directory '<dir>' does not exist. Create it first or choose another path.` and writes nothing. The same goes for a `FILENAME` whose parent directory does not exist.

## Requirements

- An active product. Without one it prints `No product selected. Run: splent product:select <name>` and exits 1.
- A reachable database.
- `mariadb-dump` or `mysqldump` where the command runs. The CLI image and the production image install `mariadb-client`, which provides it. Without either it stops with `Install the MariaDB client tools (the 'mariadb-client' package provides 'mariadb' and 'mariadb-dump'; a MySQL client's 'mysql' and 'mysqldump' also work).`
