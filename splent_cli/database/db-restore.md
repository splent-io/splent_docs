---
layout: default
title: db:restore
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/restore
nav_order: 9
---

# db:restore
{: .no_toc }

Replaces the active product's database with the contents of a `.sql` or `.sql.gz` dump, such as one [`db:dump`](/cli/database/dump) wrote. It backs up the current database first.

---

## Example

```
splent db:restore dump_splentdb_20260101_120000.sql
```

```
🛟 Pre-restore backup saved to: pre_restore_splentdb_20260930_120000.sql
✅ Database restored from: dump_splentdb_20260101_120000.sql
```

## Options

| Option | Description |
|--------|-------------|
| `FILENAME` | The `.sql` or `.sql.gz` file to load, whatever its name. |
| `--yes` | Do not ask for confirmation, as in CI. |

---

## What it does

1. Asks for confirmation, unless `--yes`, since every existing row is replaced.
2. Decompresses a `.gz` dump to a temporary file. A truncated or corrupt archive stops the command before it touches the database.
3. Backs up the current database to `pre_restore_<database>_YYYYMMDD_HHMMSS.sql` in the current directory, mode `0600`, with a `_1`, `_2`, ... suffix when that name exists. If the backup fails, usually because the database is unreachable, the restore stops.
4. Imports the file with `mariadb`, using the `MARIADB_*` credentials the CLI loads ([Precedence in the CLI](/foundations/sources-of-truth/env-files#precedence-in-the-cli)). The backup uses `mariadb-dump`. Both fall back to `mysqldump` and `mysql`, and the password travels in `MYSQL_PWD`, never on the command line.

## Special cases

- **The import fails.** It prints `❌ Error restoring database: ...`, warns that the database may be inconsistent, prints the command that rolls back to the backup and exits 1.
  ```
  splent db:restore pre_restore_splentdb_20260930_120000.sql --yes
  ```

## Requirements

- An active product. Without one it prints `No product selected. Run: splent product:select <name>` and exits 1.
- A reachable database.
