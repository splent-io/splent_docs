---
layout: default
title: db:migrate
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/migrate
nav_order: 1
---

# db:migrate
{: .no_toc }

Generate and apply Alembic migrations for all features or a single one.

---

## Usage

```
splent db:migrate <feature_name>
```

### Examples

Migrate all features:

```
splent db:migrate
```

Migrate a single feature:

```
splent db:migrate splent_feature_auth
```

---

## Description

For each feature (or the specified one), this command:

1. Generates new migration scripts by comparing the current models against the database schema (`alembic revision --autogenerate`).
2. Applies all pending migrations (`alembic upgrade head`).
3. Updates the `splent_migrations` table with the current revision.

Each feature uses an isolated Alembic version table named `alembic_<feature_name>`, so migrations never interfere with each other.

---

## Migration system

SPLENT uses a per-feature migration layout:

```
src/splent_io/<feature>/
└── migrations/
    ├── alembic.ini
    ├── env.py
    ├── script.py.mako
    └── versions/
```

The central tracking table:

```sql
CREATE TABLE splent_migrations (
    feature        VARCHAR(255) NOT NULL,
    last_migration VARCHAR(255) DEFAULT NULL,
    PRIMARY KEY (feature)
);
```

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.
- The feature must have a `migrations/` directory.
