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

Generate Alembic migration scripts for all features or a single one.

---

## Usage

```
splent db:migrate [FEATURE] [-m MESSAGE]
```

`FEATURE` can be given as `notes`, `splent_feature_notes`, `splent_feature_notes@v1.2.0` or `splent-io/splent_feature_notes@v1.2.0`. All of them name the package `splent_feature_notes`.

### Options

| Option | Description |
|--------|-------------|
| `-m` | Migration message (defaults to feature name). |
| `--empty` | Generate a **blank** migration (no autogenerate) and keep it for manual editing. Requires a `FEATURE` argument. Use it for refinement features that add columns to a base feature's table. Alembic cannot autodetect runtime-injected mixins, so the empty migration would otherwise be removed. |

### Examples

Migrate all features.

```
splent db:migrate
```

Migrate a single feature with a descriptive message.

```
splent db:migrate splent_feature_notes_tags -m "add tags column to notes"
```

Create a blank migration to edit by hand (refinement features).

```
splent db:migrate splent_feature_notes_tags --empty -m "add tags column to notes"
```

---

## Description

For each feature (or the specified one), this command does the following.

1. Generates new migration scripts by comparing the current models against the database schema (`alembic revision --autogenerate`).
2. **Detects empty migrations** (no schema changes) and removes them automatically, preventing accumulation of stub files with only `pass`.

Each feature uses an isolated Alembic version table named `alembic_<feature_name>`, so migrations never interfere with each other.

Pinned (versioned, read-only) features are skipped with a quiet, dimmed `skipping <feature> (pinned, ...)` line, not an error. Their migrations ship with the release, and only an editable feature can get new ones.

Each feature reports one line, `✔ <feature>: up to date`, `📝 <feature>: new migration generated`, or, with `--empty`, `📝 <feature>: blank migration generated — edit upgrade()/downgrade() and run 'splent db:upgrade'`, or `❌ <feature>: migration generation failed (<alembic error>)`. A failing feature does not stop the others. When any failed, the command ends with `Error: Migration generation failed for: <features>` and exits 1.

A product `pyproject.toml` that cannot be read (invalid TOML, a feature list that is not a list, one package declared with two versions) stops the command with `Error: Cannot read the features of <product>/pyproject.toml: <reason>`.

Migration directories are resolved via the product's `features/` symlinks first, falling back to `importlib` for pip-installed features.

{: .important }
> `db:migrate` only **generates** migration files. It does not apply them. Use `db:upgrade` to apply pending migrations after reviewing the generated files.

---

## Refinement features

Refinement features add columns to a base feature's table through a mixin that is injected **at runtime** (`refine_model`). At startup the mixin columns become part of the base model, so autogenerate does see them. The framework tags every injected column with the refiner that added it. The base feature's autogenerate leaves out those columns and their indexes, unique constraints and foreign keys, both when it alters an existing table and when it creates the table from scratch. Running `db:migrate` on the base therefore never adds a refiner column, and never drops one that is already in the database. Those columns belong to the refiner's own migrations.

For these features, generate a **blank** migration with `--empty` and write the `upgrade()`/`downgrade()` by hand.

```
splent db:migrate splent_feature_notes_tags --empty -m "add tags column to notes"
```

Then edit the generated file in `migrations/versions/`, targeting the **base feature's** table (e.g. `notes`, not `notes_tags`).

```python
def upgrade():
    op.add_column("notes", sa.Column("tags", sa.String(500), nullable=True))


def downgrade():
    op.drop_column("notes", "tags")
```

Apply it with `db:upgrade`. See [Tutorial 6 (Extend with refinement)](/tutorials/refinement) for the full walkthrough.

If the refiner lists the base table in `FEATURE_TABLES`, as `feature:refine` does, `db:migrate` on the refiner generates the `add_column` for its own columns. Review the file, because it also picks up any column of the base table that is not in the database yet.

---

## Migration order

`db:migrate` walks the features in the UVL dependency order, the order [`feature:order`](/cli/feature/order) shows, when it generates scripts. For example, if `profile => auth` is declared in the UVL file, `auth` is handled before `profile`. Applying the scripts is the job of [`db:upgrade`](/cli/database/upgrade), which uses the same order and retries a feature whose migration needs a table of a feature the UVL does not declare as its dependency.

---

## Migration system

SPLENT uses a per-feature migration layout.

```
src/splent_io/<feature>/
└── migrations/
    ├── alembic.ini
    ├── env.py
    ├── script.py.mako
    └── versions/
```

The central tracking table.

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

- [db:upgrade](/cli/database/upgrade). Apply pending migrations
- [db:status](/cli/database/status). Show current migration status
- [db:rollback](/cli/database/rollback). Roll back migrations
- [db:reset](/cli/database/reset). Drop all tables and re-apply migrations
