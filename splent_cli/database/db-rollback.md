---
layout: default
title: db:rollback
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/rollback
nav_order: 3
---

# db:rollback
{: .no_toc }

Roll back one or more migrations for a specific feature.

---

## Usage

```
splent db:rollback <feature_name> [--steps N]
```

### Examples

Roll back the last migration:

```
splent db:rollback splent_feature_auth
```

Roll back the last 3 migrations:

```
splent db:rollback splent_feature_auth --steps 3
```

---

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `--steps N` | `1` | Number of migrations to roll back. |

---

## Description

Runs `alembic downgrade -N` for the specified feature, where `N` is the number of steps. After the rollback, updates the `splent_migrations` tracking table with the new revision.

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.
- The feature must have at least one applied migration to roll back.
