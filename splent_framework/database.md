---
layout: default
title: Database
parent: SPLENT Framework
permalink: /framework/database
nav_order: 6
---

# Database
{: .no_toc }

SPLENT uses SQLAlchemy 2.0 for the ORM and Alembic, through Flask-Migrate, for schema migrations. Every feature shares one `db`, owns its own migration history with its own version table, and the `splent_migrations` table records the last revision applied to each feature.
{: .fs-4 .fw-300 }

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
  <text x="36" y="57" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_auth</text>
  <text x="36" y="77" font-size="11" fill="var(--fg-muted)">migrations/versions/</text>
  <rect x="20" y="100" width="220" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="123" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_events</text>
  <text x="36" y="143" font-size="11" fill="var(--fg-muted)">migrations/versions/</text>
  <rect x="20" y="166" width="220" height="56" rx="8" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.45" stroke-dasharray="3 5"/>
  <text x="36" y="189" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">splent_feature_redis</text>
  <text x="36" y="209" font-size="11" fill="var(--fg-muted)">no migrations/, never tracked</text>

  <line x1="242" y1="62" x2="316" y2="76" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#db-arrow)"/>
  <line x1="242" y1="128" x2="316" y2="112" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#db-arrow)"/>
  <text x="246" y="100" font-size="10.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">db:upgrade</text>

  <rect x="320" y="34" width="236" height="188" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="336" y="58" font-size="13" font-weight="600" fill="var(--fg-strong)">One shared database</text>
  <text x="336" y="84" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">alembic_splent_feature_auth</text>
  <text x="336" y="102" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">alembic_splent_feature_events</text>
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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## The `db` singleton

```python
from splent_framework.db import db
```

