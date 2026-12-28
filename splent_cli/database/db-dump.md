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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`db:dump` writes a SQL dump of the selected product's MariaDB database. [`db:restore`](/cli/database/restore) loads it back.

```bash
splent db:dump
```

```
Database dump created successfully: dump_splentdb_20260930_120000.sql
```

| Argument or option | Description |
|--------------------|-------------|
| `FILENAME` | The file or directory to write to. By default, `dump_<database>_YYYYMMDD_HHMMSS.sql` in the current directory |
| `--gzip` | Compress with gzip, as `.sql.gz`. A name that ends in `.sql.gz` compresses too |
| `--retention N` | Keep only the `N` most recent timestamped dumps with the same prefix. `0`, the default, keeps everything |

---

## Choosing where it goes

```bash
splent db:dump backups/
splent db:dump backups/before-upgrade.sql
```

A directory, or a name ending in `/`, gets the generated name inside it. A name without an extension gets `.sql`. The directory must exist.

A failed dump never truncates an existing file.

---

## Pruning old dumps

```bash
splent db:dump backups/ --gzip --retention 7
```

This keeps the 7 most recent dumps in that directory that share the new dump's prefix, and deletes the rest. Each is reported as `Pruned old dump <name>`.

Only files named `<prefix>_YYYYMMDD_HHMMSS.sql[.gz]` are deleted. The generated prefix carries the database name, so one product never prunes another's dumps. Age comes from the timestamp in the name, and the new dump is always kept.

---

## Errors

| Message | What to do |
|---------|------------|
| `❌ Missing env vars: ...` | Run `splent product:env --merge --dev` to bring the `MARIADB_*` variables into `docker/.env` |
| `Error: Directory '<dir>' does not exist. Create it first or choose another path.` | Create the directory, or pick another |
| `Error: Dump is only N bytes (minimum 1024). ...` | The connection dropped mid-dump. Run it again |

It needs a selected product, a reachable database, and `mariadb-dump` or `mysqldump` where it runs. The CLI image and the production image have both.
