---
layout: default
title: db:upgrade
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/upgrade
nav_order: 2
---

# db:upgrade
{: .no_toc }

Apply pending migrations for all features or a single one, without generating new scripts.

---

## Usage

```
splent db:upgrade [<feature_name>]
```

### Examples

Upgrade all features:

```
splent db:upgrade
```

Upgrade a single feature:

```
splent db:upgrade splent_feature_auth
```

---

## Description

Runs `alembic upgrade head` for each feature that has a `migrations/` directory and pending migrations. After applying, updates the `splent_migrations` tracking table.

Use `db:upgrade` when migration scripts already exist and you only need to apply them (e.g. after pulling new code). Use `db:migrate` when you also need to generate new scripts from model changes.

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.
- Migration scripts must already exist in `migrations/versions/`.
