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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`db:restore` replaces the selected product's database with a `.sql` or `.sql.gz` dump, such as one [`db:dump`](/cli/database/dump) wrote. It backs up the current database first.

```bash
splent db:restore dump_splentdb_20260101_120000.sql
```

```
⚠️  This will overwrite the database 'splentdb' with the contents of 'dump_splentdb_20260101_120000.sql'.
Continue? [y/N]: y
🛟 Pre-restore backup saved to: pre_restore_splentdb_20260930_120000.sql
✅ Database restored from: dump_splentdb_20260101_120000.sql
```

---

## Going back after a bad restore

The backup is `pre_restore_<database>_YYYYMMDD_HHMMSS.sql` in the current directory, readable only by you. If the import fails, the database may be inconsistent. The command warns you and prints the line that brings the backup back.

```bash
splent db:restore pre_restore_splentdb_20260930_120000.sql --yes
```

If the backup itself fails, nothing is restored.

---

## Reference

It needs a reachable database and a selected product. Without one it prints `No product selected. Run: splent product:select <name>` and exits 1. Credentials come from the `MARIADB_*` variables the CLI loads ([Precedence in the CLI](/foundations/sources-of-truth/env-files#precedence-in-the-cli)).

| Option | Description |
|--------|-------------|
| `FILENAME` | The `.sql` or `.sql.gz` file to load |
| `--yes` | Do not ask for confirmation, for scripts and CI |

| Message | What to do |
|---------|------------|
| `❌ Missing env vars: ...` | Run `splent product:env --merge --dev` to bring the `MARIADB_*` variables into `docker/.env` |
| `❌ Could not decompress '<file>' (...)` | The archive is truncated or corrupt. Nothing was written |
| `❌ Could not create a pre-restore backup of '<database>' ...` | Check that the database is reachable and the credentials are right |
| `❌ Error restoring database: ...` | Restore the backup with the command it prints |
