---
layout: default
title: db:seed
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/seed
nav_order: 8
---

# db:seed
{: .no_toc }

Populate the database using feature-level seeders.

---

## Usage

```
splent db:seed [MODULE] [--reset] [-y]
```

### Examples

Run all seeders:

```
splent db:seed
```

Seed only a specific feature:

```
splent db:seed splent_feature_auth
```

Reset before seeding:

```
splent db:seed --reset -y
```

---

## Options

| Option | Description |
|--------|-------------|
| `MODULE` | Optional. Seed only the specified feature module. |
| `--reset` | Run `db:reset` before seeding. |
| `-y`, `--yes` | Skip confirmation prompts. |

---

## Description

Discovers and runs `seeders.py` files from each installed feature. Each feature can define its own seed data. If `--reset` is passed, the database is wiped first.

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.
- Features must define a `seeders.py` with a `run()` function.
