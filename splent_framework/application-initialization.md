---
layout: default
title: Application initialization
parent: SPLENT Framework
permalink: /framework/application-initialization
nav_order: 1
---

# Application initialization
{: .no_toc }

Every SPLENT product boots through a single function, `create_splent_app()`. It creates the Flask app, runs a fixed initialization pipeline, and returns a fully configured application. The only state outside the factory is a handful of module-level registries that features fill while loading (template hooks, signals, nav items, assets, settings schemas, file access resolvers, search sources). `FeatureManager` clears the nav, asset, settings, file access and search registries before loading, so a product only sees what its own features registered.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## The old way vs the new way

### Before (8 manual manager imports)

Previous versions of SPLENT required every product to import and wire each manager individually.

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

This was verbose, error-prone (wrong order broke things silently), and created drift between products.

### Now (1 import, 5 lines)

```python
from splent_framework import create_splent_app


def create_app(config_name=None):
    return create_splent_app(__name__, config_name)
```

With `config_name=None` the profile follows `SPLENT_ENV`. That is the entire `<product>/src/<product>/__init__.py`. The framework owns the pipeline. Products just call it.

{: .note }
> `create_splent_app` is the package's public export. Framework versions 1.6.2 and 1.7.0 shipped without a package `__init__.py`, so `from splent_framework import create_splent_app` failed with an `ImportError` on those versions; 1.7.1 restores it. If you are pinned to an affected version, import from the module directly with `from splent_framework.app_factory import create_splent_app`.

---

## The initialization pipeline

`create_splent_app()` runs 12 steps in a fixed order (`_PIPELINE` in `app_factory.py`). The pipeline cannot be reordered, since each step depends on the previous ones.

### 1. Namespace initialization

Reads the active product's `pyproject.toml` (`SPLENT_APP`) and puts on `sys.path` the `src/` of each feature it declares for the current `SPLENT_ENV`, resolved through the product's `features/` link exactly as the feature loader resolves it. This runs before any feature is imported, so a feature can import another declared feature at module level whatever the load order. Only declared features become importable. An undeclared working copy at the workspace root and other cached versions stay out, the same set a production image can import. Nothing is written to `.splent_cache`. Entries that cannot be resolved on disk (pip-installed features in a deployed image) are skipped, and without `SPLENT_APP` or a product `pyproject.toml` (the CLI container) `sys.path` is left alone. Then the namespace package of each declared org is imported, or `splent_io` when none is declared. A namespace that cannot be imported is logged as a warning and does not stop startup.

**Must run first**. Nothing can import features until this completes.

---

### 2. Configuration loading

`ConfigManager` locates the active product via `SPLENT_APP`, imports `<product>.config`, selects the class for the profile (`DevelopmentConfig`, `ProductionConfig`, or `TestingConfig`), and copies all uppercase attributes into `app.config`.

The profile is the `config_name` passed to `create_splent_app`. When it is `None`, `SPLENT_ENV` names it, then `FLASK_ENV`. `prod` or `production` loads `ProductionConfig`, `test` or `testing` loads `TestingConfig`, and `dev`, `development`, an unknown value or no value at all loads `DevelopmentConfig`.

If the product does not have a `config.py`, the framework falls back to its own `default_config.py` and `product:config` shows those keys as `framework default`. A `config.py` that exists but fails to import, for example because a dependency it imports is not installed, stops the boot with an error that names the missing module, instead of silently running on the defaults. The same rule applies to `<product>.logging` and `<product>.errors`.

**Must run before any manager** that reads `app.config`.

---

### 3. Reverse proxies

`ProxyManager` installs Werkzeug's `ProxyFix` when `SPLENT_TRUSTED_PROXIES` (from `app.config` or the environment) is a number greater than `0`, the number of reverse proxies in front of the app. With the default `0` nothing is installed and `request.remote_addr` is the peer address.

Only the forwarding headers a proxy overwrites are believed. With `SPLENT_TRUSTED_PROXIES` above `0`, `X-Forwarded-For`, `X-Forwarded-Proto` and `X-Forwarded-Host` are trusted for that many hops. `X-Forwarded-Prefix` and `X-Forwarded-Port` are not, because a proxy that does not set them passes the caller's own values through, and those would rewrite every external URL the app builds. A deployment whose proxy does set them opts in with `SPLENT_TRUSTED_PROXY_HEADERS` (from `app.config` or the environment), a comma separated list of `prefix` and `port`, for example `SPLENT_TRUSTED_PROXY_HEADERS=prefix` for an app mounted under a path.

