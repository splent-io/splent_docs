---
layout: default
title: Base classes
parent: SPLENT Framework
permalink: /framework/base-classes
nav_order: 5
---

# Base classes
{: .no_toc }

SPLENT provides four base classes that every feature uses: `BaseBlueprint` for routing, `BaseRepository` for data access, `BaseService` for business logic, and `BaseSeeder` for database seeding.
{: .fs-4 .fw-300 }

These classes encode the conventions shared across all features — use them instead of raw Flask/SQLAlchemy primitives so your feature fits naturally into the framework.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## BaseBlueprint

**File:** `splent_framework.blueprints.base_blueprint`

Extends Flask's `Blueprint` with automatic asset routing and feature-aware template resolution.

### Why not plain Blueprint?

Plain Flask Blueprints require you to manually configure static folders and build routes for JS/CSS assets. `BaseBlueprint` does this automatically — drop your assets in the right directory and they are served without any extra configuration.

### Usage

```python
from splent_framework.blueprints.base_blueprint import BaseBlueprint

splent_feature_notes_bp = BaseBlueprint(
    "splent_feature_notes",
    __name__,
    template_folder="templates",
)
```

### What it adds over Blueprint

#### Automatic template resolution

If `template_folder` is not specified, `BaseBlueprint` resolves it to `<package_dir>/templates` automatically.

#### Automatic asset routes

`add_asset_routes()` is called internally and registers three routes on the blueprint:

| Route | Serves |
|-------|--------|
| `/<feature_name>/assets/js/<filename>` | `<package>/assets/js/<filename>` |
| `/<feature_name>/assets/css/<filename>` | `<package>/assets/css/<filename>` |
| `/<feature_name>/assets/dist/<filename>` | `<package>/assets/dist/<filename>` |

Assets are served with path traversal protection — requests cannot escape the asset directory.

#### Package directory resolution

`BaseBlueprint` resolves the physical directory of the feature package via Python's module system (`importlib.resources`), so it works correctly whether the feature is installed as an editable clone or a versioned snapshot.

### MANIFEST.in

To include assets in the package distribution, your feature's `MANIFEST.in` must include:

```
recursive-include src/<org_safe>/<feature_name>/assets/dist *
```

---

## BaseRepository

**File:** `splent_framework.repositories.BaseRepository`

Generic repository that wraps a SQLAlchemy model and provides standard CRUD operations.

### The repository pattern

Instead of scattering `db.session.query(User)...` calls throughout routes and services, each model gets one repository. All database access for that model goes through it. This makes queries easy to find, test, and reuse.

### Usage

```python
from splent_framework.repositories.BaseRepository import BaseRepository
from splent_io.splent_feature_auth.models import User

class UserRepository(BaseRepository):
    def __init__(self):
        super().__init__(User)

    # Add custom queries here
    def get_by_email(self, email):
        return self.get_by_column("email", email)
```

### Method reference

| Method | Returns | Description |
|--------|---------|-------------|
| `create(commit=True, **kwargs)` | `T` | Create and persist a model instance |
| `get_by_id(id)` | `T \| None` | Retrieve by primary key |
| `get_by_column(column_name, value)` | `T \| None` | Query by arbitrary column |
| `get_or_404(id)` | `T` | Retrieve by PK or abort with HTTP 404 |
| `update(id, **kwargs)` | `T \| None` | Update fields by PK and commit |
| `delete(id)` | `bool` | Delete by PK |
| `delete_by_column(column_name, value)` | `bool` | Delete all matching instances |
| `count()` | `int` | Total row count for the model |

### `commit` parameter

`create()` accepts `commit=True` (default). Pass `commit=False` to flush without committing, useful when creating multiple related objects in a single transaction:

```python
user = user_repo.create(commit=False, email="a@b.com")
profile = profile_repo.create(commit=False, user_id=user.id)
db.session.commit()
```

### Type parameter

`BaseRepository` is generic: `BaseRepository[T]`. Type-annotate your subclass for IDE support:

```python
class UserRepository(BaseRepository[User]):
    ...
```

---

## BaseService

**File:** `splent_framework.services.BaseService`

Business logic layer that wraps a repository and provides a standard response-handling pattern.

