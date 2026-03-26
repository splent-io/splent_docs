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
splent db:migrate [FEATURE]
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
2. **Detects empty migrations** (no schema changes) and removes them automatically — preventing accumulation of stub files with only `pass`.
3. Applies all pending migrations (`alembic upgrade head`).
4. Updates the `splent_migrations` table with the current revision.

Each feature uses an isolated Alembic version table named `alembic_<feature_name>`, so migrations never interfere with each other.

Migration directories are resolved via the product's `features/` symlinks first, falling back to `importlib` for pip-installed features.

{: .note }
> During product startup (`product:derive`), the entrypoint runs `db:upgrade` (not `db:migrate`) to apply existing migrations without generating new ones. Use `db:migrate` only during development when you have changed a model.

---

## Migration order

Migrations are applied in **dependency order** based on UVL constraints. For example, if `profile => auth` is declared in the UVL file, `auth` migrations run before `profile`.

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

## See also

- [db:upgrade](/cli/database/upgrade) — Apply pending migrations without generating new ones
- [db:status](/cli/database/status) — Show current migration status
- [db:reset](/cli/database/reset) — Drop all tables and re-apply migrations