---

### 4. Database initialization

`MigrationManager` does three things.
1. Initializes the `db` SQLAlchemy singleton with the Flask app.
2. Initializes Flask-Migrate (Alembic).
3. Creates the `splent_migrations` tracking table if it does not exist.

The per-feature Alembic version tables (`alembic_<feature_name>`) are managed separately per feature. They are not created here.

---

### 5. Logging

`LoggingManager` calls `configure_logging(app)` from the product's `<product>.logging` module when it defines one. Otherwise it adds a rotating file handler at `ERROR` level, writing to `app.config["LOG_FILE"]` (default `app.log`, relative to the working directory), plus a console handler at `INFO` level when the app runs in debug mode. Running the factory again in the same process does not add a second copy of these handlers, and in debug mode the console handler replaces Flask's own so lines are not printed twice. The rotating file handler is not safe for several processes writing the same file (several gunicorn workers), so in production prefer logging to stderr from the product's `configure_logging`, or a `WatchedFileHandler` with external rotation. The `logging.py` that `product:create` scaffolds does this. Its `configure_logging` logs to stderr, removes Flask's default handler, never adds a handler that is already there (so building the app again does not duplicate lines), and only when `LOG_FILE` is set adds a `WatchedFileHandler`, leaving rotation to logrotate.

---

### 6. Error handlers

Registers Flask error handlers for `400`, `401`, `404`, and `500`. The framework first looks for custom handlers (`handle_400`, `handle_401`, `handle_404`, `handle_500`) in `<product>.errors`; any that is missing falls back to a default handler that renders `400.html`, `401.html`, `404.html` or `500.html` from the product's templates (the framework ships none, the product scaffold does). If that template is missing too, the default answers the plain error page with the original status code.

To customize error pages, define handler functions in your product's `errors.py`. Each is called with the app and the error.

```python
# sample_splent_app/src/sample_splent_app/errors.py
from flask import render_template

def handle_500(app, e):
    return render_template("errors/500.html"), 500

def handle_404(app, e):
    return render_template("errors/404.html"), 404
```

The theme feature ships both templates, but it wires only one of them. Its
`init_feature` registers the 404 handler itself, after the framework has
registered the product's, so a product with the theme gets `errors/404.html`
with no code of its own. That page renders inside the public shell with the
product's skin, and its copy (title, message, button) is editable from the
admin Appearance screen. The 500 is different. The theme registers no handler
for it, and the framework's default renders `500.html`, not the theme's
`errors/500.html`. A product that wants the themed 500 declares `handle_500`
in its `errors.py`, as in the example above. `errors/500.html` is deliberately
self-contained, because a 500 may mean the database or the theme context are
down and the error page must not depend on either. A product that wants a
different page shadows the template path in its own `templates/`.

---

### 7. Locale

`LocaleManager` initialises Flask-Babel with the locale selector (session, then the `Accept-Language` header when `BABEL_NEGOTIATE_FROM_HEADER` is on, then `BABEL_DEFAULT_LOCALE`) and adds `html_lang`, `current_locale` and `supported_locales` to every template. Features register their `translations/` directories with it in step 10. See [Internationalization](/framework/i18n).

---

### 8. Jinja context

`JinjaManager` registers a Flask context processor that merges two sources.
- The base context dict (e.g., `SPLENT_APP`, plus `extra_context`)
- Each feature's `inject_context_vars(app)` return value

The result is available in every Jinja template, without any explicit `render_template` argument.

`JinjaManager` also injects these Jinja globals. They are `get_template_hooks(name)` and `render_template_hooks(name)` for the [template hook system](/framework/template-system), `get_assets`, `localized`, `feature_setting` and `feature_settings`, and `has_endpoint(name)`, which tells a template whether an endpoint exists in this product.

---

### 9. CSRF preparation

`CSRFManager.prepare(app)` creates the product's `CSRFProtect`, not yet bound to the app, and stores it in `app.extensions["splent_csrf"]`. It runs before the features so that a feature can take a token-authenticated endpoint out of the check from its `init_feature(app)` with `app.extensions["splent_csrf"].exempt(view)`. The exemption is read on every request, so it still applies once the protection is bound in the last step. With `WTF_CSRF_ENABLED = False` nothing is created and the extension is absent.

---

### 10. Feature registration