### Usage

```python
from splent_framework.services.BaseService import BaseService
from splent_io.splent_feature_auth.repositories import UserRepository

class AuthService(BaseService):
    def __init__(self):
        super().__init__(UserRepository())

    def register(self, form):
        user = self.create(
            email=form.email.data,
            password=hash_password(form.password.data),
        )
        return user
```

### Delegating to the repository

`BaseService` exposes the repository's CRUD methods directly:

| Method | Delegates to |
|--------|-------------|
| `create(**kwargs)` | `repository.create(**kwargs)` |
| `get_by_id(id)` | `repository.get_by_id(id)` |
| `get_or_404(id)` | `repository.get_or_404(id)` |
| `update(id, **kwargs)` | `repository.update(id, **kwargs)` |
| `delete(id)` | `repository.delete(id)` |
| `count()` | `repository.count()` |

### `handle_service_response`

Centralizes the common redirect-on-success / re-render-on-error pattern used in form handlers:

```python
def handle_service_response(
    result,
    errors,
    success_url_redirect,
    success_msg,
    error_template,
    form,
)
```

| Parameter | Description |
|-----------|-------------|
| `result` | The operation result (truthy = success) |
| `errors` | List of error strings if operation failed |
| `success_url_redirect` | `url_for(...)` target on success |
| `success_msg` | Flash message on success |
| `error_template` | Template name to render on failure |
| `form` | Form instance passed back to the error template |

**On success:** flashes `success_msg` and returns `redirect(success_url_redirect)`.
**On failure:** flashes each error and returns `render_template(error_template, form=form)`.

### init_app

Services that need to initialize Flask extensions (e.g., Flask-Mail, Flask-Login) define `init_app(app)`:

```python
def init_app(self, app):
    app.config["MAIL_SERVER"] = os.getenv("MAIL_SERVER")
    self.mail = Mail(app)
```

`init_feature(app)` in `__init__.py` typically calls `service.init_app(app)`.

---

## BaseSeeder

**File:** `splent_framework.seeders.BaseSeeder`

Abstract base for database seed operations. Seeders populate the database with initial or test data.

### Usage

```python
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_io.splent_feature_auth.models import User

class AuthSeeder(BaseSeeder):

    def run(self):
        users = [
            User(email="admin@example.com", password=hash_password("secret")),
            User(email="user@example.com",  password=hash_password("pass")),
        ]
        self.seed(users)
```

### Interface

| Method | Description |
|--------|-------------|
| `run()` | Abstract. Implement with your seeding logic. |
| `seed(data)` | Insert a list of model instances and return them with IDs populated. |

### `seed(data)`

`seed()` performs a bulk insert:

1. Validates that all objects in `data` are the same model type.
2. Adds all objects to the current SQLAlchemy session.
3. Commits the session.
4. Returns the list with database-assigned IDs.

On `IntegrityError` (duplicate key, constraint violation), `seed()` rolls back the session and raises `SeederError`:

```python
from splent_framework.seeders.BaseSeeder import SeederError
```

### Execution order

Seeders are not called directly. The CLI's `db:seed` command discovers all `seeders.py` files, instantiates the seeder class in each, and calls `run()` in the **same topological order** as `feature:order`.

This means: if `splent_feature_profile` requires `splent_feature_auth`, the `AuthSeeder` always runs before `ProfileSeeder`. You do not need to specify any ordering — the UVL constraints handle it.

```
splent db:seed            # all seeders in topological order
splent db:seed splent_feature_auth  # only auth seeder
splent db:seed --reset -y           # wipe DB first, then seed all
```

{: .note }
There is no `priority` attribute on `BaseSeeder`. Execution order is determined exclusively by UVL dependency constraints, the same mechanism used at runtime. Setting priority manually is not supported.

### Required seeder class name convention

`db:seed` discovers the seeder class by finding the first class in `seeders.py` that extends `BaseSeeder`. Name it whatever you like — one seeder per feature.

---

## See also

- [Feature loading](/framework/feature-loading) — how `BaseBlueprint` instances get registered with Flask
- [Database](/framework/database) — the `db` instance used by `BaseRepository`
- [`db:seed`](/cli/database/seed) — runs seeders in topological order
