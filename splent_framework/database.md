---
layout: default
title: Database
parent: SPLENT Framework
permalink: /framework/database
nav_order: 6
---

# Database
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

Every feature defines its models on `db`, the one Flask-SQLAlchemy instance the whole app shares. Each feature also ships its own Alembic migrations, so it creates and changes only its own tables, at its own pace.

```python
from splent_framework.db import db


class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
```

```bash
splent db:migrate notes
splent db:upgrade
```

`db:migrate` writes the migration script into the feature, and `db:upgrade` applies it.

---

## Defining a model

```python
from splent_framework.db import db


class OrderLine(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    item_id = db.Column(db.Integer, db.ForeignKey("item.id"), nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=1)
```

Without a `__tablename__`, the table takes the class name in snake case. `OrderLine` lives in `order_line`, and a foreign key to it is `"order_line.id"`.

## Relating models across features

```python
from splent_framework.db import db
from splent_io.splent_feature_notes.models import Notes


class ReportEntry(db.Model):
    __tablename__ = "report_entries"

    id = db.Column(db.Integer, primary_key=True)
    note_id = db.Column(db.Integer, db.ForeignKey("notes.id"), nullable=False)
    note = db.relationship(Notes, backref="report_entries")
```

All features share one `db`, so a relationship to another feature's model works as usual. The features load in the order the UVL model gives, so the feature you depend on has its models ready first.

## Saving your changes

```python
db.session.add(note)
db.session.commit()
```

Nothing commits for you. When the request ends, whatever you did not commit is thrown away. Call `commit()` and `rollback()` yourself, in a service or a repository. `BaseRepository` already commits in `create`, `update` and `delete`.

## Creating a row together with another

```python
from sqlalchemy import event


@event.listens_for(Order, "init")
def _totals_of_new_order(target, args, kwargs):
    if "totals" not in kwargs and "totals_id" not in kwargs:
        kwargs["totals"] = OrderTotals(items=0, amount=0)
```

When one row always comes with another, build both when the object is built. The `init` event runs before any flush, so the relationship saves both in the same flush. Adding objects from an `after_insert` listener runs inside the flush, and SQLAlchemy does not promise to save them.

`init` fires only for objects built in Python. Rows loaded from the database, or inserted by a migration, never get the default.

---

