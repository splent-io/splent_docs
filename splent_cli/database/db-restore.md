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

Restore a MariaDB database from a SQL dump file.

---

## Usage

```
splent db:restore FILENAME [--yes]
```

| Argument | Description |
|----------|-------------|
| `FILENAME` | Path to the `.sql` or `.sql.gz` dump file to restore. |

### Examples

Restore with confirmation prompt.

```
splent db:restore dump_splentdb_20250101_120000.sql
```

Restore without prompting (e.g. in CI).

```
splent db:restore dump_splentdb_20250101_120000.sql --yes
```

`db:dump` names its files `dump_<database>_YYYYMMDD_HHMMSS.sql`, with `.gz` appended when compressed. Any `.sql` or `.sql.gz` file works here, whatever its name.

---

## Options

| Option | Description |
|--------|-------------|
| `--yes` | Skip the confirmation prompt. |

---

## Description

Reads the connection credentials (`MARIADB_HOSTNAME`, `MARIADB_USER`, `MARIADB_PASSWORD`, `MARIADB_DATABASE`) from the environment and imports the given SQL file into the active database. A product must be selected (`splent product:select`). Without one the command prints `No product selected. Run: splent product:select <name>` and exits 1.

The CLI loads those variables from `<product>/docker/.env`, or from `<product>/deploy/.env` while production is deployed (`<product>/docker/.env.deploy` for a deployment made before the deploy bundle that has not been moved yet). The workspace `.env` only fills in what the product file does not set, and a variable exported in your shell wins over both files.

`WORKING_DIR`, `SPLENT_APP` and `SPLENT_HOST_PROJECT_DIR` are the exception. They keep the value they already have, from your shell or the workspace `.env`, because a product `.env` carries the container's paths. Inside the CLI container your shell exports the workspace `.env` when you enter it, so there its values count as shell values.

The backup is taken with `mariadb-dump` and the import runs through `mariadb`, falling back to `mysqldump` and `mysql` when the MariaDB names are not on the `PATH`, as in [`db:dump`](/cli/database/dump). The password reaches them in the `MYSQL_PWD` environment variable, never on the command line.

Unless `--yes` is passed, the command asks for confirmation before proceeding, since the operation overwrites all existing data.

A `.gz` dump is decompressed to a temporary file first. A truncated or corrupt archive aborts the command before anything touches the database.

Before importing, it takes an automatic **pre-restore backup** of the current database, `pre_restore_<database>_YYYYMMDD_HHMMSS.sql`, in the current directory (mode `0600`). If a file with that name already exists (for example, you restore a backup within the same second it was taken), the backup gets a `_1`, `_2`, ... suffix, as in `pre_restore_<database>_YYYYMMDD_HHMMSS_1.sql`. An existing file is never overwritten. If that backup cannot be taken (usually because the database is unreachable), the restore aborts without touching the live database.

```
🛟 Pre-restore backup saved to: pre_restore_splentdb_20260930_120000.sql
✅ Database restored from: dump_splentdb_20260101_120000.sql
```

If the import fails, it prints `❌ Error restoring database: ...`, warns that the database may be in an inconsistent state, prints the command to roll back to the backup and exits 1.

```
splent db:restore pre_restore_splentdb_20260930_120000.sql --yes
```

{: .warning }
This operation is destructive. All existing data in the target database will be replaced by the contents of the dump file. Consider running `db:dump` first to back up the current state.

Pairs with `db:dump`.

```
splent db:dump                                      # export
splent db:restore dump_splentdb_20250101_120000.sql # import
```
