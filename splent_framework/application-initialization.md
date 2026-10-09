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

`create_splent_app()` runs 17 steps in a fixed order (`_PIPELINE` in `app_factory.py`). The pipeline cannot be reordered, since each step depends on the previous ones.

### 1. Namespace initialization

Reads the active product's `pyproject.toml` (`SPLENT_APP`) and puts on `sys.path` the `src/` of each feature it declares for the current `SPLENT_ENV`, resolved through the product's `features/` link exactly as the feature loader resolves it. This runs before any feature is imported, so a feature can import another declared feature at module level whatever the load order. Only declared features become importable. An undeclared working copy at the workspace root and other cached versions stay out, the same set a production image can import. Nothing is written to `.splent_cache`. Entries that cannot be resolved on disk (pip-installed features in a deployed image) are skipped, and without `SPLENT_APP` or a product `pyproject.toml` (the CLI container) `sys.path` is left alone. Then the namespace package of each declared org is imported, or `splent_io` when none is declared. A namespace that cannot be imported is logged as a warning and does not stop startup.

**Must run first**. Nothing can import features until this completes.

---

### 2. Configuration loading

`ConfigManager` locates the active product via `SPLENT_APP`, imports `<product>.config`, selects the class for the profile (`DevelopmentConfig`, `ProductionConfig`, or `TestingConfig`), and copies all uppercase attributes into `app.config`.

The profile is the `config_name` passed to `create_splent_app`. When it is `None`, `SPLENT_ENV` names it, then `FLASK_ENV`. `prod` or `production` loads `ProductionConfig`, `test` or `testing` loads `TestingConfig`, and `dev`, `development`, an unknown value or no value at all loads `DevelopmentConfig`.

If the product does not have a `config.py`, the framework falls back to its own `default_config.py` and `product:config` shows those keys as `framework default`. A `config.py` that exists but fails to import, for example because a dependency it imports is not installed, stops the boot with an error that names the missing module, instead of silently running on the defaults. The same rule applies to `<product>.logging` and `<product>.errors`.

