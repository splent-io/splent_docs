---
layout: default
title: Configuration
parent: SPLENT Framework
permalink: /framework/configuration
nav_order: 2
---

# Configuration
{: .no_toc }

SPLENT uses a layered configuration system. Each layer can add or override keys, and the framework tracks the origin of every value so you can inspect exactly where a setting came from.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Configuration hierarchy

Configuration is applied in this order. Later layers override earlier ones.

| Order | Layer | Source | Example |
|-------|-------|--------|---------|
| 1 | **Framework defaults** | `splent_framework.configuration.default_config` | `SECRET_KEY`, `SQLALCHEMY_TRACK_MODIFICATIONS` |
| 2 | **Product config** | `<product>/src/<product>/config.py` | Database name, custom flags |
| 3 | **Feature config** | `<feature>/config.py` → `inject_config(app)` | `REDIS_URL`, `MAIL_HOST`, `SESSION_TYPE` |

Every key set by the product config or by a feature is recorded in `app.extensions["splent_config_trace"]` with its value and source. The framework defaults have no trace entry of their own. `ConfigManager` loads one config class, the product's or the framework's own when the product has no `config.py`, and traces every key of that class as `product (<SPLENT_APP>)`. Use [`product:config`](#inspecting-the-resolved-configuration) to view the trace.

---

## Framework defaults

**File**. `splent_framework/src/splent_framework/configuration/default_config.py`

The base class `Config` provides sensible defaults. Environment-specific classes inherit from it.

```python
class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev_test_key_...")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    TEMPLATES_AUTO_RELOAD = True
    UPLOAD_FOLDER = "uploads"

    def __init__(self):
        self.TIMEZONE = os.getenv("TIMEZONE", "Europe/Madrid")
        self.BABEL_DEFAULT_LOCALE = (os.getenv("BABEL_DEFAULT_LOCALE") or "").strip() or "en"
        self.BABEL_SUPPORTED_LOCALES = _locales(...)      # BABEL_SUPPORTED_LOCALES
        self.BABEL_NEGOTIATE_FROM_HEADER = ...            # BABEL_NEGOTIATE_FROM_HEADER


class DevelopmentConfig(Config):
    DEBUG = True

    def __init__(self):
        super().__init__()
        self.SQLALCHEMY_DATABASE_URI = _build_db_uri("MARIADB_DATABASE", "default_db")


class TestingConfig(Config):
    TESTING = True
    WTF_CSRF_ENABLED = False

    def __init__(self):
        super().__init__()
        self.SQLALCHEMY_DATABASE_URI = _build_db_uri("MARIADB_TEST_DATABASE", "default_test_db")


class ProductionConfig(Config):
    DEBUG = False

    def __init__(self):
        super().__init__()
        secret_key = os.getenv("SECRET_KEY")
        if not secret_key or not secret_key.strip():
            raise RuntimeError("SECRET_KEY environment variable must be set in production.")
        if secret_key.strip() in (SECRET_KEY_PLACEHOLDER, DEV_SECRET_KEY):
            raise RuntimeError("SECRET_KEY is still the placeholder or the development key. ...")
        if len(secret_key.strip()) < MIN_SECRET_KEY_LENGTH:  # 32
            logger.warning("SECRET_KEY is shorter than %s characters. ...", MIN_SECRET_KEY_LENGTH)
        self.SECRET_KEY = secret_key
        self.SQLALCHEMY_DATABASE_URI = _build_db_uri("MARIADB_DATABASE", "default_db")
```

A few key points are worth noting.
- `SECRET_KEY` defaults to a dev value in dev/test. `ProductionConfig` **raises an error** when it is not set, is blank, is still the `<SET>` placeholder from the example env files, or is the development key. A key shorter than 32 characters is accepted but logs a warning. Generate one with `python -c "import secrets; print(secrets.token_urlsafe(48))"`.
- `SESSION_TYPE` is intentionally **not set** here. It must come from a session feature (`splent_feature_session_redis` or `splent_feature_session_filesystem`).
- Database URIs are built at instantiation time from env vars (`MARIADB_USER`, `MARIADB_PASSWORD`, `MARIADB_HOSTNAME`, `MARIADB_DATABASE`). The user and password are percent-encoded, so a password may contain characters such as `@ / # : ? %`.

---

## Product configuration

**File**. `<product>/src/<product>/config.py`

A product config extends the framework's environment-specific classes. The scaffold generates a minimal file. Only override what your product actually needs.

```python
from splent_framework.configuration.default_config import (
    DevelopmentConfig as BaseDev,
    TestingConfig as BaseTest,
    ProductionConfig as BaseProd,
)


class DevelopmentConfig(BaseDev):
    pass


class TestingConfig(BaseTest):
    pass


class ProductionConfig(BaseProd):
    pass
```

### How it's loaded

1. `ConfigManager` reads `SPLENT_APP` (e.g., `my_first_app`).
2. It imports `my_first_app.config`.
3. It selects the class matching the environment (`DevelopmentConfig`, `TestingConfig`, or `ProductionConfig`).
4. All uppercase attributes are injected into `app.config`.

If a product does not provide a `config.py`, the framework falls back to its own defaults.

### What to customize

Override only what differs from the framework defaults.

```python
import os
from urllib.parse import quote

from splent_framework.configuration.default_config import (
    DevelopmentConfig as BaseDev,
    TestingConfig as BaseTest,
    ProductionConfig as BaseProd,
)


class DevelopmentConfig(BaseDev):
    # Enable Flask's template loading explanation for debugging
    EXPLAIN_TEMPLATE_LOADING = True


class TestingConfig(BaseTest):
    # Use a specific test database for this product
    def __init__(self):
        super().__init__()
        user = quote(os.getenv("MARIADB_USER", "default_user"), safe="")
        password = quote(os.getenv("MARIADB_PASSWORD", "default_password"), safe="")
        self.SQLALCHEMY_DATABASE_URI = (
            f"mysql+pymysql://{user}:{password}@"
            f"{os.getenv('MARIADB_HOSTNAME', 'localhost')}:3306/"
            f"{os.getenv('MARIADB_TEST_DATABASE', 'my_product_test_db')}"
        )


class ProductionConfig(BaseProd):
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
```

Quote the user and password with `quote(..., safe="")` (not `quote_plus`, which SQLAlchemy would read back with a literal `+` for each space), otherwise a password containing `@`, `/`, `#`, `:` or `?` moves part of itself into the host name.

{: .warning }
> Do not import `_build_db_uri` from the framework. It is an internal helper (underscore prefix). If you need a custom database URI, build it directly as shown above, or just inherit the default from the framework.

### What NOT to do

```python
# BAD: repeating what the framework already provides
class DevelopmentConfig(BaseDev):
    DEBUG = True                    # already True in BaseDev
    TEMPLATES_AUTO_RELOAD = True    # already True in Config

# BAD: importing private helpers
from splent_framework.configuration.default_config import _build_db_uri

# BAD: hardcoding session type (this belongs to a session feature)
class TestingConfig(BaseTest):
    SESSION_TYPE = "filesystem"     # should come from splent_feature_session_filesystem
```

---

## Feature configuration

**File**. `<feature>/src/<namespace>/<feature>/config.py`

Features inject configuration via an `inject_config(app)` function. This runs **after** the product config, so features can add keys or override product-level values.

```python
import os

def inject_config(app):
    app.config.update({
        "KEY": os.getenv("KEY", "default"),
    })
```

### Real examples

**splent_feature_redis** provides `REDIS_URL` for other features.

```python
import os

def inject_config(app):
    app.config.update({
        "REDIS_URL": os.getenv("REDIS_URL", "redis://redis:6379"),
    })
```

**splent_feature_session_redis** reads `REDIS_URL` (set by the redis feature) and configures Flask-Session. It also gives each product its own Redis key prefix and session cookie name. Two products served from the same host (localhost on different ports, for example) share cookies, and with one Redis store they would otherwise overwrite each other's sessions. A new session backend should do the same. Here is its `config.py` without the module docstring.

```python
import os
import redis


def inject_config(app):
    redis_url = app.config.get("REDIS_URL") or os.getenv(
        "REDIS_URL", "redis://redis:6379"
    )

    # Isolate sessions per product. Two products served from the same host
    # (e.g. localhost on different ports) share cookies, and a shared Redis
    # store would otherwise mix their sessions. A per-product key prefix and
    # cookie name keep them fully separate.
    product = os.getenv("SPLENT_APP") or app.import_name.split(".")[0]

    app.config.update(
        {
            "SESSION_TYPE": "redis",
            "SESSION_PERMANENT": False,
            "SESSION_REDIS": redis.from_url(redis_url),
            "SESSION_KEY_PREFIX": f"{product}:",
            "SESSION_COOKIE_NAME": f"{product}_session",
        }
    )
```

`product:config` hides `SESSION_COOKIE_NAME` with Flask's other internal keys. Pass `--all` to see it.

**splent_feature_mail** injects SMTP settings from env vars with `setdefault`, so anything the product or its `.env` already set is respected and only the gaps are filled. The defaults target MailHog (`localhost`, port `1025`, no TLS, no credentials), so development works out of the box. Here is its `config.py`.

```python
"""mail feature configuration.

Injects SMTP/email environment variables into Flask app.config so the
MailService can send mail through any SMTP server. Defaults target MailHog
(host=localhost, port=1025, no TLS/auth) so development works out of the box;
set real values in the product's .env for production.

To regenerate from source code: splent feature:inject-config splent_feature_mail
"""

import os


def inject_config(app):
    # setdefault: respect anything the product/.env already set; only fill gaps.
    app.config.setdefault("MAIL_HOST", os.getenv("MAIL_HOST", "localhost"))
    app.config.setdefault("MAIL_PORT", int(os.getenv("MAIL_PORT", "1025")))
    # product:env writes TOML booleans as "true"/"false"; accept those and the
    # usual spellings, like every other SPLENT feature does.
    app.config.setdefault(
        "MAIL_USE_TLS",
        os.getenv("MAIL_USE_TLS", "0").strip().lower() in ("1", "true", "yes", "on"),
    )
    app.config.setdefault("MAIL_USERNAME", os.getenv("MAIL_USERNAME", ""))
    app.config.setdefault("MAIL_PASSWORD", os.getenv("MAIL_PASSWORD", ""))
    app.config.setdefault("MAIL_FROM", os.getenv("MAIL_FROM", "no-reply@localhost"))
```

There is no separate MailHog feature. Because mail already points at MailHog and only fills gaps, a product that needs a real SMTP server sets `MAIL_HOST`, `MAIL_PORT`, `MAIL_USE_TLS`, `MAIL_USERNAME`, `MAIL_PASSWORD` and `MAIL_FROM` in its `.env` and nothing else changes.

### Key rules for feature config

1. **Always read from env vars.** Use `os.getenv()` with sensible defaults. Never hardcode secrets or host-specific values.
2. **Use `app.config.get()` to read values set by other features.** This is how `session_redis` reads `REDIS_URL` from `redis`.
3. **Feature load order determines override order.** UVL constraints control which feature loads first. If the UVL declares that `session_redis` requires `redis`, then redis's `inject_config` runs first and session_redis can read `REDIS_URL` from `app.config`. A feature that writes a key with `app.config.update()` overwrites whatever an earlier layer set; one that uses `setdefault()`, like mail, only fills gaps.
4. **Do not set `SESSION_TYPE` from a product config.** Session configuration is the responsibility of a session feature.

### Auto-generating config.py

If a feature uses `os.getenv()` directly in services or routes but lacks a `config.py`, the framework cannot trace those values. Use [`feature:inject-config`](/cli/feature/inject-config) to auto-generate `config.py` from your source code.

```bash
splent feature:inject-config splent_feature_notes
```

This scans all `os.getenv()` calls in the feature's source and generates a `config.py` with the appropriate `inject_config(app)` function.

---

## Inspecting the resolved configuration

### product:config

Shows the final resolved configuration with full origin tracing.

```bash
splent product:config
```

Each key shows its current value and which layer set it. Flask's own keys (including `SECRET_KEY` and the `SESSION_COOKIE_*` family) are hidden unless you pass `--all`.

```
  my_first_app  [dev]  4 feature(s) injecting config

  KEY                      VALUE                     SOURCE
  ──────────────────────────────────────────────────────────────────────────────
  MAIL_HOST                'localhost'               feature (splent_feature_mail)
  REDIS_URL                'redis://redis:6379'      feature (splent_feature_redis)
  SESSION_TYPE             'redis'                   feature (splent_feature_session_redis)
  SQLALCHEMY_DATABASE_URI  'mysql+pymysql://…'       product (my_first_app)
  TIMEZONE                 'Europe/Madrid'           product (my_first_app)
```

If a feature overwrites a key an earlier layer set, a warning is displayed.

```
  ⚠  Overwritten keys:
     REDIS_URL: 'redis://localhost:6379' (product (my_first_app)) → 'redis://redis:6379' (feature (splent_feature_redis))
```

Filter by feature or key name.

```bash
splent product:config --all                 # Include Flask's internal keys
splent product:config --feature redis       # Only keys set by redis-related features
splent product:config --key session         # Only keys containing "session"
```

### check:env

Validates the workspace environment, that is `.env`, `SPLENT_APP`, tool versions and credentials.

```bash
splent check:env
```

### product:validate

Runs a comprehensive validation including configuration consistency.

```bash
splent product:validate
```

---

## Environment variables

The framework and features read configuration from environment variables defined in the `.env` file. Key variables are listed below.

| Variable | Default | Used by |
|----------|---------|---------|
| `SPLENT_APP` | (none, required) | `ConfigManager` (imports `<SPLENT_APP>.config`, or the framework defaults when that module is missing) and `FeatureManager` (refuses to load features without it) |
| `SPLENT_ENV` | (none, `DevelopmentConfig`) | Picks the config class when `create_app()` is called without a name. `dev` or `development` loads `DevelopmentConfig`, `prod` or `production` loads `ProductionConfig`, and `test` or `testing` loads `TestingConfig`. Any other value, or none, falls back to `FLASK_ENV` (same values), then to `DevelopmentConfig`. It also picks the feature list. The long spellings count as the short ones, so `production` reads `features_prod`. `FLASK_ENV` only affects the config class and never selects a feature list. Not in the workspace `.env`. It is injected by `product:env --merge` (dev) or `product:build` and `product:deploy` (prod). `product:containers` detects it from the running web container. |
| `SECRET_KEY` | dev fallback | `Config` base class |
| `MARIADB_USER` | `default_user` | Database URI builder |
| `MARIADB_PASSWORD` | `default_password` | Database URI builder |
| `MARIADB_HOSTNAME` | `localhost` | Database URI builder |
| `MARIADB_DATABASE` | `default_db` | Dev/prod database name |
| `MARIADB_TEST_DATABASE` | `default_test_db` | Test database name |
| `TIMEZONE` | `Europe/Madrid` | `Config` base class |
| `BABEL_DEFAULT_LOCALE` | `en` (also when set but blank) | `Config` base class, `LocaleManager` |
| `BABEL_SUPPORTED_LOCALES` | the default locale | `Config` base class (comma separated; the default is always included, first) |
| `BABEL_NEGOTIATE_FROM_HEADER` | off | `Config` base class (`1`/`true`/`yes`/`on` lets the browser's `Accept-Language` pick the language) |
| `SPLENT_TRUSTED_PROXIES` | `0` | `ProxyManager` (number of reverse proxies in front of the app) |
| `SPLENT_TRUSTED_PROXY_HEADERS` | (none) | `ProxyManager`. A comma separated list of `prefix` and `port` that trusts `X-Forwarded-Prefix` and `X-Forwarded-Port` from the proxy. Read only when `SPLENT_TRUSTED_PROXIES` is 1 or more. The scaffolded `docker/.env.prod.example` carries it commented out (`# SPLENT_TRUSTED_PROXY_HEADERS=prefix`). Uncomment it only behind a proxy that sets `X-Forwarded-Prefix`, such as an app mounted under a path. |
| `REDIS_URL` | `redis://redis:6379` | `splent_feature_redis` |
| `MAIL_HOST` | `localhost` | `splent_feature_mail` (with `MAIL_PORT` `1025`, `MAIL_USE_TLS` `0`, `MAIL_USERNAME`, `MAIL_PASSWORD` and `MAIL_FROM` `no-reply@localhost`) |

{: .important }
> The `.env` file is git-ignored and generated from `.env.example`. Never commit credentials. See [Environment files](/foundations/sources-of-truth/env-files) for the full variable reference.

---

## See also

- [Feature anatomy (config.py)](/foundations/feature-anatomy/key-files#configpy). How features define `inject_config`
- [`feature:inject-config`](/cli/feature/inject-config). Auto-generate config.py from source code
- [`product:config`](/cli/product/config). Inspect resolved configuration
- [`check:env`](/cli/check/env). Validate environment variables
- [Application initialization](/framework/application-initialization). The full startup sequence