## How migrations are tracked
{: #per-feature-migration-system }

<figure class="splent-figure">
<svg viewBox="0 0 760 240" role="img" aria-labelledby="db-fig-title">
  <title id="db-fig-title">Each feature migrates its own tables in one shared database</title>
  <defs>
    <marker id="db-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">FEATURES</text>
  <rect x="20" y="34" width="220" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="57" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_notes</text>
  <text x="36" y="77" font-size="11" fill="var(--fg-muted)">migrations/versions/</text>
  <rect x="20" y="100" width="220" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="123" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_shop</text>
  <text x="36" y="143" font-size="11" fill="var(--fg-muted)">migrations/versions/</text>
  <rect x="20" y="166" width="220" height="56" rx="8" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.45" stroke-dasharray="3 5"/>
  <text x="36" y="189" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">splent_feature_cache</text>
  <text x="36" y="209" font-size="11" fill="var(--fg-muted)">no migrations/, never tracked</text>

  <line x1="242" y1="62" x2="316" y2="76" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#db-arrow)"/>
  <line x1="242" y1="128" x2="316" y2="112" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#db-arrow)"/>
  <text x="246" y="100" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">db:upgrade</text>

  <rect x="320" y="34" width="236" height="188" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="336" y="58" font-size="13" font-weight="600" fill="var(--fg-strong)">One shared database</text>
  <text x="336" y="84" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">alembic_splent_feature_notes</text>
  <text x="336" y="102" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">alembic_splent_feature_shop</text>
  <text x="336" y="120" font-size="11" fill="var(--fg-muted)">one version table per feature</text>
  <text x="336" y="152" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_migrations</text>
  <text x="336" y="170" font-size="11" fill="var(--fg-muted)">last revision, one row per feature</text>
  <text x="336" y="202" font-size="11" fill="var(--fg)">and every feature's own tables</text>

  <line x1="558" y1="148" x2="586" y2="148" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#db-arrow)"/>

  <rect x="590" y="100" width="150" height="96" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="602" y="124" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent.manifest.json</text>
  <text x="602" y="142" font-size="11" fill="var(--fg-muted)">state migrated,</text>
  <text x="602" y="160" font-size="11" fill="var(--fg-muted)">kept in step by</text>
  <text x="602" y="178" font-size="11" fill="var(--fg-muted)">upgrade and rollback</text>
</svg>
<figcaption>A feature's migrations only touch its own version table, so features migrate independently. The central table backs the <code>db:*</code> commands, and the manifest holds the lifecycle state.</figcaption>
</figure>

A feature keeps its migrations in its own `migrations/` folder, committed to its repository.

```
src/<org>/<feature_name>/migrations/
├── alembic.ini
├── env.py
├── script.py.mako
└── versions/
```

Each feature records its revision in its own version table, `alembic_<feature_name>`, so two features never get in each other's way. The `splent_migrations` table keeps one row per feature with its last revision, and the `db:*` commands read it. A feature without `migrations/` never appears there.

The lifecycle state lives in `splent.manifest.json`, and `db:upgrade` and `db:rollback` keep it in step. `feature:status`, `feature:remove` and `feature:detach` read it from there.

## Running migrations

| Command | What it does | State |
|---------|--------------|-------|
| [`splent db:migrate`](/cli/database/migrate) | Writes a script from your model changes and applies nothing. An empty script is dropped. `--empty` keeps a blank one for a data migration | Unchanged |
| [`splent db:upgrade`](/cli/database/upgrade) | Applies every pending migration | `installed` to `migrated` |
| [`splent db:rollback <feature>`](/cli/database/rollback) | Rolls back the last migrations of a feature, one by default | `migrated` to `installed` at base. A partial rollback stays `migrated` |
| [`splent db:status`](/cli/database/status) | Shows each feature's revision against its latest script | Unchanged |

## Migrating when the product starts
{: #startup-script-integration }

The product's container migrates on its own when it starts. Three scripts do it, in order.

| Script | What it does |
|--------|--------------|
| `02_2_db_create_splent_migrations.sh` | Creates `splent_migrations` if it is missing |
| `03_initialize_migrations.sh` | Runs `splent db:upgrade` once, under a lock of the database server, so a second replica waits and then finds nothing left to apply. It also notes whether the database was empty |
| `04_handle_migrations.sh` | Seeds an empty database with `splent db:seed -y` when `RUN_DB_SEED=true`, never in production. Then it runs `splent storage:migrate` |

A database that had tables is never seeded again. `RUN_DB_SEED` is `true` in the development `.env` and `false` in production.

### Migrating in a separate step

```bash
SPLENT_MIGRATE_ON_START=check
```

Set it in the container's environment when a deploy agent migrates on its own before it starts the app. The container then migrates nothing and refuses to start unless every feature's schema is at head ([`db:status --check`](/cli/database/status)), so it never serves on a schema older than its code. See [automatic deployment](/foundations/continuous-delivery#automatic-deployment).

| Value | The start |
|-------|-----------|
| `upgrade` (default, also when unset) | Applies what is pending |
| `check` | Applies nothing and stops unless the schema is at head |
| `off` | Applies nothing and checks nothing |

Neither `check` nor `off` seeds. Any other value stops the start.

## Pointing at the database

The framework builds `SQLALCHEMY_DATABASE_URI` from the `MARIADB_*` variables, so your product inherits it.

| Variable | Description |
|----------|-------------|
| `MARIADB_USER`, `MARIADB_PASSWORD` | The credentials |
| `MARIADB_HOSTNAME` | The host, `db` inside Docker |
| `MARIADB_PORT` | `3306` when unset or blank. Anything but a port number stops the app |
| `MARIADB_DATABASE` | The main database |
| `MARIADB_TEST_DATABASE` | The database `TestingConfig` uses |

To use another URI, set it in your product's `config.py`, as [Configuration](/framework/configuration#product-configuration) shows.

---

## Advanced

### Changing a constraint the database named

```python
def _foreign_key(table, column):
    for key in sa.inspect(op.get_bind()).get_foreign_keys(table):
        if key["constrained_columns"] == [column]:
            return key["name"]


def upgrade():
    op.drop_constraint(_foreign_key("invoice_line", "invoice_id"), "invoice_line", type_="foreignkey")
    op.alter_column("invoice_line", "invoice_id", existing_type=sa.Integer(), nullable=False)
    op.create_foreign_key(
        "fk_invoice_line_invoice_id_invoice", "invoice_line", "invoice",
        ["invoice_id"], ["id"], ondelete="CASCADE",
    )
```

A first revision often lets MariaDB name a foreign key, such as `invoice_line_ibfk_1`. To change that key, read its name from the database, drop it, and create the new one with a name of your own that the model declares too.

{: .note }
> MariaDB refuses to drop an index a foreign key stands on. In the downgrade, drop the key before the index and create the old key last. Test both directions on the tables the earlier revisions left.

### Taking over another feature's tables
{: #taking-over-another-features-tables }

When a new feature replaces an old one, it can keep the old tables and their rows as they are. Its version table starts empty, so its first revision must not create the tables again.

- **Keep the revision id** of the old revision that created the tables, and its `down_revision`.
- **Create only what is missing.** Check with `sa.inspect(bind)` before each table, column, index or constraint. An old database then passes with no DDL, and a new one gets the schema.
- **Drop only empty tables in the downgrade.** It cannot tell its own tables from the old feature's, so it keeps a table with rows and warns.
- **Declare the columns it adds to a third feature's table** under `[tool.splent.refinement.extends]`, so only its migrations touch them.

Your product moves in one change. Remove the old feature (`feature:remove` asks for `--force`, since its migrations are applied), declare the new one and run `db:upgrade`.

{: .warning }
> Never `db:rollback` the old feature while it is declared. Its downgrade drops the tables and their rows.

The old row in `splent_migrations` stays as an orphan. `db:status` shows it and `db:status --check` ignores it. `db:rollback` on the undeclared feature offers to remove the row and runs no downgrade.

### A model of a feature the app does not load
{: #a-model-of-a-feature-the-app-does-not-load }

A model is mapped as soon as its module is imported, even when the app does not load its feature. A test can do that by accident. If such a model cannot be configured, for example because a relationship needs a column that another unloaded feature adds, the framework takes it out of the mappers and warns.

```
WARNING  Collection of splent_io.splent_feature_collections cannot be mapped in this app, which does not load collections (...), so it is left out of the mappers: querying it fails, every other model keeps working. Load collections in the app (feature:test --with collections, or [tool.splent.test] features in the feature's pyproject.toml), or do not import its models.
```

The query that met the failure still raises, and querying that class keeps failing. Every other model works. A model of an unloaded feature that configures fine stays mapped.

---

## Reference

### `MigrationManager`

`MigrationManager(app)` binds `db` to the app and wires Flask-Migrate. It runs during [startup](/framework/application-initialization#the-startup-steps) and does not connect to the database, so the app builds while the database is down. The CLI uses its static methods.

| Method | Returns or does |
|--------|-----------------|
| `get_feature_migration_dir(feature_name)` | The feature's `migrations/` path, or `None` |
| `get_all_feature_migration_dirs()` | `{feature: path}` for every declared feature with `migrations/`, in UVL order |
| `get_current_feature_revision(feature_name, engine)` | The revision in the feature's version table |
| `update_feature_status(app, feature_name, revision)` | Writes the feature's row in `splent_migrations` |
| `get_all_status(app)` | Every row as `(feature, last_migration)`, by feature |
| `delete_feature_status(app, feature_name)` | Removes the feature's row |

The three methods that read or write `splent_migrations` create it first when it is missing. Code of your own that writes to it calls `ensure_tracking_table(conn)` from the same module inside its transaction.

### The `splent_migrations` table

```sql
CREATE TABLE splent_migrations (
    feature        VARCHAR(255) NOT NULL,
    last_migration VARCHAR(255) DEFAULT NULL,
    PRIMARY KEY (feature)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

---

## See also

- [`db:migrate`](/cli/database/migrate), [`db:upgrade`](/cli/database/upgrade) and [`db:rollback`](/cli/database/rollback)
- [Architecture layers](/framework/architecture-layers), where `BaseRepository` uses `db.session`
- [Feature lifecycle](/foundations/feature-lifecycle), how the `migrated` state is tracked