The config classes already carry the [production defaults](/framework/configuration#production-defaults), such as the connection pool options, the request size limit and the cookie flags.

**Must run before any manager** that reads `app.config`.

---

### 3. Reverse proxies
{: #reverse-proxies }

`ProxyManager` installs Werkzeug's `ProxyFix` when `SPLENT_TRUSTED_PROXIES` (from `app.config` or the environment) is a number greater than `0`, the number of reverse proxies in front of the app. With the default `0` nothing is installed and `request.remote_addr` is the peer address. Behind a proxy that peer is the proxy itself, so everything that counts per client sees one visitor, the auth feature's [login throttle](/cli/product/deploy#failed-logins) among them.

Only the forwarding headers a proxy overwrites are believed. With `SPLENT_TRUSTED_PROXIES` above `0`, `X-Forwarded-For`, `X-Forwarded-Proto` and `X-Forwarded-Host` are trusted for that many hops. `X-Forwarded-Prefix` and `X-Forwarded-Port` are not, because a proxy that does not set them passes the caller's own values through, and those would rewrite every external URL the app builds. A deployment whose proxy does set them opts in with `SPLENT_TRUSTED_PROXY_HEADERS` (from `app.config` or the environment), a comma separated list of `prefix` and `port`, for example `SPLENT_TRUSTED_PROXY_HEADERS=prefix` for an app mounted under a path.

---

### 4. Security headers

`SecurityHeadersManager` registers an after-request hook that gives every response the headers a reverse proxy may or may not add. They are `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `Referrer-Policy: strict-origin-when-cross-origin`, a `Permissions-Policy` that turns off camera, microphone, geolocation, payment and USB, and `Cache-Control: no-store` with `Vary: Cookie` on the pages of a signed-in user. `Strict-Transport-Security` goes out only on a request that arrived over HTTPS, directly or through a proxy the app trusts (step 3). A `Content-Security-Policy` is sent only when the product opts in. The hook never replaces a header a view or a feature already set, so an endpoint meant to be framed elsewhere sets its own `X-Frame-Options`.

Every header has a `SPLENT_*` setting, read from `app.config` first and the environment second, like `SPLENT_TRUSTED_PROXIES`. [Configuration](/framework/configuration#security-headers) lists them. When a request says it came over HTTPS (`X-Forwarded-Proto: https`) but `SPLENT_TRUSTED_PROXIES` is `0`, the app logs once that it does not believe the proxy, builds `http://` links and sends no HSTS.

---

### 5. Cookie security
{: #cookie-security }

`CookieSecurityManager` registers an after-request hook that marks every cookie of the response `Secure` when the request arrived over HTTPS, directly or through a proxy the app trusts (step 3), and leaves it alone over plain HTTP, where a browser would drop a `Secure` cookie. It runs before the features, so Flask runs its hook after theirs and it also sees Flask-Login's remember-me cookie and any cookie a feature sets. `SPLENT_COOKIE_SECURE=true` marks every cookie whatever the request, and `false` marks none (see [Cookies](/framework/configuration#cookies)).

---

### 6. Static cache

`StaticCacheManager` adds `?v=<mtime>`, the modification time of the file behind the URL, to every asset URL `url_for` builds. That covers `url_for("static", ...)` in a product template, a blueprint's own `static` route and the `<feature>.assets` route of [`BaseBlueprint`](/framework/architecture-layers/blueprints). The URL changes whenever the file does, so a response whose `v` matches the file it serves is sent with `Cache-Control: public, max-age=31536000, immutable`, and a returning visitor fetches no stylesheet or script at all. An unversioned URL, or one whose version is stale or made up, keeps Flask's default and is revalidated every time, so no link to an old file is ever stuck in a cache. The asset registry (`get_assets`) sees the version already there and does not add a second one. `SPLENT_ASSET_MAX_AGE` and `SPLENT_ASSET_VERSIONING` change this behaviour (see [Configuration](/framework/configuration#versioned-assets)).

Steps 4 to 6 come before the features on purpose. Flask runs after-request hooks in the reverse order of registration, so a feature's hook runs first, any header it sets is kept and every cookie it sets is already there when the cookie hook looks. The static cache runs before the security hook, so a versioned asset already carries its caching when the `no-store` rule looks at the response.

---

### 7. Database initialization

`MigrationManager` does three things.
1. Initializes the `db` SQLAlchemy singleton with the Flask app. The engine is created with `SQLALCHEMY_ENGINE_OPTIONS`, which by default test a pooled connection before using it and replace it after an hour (see [Configuration](/framework/configuration#database-connections)).
2. Initializes Flask-Migrate (Alembic).
3. Creates the `splent_migrations` tracking table if it does not exist.

The per-feature Alembic version tables (`alembic_<feature_name>`) are managed separately per feature. They are not created here.

---

### 8. Logging

`LoggingManager` calls `configure_logging(app)` from the product's `<product>.logging` module when it defines one. Otherwise it adds a rotating file handler at `ERROR` level, writing to `app.config["LOG_FILE"]` (default `app.log`, relative to the working directory), plus a console handler at `INFO` level when the app runs in debug mode. Running the factory again in the same process does not add a second copy of these handlers, and in debug mode the console handler replaces Flask's own so lines are not printed twice. The rotating file handler is not safe for several processes writing the same file (several gunicorn workers), so in production prefer logging to stderr from the product's `configure_logging`, or a `WatchedFileHandler` with external rotation. The `logging.py` that `product:create` scaffolds does this. Its `configure_logging` logs to stderr, removes Flask's default handler, never adds a handler that is already there (so building the app again does not duplicate lines), and only when `LOG_FILE` is set adds a `WatchedFileHandler`, leaving rotation to logrotate.

---

### 9. Error handlers

Registers Flask error handlers for `400`, `401`, `403`, `404`, `413` and `500`. The framework first looks for custom handlers (`handle_400`, `handle_401`, `handle_403`, `handle_404`, `handle_413`, `handle_500`) in `<product>.errors`. Any that is missing falls back to a default handler. For `400`, `401`, `404`, `413` and `500` the default renders `400.html`, `401.html`, `404.html`, `413.html` or `500.html` from the product's templates (the framework ships none of these). If that template is missing too, the default answers the plain error page with the original status code.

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

#### 403, a screen the account cannot open
{: #forbidden-page }

`role_required` answers 403 in every feature, so the framework gives that status a real page and no feature has to write a handler for it. The default looks for a page in this order.

1. The product's `403.html`.
2. An `errors/403.html` that a feature ships, a theme or a skin for instance.
3. The framework's own page, drawn inside the product's `base_template.html`, so the account keeps its sidebar and everything it can still open.

The framework's page shows `403`, the heading "Access denied" and a button back to `/`. Its text tells a signed-in account "Your account cannot open this screen." and a visitor nobody has signed in "Sign in with an account that can open this screen." Its title is `Access denied · <SITE_NAME>` (or the `SPLENT_APP` name when `SITE_NAME` is not set), and it asks search engines not to index it. The strings come from the framework's own catalog (step 10), so a Spanish product shows "Acceso denegado". Without a `base_template.html`, or when the page cannot be drawn, the default answers the plain 403, never a server error.

`product:create` does not scaffold a `403.html`, so a new product gets the page inside its shell. A product that wants a different page adds `templates/403.html`.

#### 413, a request body that is too large
{: #request-body-too-large }

A body over [`MAX_CONTENT_LENGTH`](/framework/configuration#request-size) is refused before any view reads it. A client that sent JSON, or prefers JSON to HTML in its `Accept` header (the splent CLI, any API client), gets the refusal in the shape SPLENT APIs use.

```json
{"error": "The request body is larger than the 16 MB limit.", "code": "body_too_large"}
```

A browser gets the product's `413.html` when it ships one, otherwise the plain 413.

---

### 10. Locale

`LocaleManager` initialises Flask-Babel with the locale selector (session, then the `Accept-Language` header when `BABEL_NEGOTIATE_FROM_HEADER` is on, then `BABEL_DEFAULT_LOCALE`) and adds `html_lang`, `current_locale` and `supported_locales` to every template. Features register their `translations/` directories with it in step 13. See [Internationalization](/framework/i18n).

The framework has a small catalog of its own, `splent_framework/translations/`, for the few pages it draws itself (the 403 page and the 413 message). It is registered first, before any feature, and Flask-Babel lets a later catalog win, so a feature that words the same message differently has the last say in its product.

---

### 11. Jinja context

`JinjaManager` registers a Flask context processor that merges two sources.
- The base context dict (e.g., `SPLENT_APP`, plus `extra_context`)
- Each feature's `inject_context_vars(app)` return value

The result is available in every Jinja template, without any explicit `render_template` argument.

`JinjaManager` also injects these Jinja globals. They are `get_template_hooks(name)` and `render_template_hooks(name)` for the [template hook system](/framework/template-system), `get_assets`, `localized`, `feature_setting` and `feature_settings`, and `has_endpoint(name)`, which tells a template whether an endpoint exists in this product.

---

### 12. CSRF preparation

`CSRFManager.prepare(app)` creates the product's `CSRFProtect`, not yet bound to the app, and stores it in `app.extensions["splent_csrf"]`. It runs before the features so that a feature can take a token-authenticated endpoint out of the check from its `init_feature(app)` with `app.extensions["splent_csrf"].exempt(view)`. The exemption is read on every request, so it still applies once the protection is bound in the last step. With `WTF_CSRF_ENABLED = False` nothing is created and the extension is absent.

---

### 13. Feature registration

`FeatureManager` proceeds as follows (see [Feature loading](/framework/feature-loading)).

1. Reads the features for the current `SPLENT_ENV` from the active product's `pyproject.toml`.
2. Resolves the topological load order via `FeatureLoadOrderResolver` (UVL constraints, and each refiner after the feature it refines).
3. Validates refinements, populates the `RefinementRegistry`, and stops with `FeatureError` when two refiners collide (see [Validation](/foundations/extensibility/validation#collisions-between-refiners)).
4. For each feature in order, calls `FeatureLoader.load(ref)`, which does the following.
   - Locates the symlink in `features/<namespace>/`, or the copy `SPLENT_FEATURE_SOURCES` names (see [Feature loading](/framework/feature-loading#feature-sources))
   - Validates the `src/<org>/<name>/` directory structure
   - Adds the `src/` root to `sys.path`
   - Imports the feature package and its `routes`, `models`, `hooks`, `signals` submodules
   - Calls `feature.config.inject_config(app)` if present
   - Applies model extensions from refiners
   - Calls `feature.init_feature(app)` if present
   - Registers all `Blueprint` instances found in the module
   - Collects `inject_context_vars`, registers translations and CLI commands

---

### 14. Session initialization

Initializes Flask-Session. The session backend is determined by `SESSION_TYPE` in `app.config`, which the framework does **not** set. It comes from a session feature (`splent_feature_session_redis` or `splent_feature_session_filesystem`) in its `inject_config`. That is why sessions are initialised after the features. A product without either feature fails at this step with a `RuntimeError` naming both features, instead of Flask-Session's "Unrecognized value for SESSION_TYPE".

---

### 15. Session cookies
{: #session-cookies }

The session cookie is written by the session interface after every after-request hook has run, so the hook of step 5 never sees it. This step wraps the `get_cookie_secure` of the interface the session feature installed, which Flask's own interface and Flask-Session's both ask when they write the cookie, so the session cookie follows the request in the same way. `SPLENT_COOKIE_SECURE=false` keeps it from being `Secure` even when `SESSION_COOKIE_SECURE` says otherwise.

---

### 16. Operator settings
{: #operator-settings }

Two settings describe the deployment rather than the product, so the deployment's environment has the last word on them. The config classes apply them already in step 2. This step applies them again, after the product's config and every feature's `inject_config`, so a feature that sets one cannot overrule what the `.env` says.

- `MAX_CONTENT_LENGTH`, when the variable is set.
- `SPLENT_COOKIE_SECURE`, in production, when the variable is `true` or `false`. It also sets `SESSION_COOKIE_SECURE`, `REMEMBER_COOKIE_SECURE` and `PREFERRED_URL_SCHEME` (`https` or `http`). Left unset it stays `auto` and the cookies follow the request (steps 5 and 15).

Each key it sets is recorded in the config trace with the source `operator environment`, which is what [`product:config`](/cli/product/config) shows for it.

---

### 17. CSRF protection
{: #csrf-protection }

`CSRFManager` registers Flask-WTF's `CSRFProtect` for the whole product. It binds the `CSRFProtect` created in step 12, with any exemptions the features recorded on it. It runs last, after the features and the session. The cookie flags (`SESSION_COOKIE_SAMESITE` `Lax`, `SESSION_COOKIE_HTTPONLY` `True`) come from the framework's `Config`. `CSRFManager` still sets them when they are empty, which only matters for a product config class that does not inherit from the framework's. From a view module, `splent_framework.managers.csrf_manager.exempt(view)` exempts on the current app, or on the app passed as `app=`. Used as a decorator at import time, it applies to every app created afterwards. `WTF_CSRF_ENABLED = False` (the testing configuration) turns it off. [Forms and CSRF](/framework/architecture-layers/blueprints#forms-and-csrf) shows how a form or a `fetch` call sends the token.

---

## Pipeline order summary

| Step | Name | Depends on |
|------|------|-----------|
| 1 | Namespaces | Nothing; must be first |
| 2 | Config | Namespaces (product module importable) |
| 3 | Proxies | Config (`SPLENT_TRUSTED_PROXIES`, `SPLENT_TRUSTED_PROXY_HEADERS`) |
| 4 | Security headers | Proxies (HSTS needs to know whether the request came over HTTPS); must come before Features |
| 5 | Cookie security | Proxies (a cookie is `Secure` when the request came over HTTPS); must come before Features |
| 6 | Static cache | Config (`SPLENT_ASSET_*`); after Security headers, before Features |
| 7 | Database | Config (`SQLALCHEMY_DATABASE_URI`, `SQLALCHEMY_ENGINE_OPTIONS`) |
| 8 | Logging | Config |
| 9 | Error handlers | Nothing strict, but by convention after config |
| 10 | Locale | Config (`BABEL_*`) |
| 11 | Jinja context | Nothing strict |
| 12 | CSRF preparation | Config (`WTF_CSRF_ENABLED`); must come before Features |
| 13 | Features | **Everything above**; features may use db, config, Babel, Jinja |
| 14 | Sessions | Features (a session feature sets `SESSION_TYPE`) |
| 15 | Session cookies | Sessions (wraps the interface the session feature installed) |
| 16 | Operator settings | Config and Features (the `.env` wins over both) |
| 17 | CSRF | CSRF preparation, Sessions and Features (binds the instance, cookie defaults) |

The pipeline is fixed and cannot be reordered. If you need to run custom logic, do it in a feature's `init_feature(app)` hook, which runs at step 13.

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