`db` is the one `flask_sqlalchemy.SQLAlchemy` instance of the application, shared by every feature. `MigrationManager` initializes it once, in [step 7](/framework/application-initialization#7-database) of the factory.

```python
# src/splent_io/splent_feature_auth/models.py (excerpt)
from flask_login import UserMixin
from splent_framework.db import db


class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)

    email = db.Column(db.String(256), unique=True, nullable=True)
    password = db.Column(db.String(256), nullable=False)
```

The real model has more columns (`created_at`, `active`, `role`) and helper methods. It sets no `__tablename__`, so Flask-SQLAlchemy names the table after the class in snake case. `User` lives in the table `user`, and a foreign key to it is `"user.id"`.

With one shared `db`, relationships across features work as usual.

```python
# models.py of an illustrative profile feature (not shipped)
from splent_framework.db import db
from splent_io.splent_feature_auth.models import User

class UserProfile(db.Model):
    __tablename__ = "user_profiles"

    id      = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    user    = db.relationship(User, backref="profile")
```

{: .important }
A feature that references `User` needs auth's models imported first. The load order resolved from the UVL constraints guarantees it, and places every refiner after the feature it refines.

`db.session` is a scoped session that nothing commits for you. Flask-SQLAlchemy calls `session.remove()` when the application context ends, discarding whatever was not committed. Call `db.session.commit()` and `db.session.rollback()` explicitly, in service or repository code. `BaseRepository` already commits on `create`, `update` and `delete`.

### Rows that come with a row

A row that another one always brings along is made with it, never in the
middle of the flush that saves it. A listener of `after_insert` that adds an
object to the session, or sets a relationship, runs while the unit of work
is executing: SQLAlchemy warns (`Session.add() ... within the execution
stage of the flush`) and does not promise the object is saved. The `init`
event of the model runs when the object is constructed, before any flush,
and may fill in the constructor's keyword arguments, so the cascade of the
relationship saves both in the same flush.

```python
# splent_feature_dataset/models.py
@event.listens_for(DSMetaData, "init")
def _metrics_of_new_metadata(target, args, kwargs):
    if "ds_metrics" not in kwargs and "ds_metrics_id" not in kwargs:
        kwargs["ds_metrics"] = DSMetrics(number_of_features=0, number_of_models=0)
```

`init` fires for objects built in Python only, not for rows loaded from the
database or inserted with Core (a migration, a data loader), which is what
such a default wants.

### A model of a feature the app does not load
{: #a-model-of-a-feature-the-app-does-not-load }

A model is mapped as soon as its module is imported, whether or not the app loads its feature, and SQLAlchemy configures every mapped class of the process at once, the first time any of them is queried. A class that cannot be configured fails that step for all of them, for good, so every later query of the process raises `One or more mappers failed to initialize`. A test that imported a feature the app does not load did that: uvl's `FeatureModel` has a relationship to hubfile's `Hubfile` that needs the column uvl's refinement adds, and without uvl the join cannot be found.

Since splent_framework 1.27 such a class goes. When a class whose module belongs to a feature package (`<org>.splent_feature_<name>`) the app does not load has failed to configure, it is taken out of the mappers before the next configuration, with its table, and a warning names the feature and how to load it. The query that met the failure still raises SQLAlchemy's error, which names the class. Every later query works, and querying that class fails on its own, as unmapped.

```
WARNING  FeatureModel of splent_io.splent_feature_uvl cannot be mapped in this app, which does not load uvl (...), so it is left out of the mappers: querying it fails, every other model keeps working. Load uvl in the app (feature:test --with uvl, or [tool.splent.test] features in the feature's pyproject.toml), or do not import its models.
```

A model of a feature the app does not load that configures fine stays mapped, as before. The features of the app are the ones it loaded, those of the last app the process built, as for the other registries.

---

## MigrationManager

**File**. `managers/migration_manager.py`

`MigrationManager(app)` initializes `db` with the app (`db.init_app(app)`), wires Flask-Migrate to it so Alembic works inside the Flask context, and creates the `splent_migrations` table when it is missing. Most work goes through the CLI (`db:migrate`, `db:upgrade`, `db:rollback`). Its static methods are these.

| Method | Description |
|--------|-------------|
| `get_feature_migration_dir(feature_name)` | The path to a feature's `migrations/` directory |
| `get_all_feature_migration_dirs()` | The paths of every feature that has a `migrations/` directory |
| `get_current_feature_revision(feature_name, engine)` | The feature's current revision, from its version table |
| `update_feature_status(app, feature_name, revision)` | Upsert the feature's row in `splent_migrations` |
| `get_all_status(app)` | Every row of `splent_migrations` as `(feature, last_migration)`, ordered by feature |
| `delete_feature_status(app, feature_name)` | Remove the feature's row from `splent_migrations` |

---

## Per-feature migration system

Every feature ships its own migrations, generated by `splent db:migrate` and committed to the feature's repository.

```
src/<org>/<feature_name>/
└── migrations/
    ├── alembic.ini
    ├── env.py
    ├── script.py.mako
    └── versions/
        ├── 001_initial.py
        └── 002_add_column.py
```

Each feature tracks its revision in its own version table, `alembic_<feature_name>` (`alembic_splent_feature_auth` for auth), so two features never interfere, even when migrated at the same time.

The central table holds the last applied revision per feature.

```sql
CREATE TABLE splent_migrations (
    feature        VARCHAR(255) NOT NULL,
    last_migration VARCHAR(255) DEFAULT NULL,
    PRIMARY KEY (feature)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

| feature | last_migration |
|---------|---------------|
| splent_feature_auth | abc123def456 |
| splent_feature_events | 789xyz123abc |

It backs `db:status` and the other `db:*` commands. It is not the lifecycle state. `feature:status` and the migration guard of `feature:remove` and `feature:detach` read the state from `splent.manifest.json`, which `db:upgrade` and `db:rollback` keep in step with this table. A feature without a `migrations/` directory, such as `splent_feature_redis`, never appears here.

### Changing a constraint an earlier revision left unnamed

A first revision often lets the database name its foreign keys
(`author_ibfk_1` in MariaDB), and a later one that makes the column
`NOT NULL` or adds `ON DELETE CASCADE` has to drop that key first, by a name
it did not choose. It reads the name from the database, and gives the new
key one of its own, which the model declares too, so a database created from
the models and one migrated to them end with the same names:

```python
def _foreign_key(table, column):
    for key in sa.inspect(op.get_bind()).get_foreign_keys(table):
        if key["constrained_columns"] == [column]:
            return key["name"]


def upgrade():
    op.drop_constraint(_foreign_key("author", "ds_meta_data_id"), "author", type_="foreignkey")
    op.alter_column("author", "ds_meta_data_id", existing_type=sa.Integer(), nullable=False)
    op.create_foreign_key(
        "fk_author_ds_meta_data_id_ds_meta_data", "author", "ds_meta_data",
        ["ds_meta_data_id"], ["id"], ondelete="CASCADE",
    )
```

MariaDB refuses to drop an index a foreign key stands on, so a downgrade
drops the key before the index, and recreates the old key last.
dataset's `dataset0007_authors` does it, and its test runs the upgrade and
the downgrade on the tables as the revisions before it left them.

### Taking over another feature's tables

When one feature takes another's place, two merged into one or a product's
feature brought into the catalog, the new one keeps the old one's tables as
they are, with no data migration, and a database the old feature migrated
stays at head. Each feature has its own version table, so the new one starts
from an empty `alembic_<new feature>`: what keeps its first `db:upgrade` from
creating the tables a second time is its first revision.

- **Keep the revision id** of the old feature's revision that created them,
  and its `down_revision` (`None` for a first revision). The new feature's
  history then reads the same as the old one's.
- **Make the script find what is there.** It creates a table, a column, an
  index or a constraint only when the database lacks it (`sa.inspect(bind)`),
  and records the revision either way. A database the old feature migrated
  goes through it with no DDL; a new database gets the schema from it.
- **Let the downgrade drop only what holds nothing.** When the upgrade
  found the tables it recorded nothing, so the downgrade cannot tell a table
  it created from one the old feature created and filled. It drops them when
  they are empty and otherwise keeps them, with a warning.
- **Declare the columns it adds to a third feature's table** as a model
  extension (`[tool.splent.refinement.extends]`), as the old feature should
  have, so the framework tags them and only the new feature's migrations
  touch them.

academic_profile kept `pu0001`, profile_uvlhub's revision of
`user_profile.affiliation`, and uvl keeps `846acdf9eed2`, featuremodel's of
`feature_model` and `hubfiles.feature_model_id`: both scripts check the
schema first, and their tests run the upgrade on a database that has it and
on one that does not.

A product moves over in one change: it removes the old feature (its
migrations are applied, so `feature:remove` asks for `--force`; **never**
`db:rollback` the old feature while it is declared, since its downgrade drops
the tables and their rows), declares the new one and runs `db:upgrade`. The
old feature's row in `splent_migrations` is then an orphan, which
`db:status` shows and `db:status --check` does not count; `db:rollback` of
the undeclared feature removes that row and runs no downgrade. Its version
table stays behind, harmless.

---

## Migration commands

| CLI command | What it runs | State transition |
|-------------|-------------|-----------------|
| `splent db:migrate` | `alembic revision --autogenerate` only. An empty script is discarded, and `--empty` keeps a blank one for data migrations or changes autogenerate cannot see. Nothing is applied | (none) |
| `splent db:upgrade` | `alembic upgrade head`, no script generation | `installed` → `migrated` |
| `splent db:rollback <feature_name>` | `alembic downgrade -N` | `migrated` → `installed` when the feature reaches base. A partial rollback stays `migrated` |
| `splent db:status` | Reads `splent_migrations` | (none) |

See [db:migrate](/cli/database/migrate), [db:upgrade](/cli/database/upgrade) and [db:rollback](/cli/database/rollback).

---

## Startup script integration

Three scripts of the product's Docker startup handle migrations, in order.

| Script | What it does |
|--------|--------------|
| `02_2_db_create_splent_migrations.sh` | Creates `splent_migrations` with `CREATE TABLE IF NOT EXISTS`, safe on every start |
| `03_initialize_migrations.sh` | Runs `splent db:upgrade --fresh-marker "$FRESH_DB_MARKER"`, the one migration of the start. It holds a lock of the database server (`GET_LOCK`), so a second replica starting at the same time waits and then finds nothing to apply, and it records under that lock whether the database had no table but `splent_migrations` |
| `04_handle_migrations.sh` | Migrates nothing. On a database 03 found fresh, with `RUN_DB_SEED=true` (the dev default), it runs `splent db:seed -y`, outside production only. An existing database is never seeded again |

Afterwards every feature with a `migrations/` directory is `migrated` in `splent.manifest.json`.

`SPLENT_MIGRATE_ON_START`, read from the container's environment, says whether the start migrates at all:

| Value | The start |
|-------|-----------|
| `upgrade` (the default, also when unset) | Applies what is pending, as above |
| `check` | Migrates nothing, and refuses to start unless every feature's schema is at the head of its migrations ([`db:status --check`](/cli/database/status)). For a deploy agent that migrates in a step of its own before it starts the container, as [autodeploy](/foundations/continuous-delivery#automatic-deployment) does in a one-off container: the web container then never migrates, and never serves on a schema its code is ahead of. A CLI older than `db:status --check` cannot tell, and the start is refused |
| `off` | Migrates nothing and checks nothing |

Neither `check` nor `off` seeds. Any other value stops the start, naming the three.

---

## Configuration

The framework's config classes build `SQLALCHEMY_DATABASE_URI` from these variables, so a product inherits it. To use another URI, override it in the product's `config.py` after `super().__init__()`, quoting the user and password as [Configuration](/framework/configuration#product-configuration) shows.

| Variable | Description |
|----------|-------------|
| `MARIADB_USER` | Database username |
| `MARIADB_PASSWORD` | Database password |
| `MARIADB_HOSTNAME` | Database host (`db` inside Docker) |
| `MARIADB_PORT` | Database port, `3306` when unset or blank. Anything but a port number stops the app with a `ValueError` |
| `MARIADB_DATABASE` | Main database name |
| `MARIADB_TEST_DATABASE` | Test database name, used by `TestingConfig` |

---

## See also

- [`db:migrate`](/cli/database/migrate). Generate migration scripts (nothing is applied)
- [`db:upgrade`](/cli/database/upgrade). Apply existing migrations
- [`db:rollback`](/cli/database/rollback). Roll back migrations before removing a feature
- [Architecture layers](/framework/architecture-layers). `BaseRepository` uses `db.session`
- [Feature lifecycle](/foundations/feature-lifecycle). How the `migrated` state is tracked
