---
layout: default
title: Application initialization
parent: SPLENT Framework
permalink: /framework/application-initialization
nav_order: 1
---

# Application initialization
{: .no_toc }

Every SPLENT product boots through a single function: `create_app()`. It creates the Flask app, wires every manager in a fixed order, and returns a fully configured application — no global state, no side effects outside the factory.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## The factory function

`create_app()` lives in `<product>/src/<product>/__init__.py` and is generated automatically by `product:create`. All products share the same structure:

```python
import os
from flask import Flask
from splent_framework.managers.namespace_manager import NamespaceManager
from splent_framework.managers.config_manager import ConfigManager
from splent_framework.managers.migration_manager import MigrationManager
from splent_framework.managers.session_manager import SessionManager
from splent_framework.managers.jinja_manager import JinjaManager
from splent_framework.managers.error_handler_manager import ErrorHandlerManager
from splent_framework.managers.feature_manager import FeatureManager


def create_app(config_name="development"):
    app = Flask(__name__)

    _init_namespaces(app)
    _load_config(app, config_name)
    _init_db(app)
    _init_sessions(app)
    _init_logging(app)
    _init_error_handlers(app)
    _init_jinja_context(app)
    _init_features(app)

    return app
```

Each `_init_*` function is a thin wrapper that instantiates one manager. The order is intentional and must not be changed — each step depends on the previous ones.

---

## Initialization steps

### 1. Namespace initialization

```python
def _init_namespaces(app):
    NamespaceManager.init_app(app)
```

Sets up Python namespace packages for every organisation directory found in `.splent_cache/features/`. This makes features importable under paths like `splent_io.splent_feature_auth` before any feature is loaded.

**Must run first** — nothing can import features until this completes.

---

### 2. Configuration loading

```python
def _load_config(app, config_name):
    ConfigManager.init_app(app, config_name)
```

`ConfigManager` locates the active product via `SPLENT_APP`, imports `<product>.config`, selects the correct class (`DevelopmentConfig`, `ProductionConfig`, or `TestingConfig`), and copies all uppercase attributes into `app.config`.

If the product does not have a `config.py`, the framework falls back to its own `default_config.py`.

**Must run before any manager** that reads `app.config`.

---

### 3. Database initialization

```python
def _init_db(app):
    MigrationManager(app)
```

`MigrationManager`:
1. Initializes the `db` SQLAlchemy singleton with the Flask app.
2. Initializes Flask-Migrate (Alembic).
3. Creates the `splent_migrations` tracking table if it does not exist.

The per-feature Alembic version tables (`alembic_<feature_name>`) are managed separately per feature — they are not created here.

**Must run before sessions** (sessions may use the database).

---

### 4. Session initialization

```python
def _init_sessions(app):
    SessionManager(app)
```

Initializes Flask-Session. The session backend is determined by `SESSION_TYPE` in `app.config`:

- `"redis"` — server-side sessions stored in Redis (requires `SESSION_REDIS` config key)
- `"filesystem"` — sessions stored on disk (used in testing)

---

### 5. Logging

```python
def _init_logging(app):
    LoggingManager(app).setup_logging()
```

Configures log handlers, formatters, and log level. The log file path resolves to `<product>/app.log` via `PathUtils.get_app_log_dir()`.

---

### 6. Error handlers

```python
def _init_error_handlers(app):
    ErrorHandlerManager(app).register_error_handlers()
```

Registers Flask error handlers for `400`, `401`, `404`, and `500`. `ErrorHandlerManager` first attempts to import custom handlers from `<product>.errors`; if that module is missing, it falls back to built-in template-based responses.

To customize error pages, define handler functions in your product's `errors.py`:

```python
# sample_splent_app/src/sample_splent_app/errors.py

def handle_500(e):
    return render_template("errors/500.html"), 500

def handle_404(e):
    return render_template("errors/404.html"), 404
```

---

### 7. Jinja context

```python
def _init_jinja_context(app):
    context = {"SPLENT_APP": os.getenv("SPLENT_APP")}
    JinjaManager(app, context)
```

`JinjaManager` registers a Flask context processor that merges:
- The base context dict passed here (e.g., `SPLENT_APP`)
- Each feature's `inject_context_vars(app)` return value

The result is available in every Jinja template as template globals, without any explicit `render_template` argument.

`JinjaManager` also injects `get_template_hooks(name)` as a Jinja global for the [template hook system](/framework/template-system).

---

### 8. Feature registration

```python
def _init_features(app):
    FeatureManager(app, strict=False).register_features()
```

The final step. `FeatureManager`:

1. Reads `[project.optional-dependencies].features` from the active product's `pyproject.toml`.
2. Resolves the topological load order via `FeatureLoadOrderResolver` (UVL constraints).
3. For each feature in order, calls `FeatureLoader.load(ref)` which:
   - Locates the symlink in `features/<namespace>/`
   - Validates the `src/<org>/<name>/` directory structure
   - Adds the `src/` root to `sys.path`
   - Imports the feature package and its `routes`, `models`, `hooks` submodules
   - Calls `feature.config.inject_config(app)` if present
   - Calls `feature.init_feature(app)` if present
   - Registers all `Blueprint` instances found in the module

`strict=False` means missing optional submodules (`routes`, `models`, `hooks`) are silently ignored. Set `strict=True` to raise on any missing dependency during development.

After all features are loaded, the app is fully initialized and ready to serve requests.

---

## Why this order matters

| Step | Depends on |
|------|-----------|
| Namespace init | Nothing — must be first |
| Config | Namespace (product module importable) |
| Database | Config (`SQLALCHEMY_DATABASE_URI`) |
| Sessions | Config (`SESSION_TYPE`, `SESSION_REDIS`) |
| Logging | Config |
| Error handlers | Nothing strict, but by convention after config |
| Jinja | Nothing strict |
| Features | **Everything above** — features may use db, sessions, config, Jinja |

---

## Testing mode

When running tests, the factory is called with `"testing"`:

```python
app = create_app("testing")
```

This selects `TestingConfig` which:
- Sets `TESTING = True`, `DEBUG = False`
- Points the database to the test database (`MARIADB_DATABASE_TEST`)
- Uses `SESSION_TYPE = "filesystem"` (no Redis required)

The framework's pytest fixtures call `create_app("testing")` automatically. See [Testing the Framework](/contributing/testing-the-framework).