`FeatureManager` proceeds as follows (see [Feature loading](/framework/feature-loading)).

1. Reads the features for the current `SPLENT_ENV` from the active product's `pyproject.toml`.
2. Resolves the topological load order via `FeatureLoadOrderResolver` (UVL constraints).
3. Validates refinements and populates the `RefinementRegistry`.
4. For each feature in order, calls `FeatureLoader.load(ref)`, which does the following.
   - Locates the symlink in `features/<namespace>/`
   - Validates the `src/<org>/<name>/` directory structure
   - Adds the `src/` root to `sys.path`
   - Imports the feature package and its `routes`, `models`, `hooks`, `signals` submodules
   - Calls `feature.config.inject_config(app)` if present
   - Applies model extensions from refiners
   - Calls `feature.init_feature(app)` if present
   - Registers all `Blueprint` instances found in the module
   - Collects `inject_context_vars`, registers translations and CLI commands

---

### 11. Session initialization

Initializes Flask-Session. The session backend is determined by `SESSION_TYPE` in `app.config`, which the framework does **not** set. It comes from a session feature (`splent_feature_session_redis` or `splent_feature_session_filesystem`) in its `inject_config`. That is why sessions are initialised after the features. A product without either feature fails at this step with a `RuntimeError` naming both features, instead of Flask-Session's "Unrecognized value for SESSION_TYPE".

---

### 12. CSRF protection

`CSRFManager` registers Flask-WTF's `CSRFProtect` for the whole product, and defaults `SESSION_COOKIE_SAMESITE` to `Lax` and `SESSION_COOKIE_HTTPONLY` to `True`. It binds the `CSRFProtect` created in step 9, with any exemptions the features recorded on it. It runs last, after the features and the session, because a session feature may set the cookie keys it defaults. From a view module, `splent_framework.managers.csrf_manager.exempt(view)` exempts on the current app, or on the app passed as `app=`. Used as a decorator at import time, it applies to every app created afterwards. `WTF_CSRF_ENABLED = False` (the testing configuration) turns it off. [Forms and CSRF](/framework/architecture-layers/blueprints#forms-and-csrf) shows how a form or a `fetch` call sends the token.

---

## Pipeline order summary

| Step | Name | Depends on |
|------|------|-----------|
| 1 | Namespaces | Nothing; must be first |
| 2 | Config | Namespaces (product module importable) |
| 3 | Proxies | Config (`SPLENT_TRUSTED_PROXIES`, `SPLENT_TRUSTED_PROXY_HEADERS`) |
| 4 | Database | Config (`SQLALCHEMY_DATABASE_URI`) |
| 5 | Logging | Config |
| 6 | Error handlers | Nothing strict, but by convention after config |
| 7 | Locale | Config (`BABEL_*`) |
| 8 | Jinja context | Nothing strict |
| 9 | CSRF preparation | Config (`WTF_CSRF_ENABLED`); must come before Features |
| 10 | Features | **Everything above**; features may use db, config, Babel, Jinja |
| 11 | Sessions | Features (a session feature sets `SESSION_TYPE`) |
| 12 | CSRF | CSRF preparation, Sessions and Features (binds the instance, cookie defaults) |

The pipeline is fixed and cannot be reordered. If you need to run custom logic, do it in a feature's `init_feature(app)` hook, which runs at step 10.

---

## strict mode

By default, `create_splent_app()` initializes the feature manager with `strict=False`. This means the following.

- A feature without `config.py`, `init_feature(app)` or a Blueprint still loads; those steps are skipped (the missing Blueprint is logged as a warning).
- The app still boots even if a feature is incomplete.
- Missing conventional submodules (`routes`, `models`, `hooks`, `signals`) are never an error, in either mode. A submodule that exists but fails to import always raises `FeatureError`.

Set `strict=True` to raise `FeatureError` on any of the missing pieces above, which is useful in CI or when debugging feature loading issues.

```python
def create_app(config_name=None):
    return create_splent_app(__name__, config_name, strict=True)
```

---

## Testing mode

When running tests, the factory is called with `"testing"`.

```python
app = create_app("testing")
```

This selects `TestingConfig`, which does the following.
- Sets `TESTING = True` and `WTF_CSRF_ENABLED = False`
- Points the database to the test database (`MARIADB_TEST_DATABASE`)

The session backend still comes from the product's session feature.

The framework's pytest fixtures call `create_app("testing")` automatically. See [Testing the Framework](/contributing/testing-the-framework).
