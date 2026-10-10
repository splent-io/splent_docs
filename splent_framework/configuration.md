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
| 4 | **Operator environment** | the deployment's `.env` | `MAX_CONTENT_LENGTH`, `SPLENT_COOKIE_SECURE` |

The fourth layer holds only two settings, the ones that describe the deployment rather than the product. Only the deployment knows whether it is served over HTTPS and how large its uploads are, so when the variable is set its value wins over the product's config and over every feature's `inject_config`. The factory applies them after the features load (the [operator settings step](/framework/application-initialization#operator-settings)). Every other variable in the `.env` reaches `app.config` through one of the first three layers.

Every key set by the product config, by a feature or by the operator environment is recorded in `app.extensions["splent_config_trace"]` with its value and source. The framework defaults have no trace entry of their own. `ConfigManager` loads one config class, the product's or the framework's own when the product has no `config.py`, and traces every key of that class as `product (<SPLENT_APP>)`. Use [`product:config`](#inspecting-the-resolved-configuration) to view the trace.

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

    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True, "pool_recycle": 3600}
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
    SPLENT_COOKIE_SECURE = "auto"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    REMEMBER_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_SAMESITE = "Lax"

    def __init__(self):
        self.TIMEZONE = os.getenv("TIMEZONE", "Europe/Madrid")
        self.SQLALCHEMY_ENGINE_OPTIONS = dict(self.SQLALCHEMY_ENGINE_OPTIONS or {})
        for key, value in operator_settings(production=False).items():
            setattr(self, key, value)                     # MAX_CONTENT_LENGTH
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
    PREFERRED_URL_SCHEME = "https"

    def __init__(self):
        super().__init__()
        for key, value in operator_settings(production=True).items():
            setattr(self, key, value)                     # also SPLENT_COOKIE_SECURE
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
- The connection pool, the request size limit and the cookie flags have production defaults, described in the next section. Each config instance gets its own copy of `SQLALCHEMY_ENGINE_OPTIONS`, so a product or a feature that edits the options in place changes its own app and not the default every other app starts from.

---

## Production defaults

A product built with `create_splent_app` gets these without writing any code. Each one can be changed, by the product in its `config.py` or by the deployment in its `.env`, as each subsection says. The scaffolded `docker/.env.prod.example`, and the `deploy/.env.example` and `deploy/.env` that [`product:build`](/cli/product/build) and [`product:deploy`](/cli/product/deploy) write, list the ones an operator is most likely to touch, commented out with their explanation.

### Database connections

MariaDB closes a connection that has been idle for `wait_timeout` seconds (eight hours by default) and forgets every connection when it restarts. A pooled connection does not find out until it is used, so each gunicorn worker used to answer its first request after a database restart, or after a quiet night, with a 500.

```python
SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True, "pool_recycle": 3600}
```

`pool_pre_ping` tests a connection when it leaves the pool and replaces it when it is dead. `pool_recycle` retires a connection after an hour, well before the server would drop it, so the ping rarely has anything to replace. To change one option and keep the others, spread the default in the product's `config.py`.

```python
class ProductionConfig(BaseProd):
    SQLALCHEMY_ENGINE_OPTIONS = {**BaseProd.SQLALCHEMY_ENGINE_OPTIONS, "pool_size": 20}
```

### Request size

`MAX_CONTENT_LENGTH` is the largest request body the app reads, 16 MB by default. Werkzeug refuses anything bigger with 413 before a view sees it, so a stranger cannot make a worker hold an arbitrary upload in memory. The [413 handler](/framework/application-initialization#request-body-too-large) answers JSON to an API client and the product's `413.html` (or the plain page) to a browser.

A product whose features take larger files raises it in its `config.py`. A deployment raises or lowers it with the `MAX_CONTENT_LENGTH` variable, which wins over the product and over any feature. The variable takes a number of bytes or a size with `K`, `M` or `G` (`16777216`, `16M`, `64MB`), and `0`, `none` or `unlimited` removes the limit. A value it cannot read stops the app at start with an error, instead of silently removing the limit.

### Cookies

The session cookie and Flask-Login's remember-me cookie are `HttpOnly`, so no script can read them, and `SameSite=Lax`, so a browser leaves them off a cross site POST, in every config.

Every cookie the app sets, those two and any a feature sets, is `Secure` when the request arrived over HTTPS, directly or through a [trusted proxy](/framework/application-initialization#reverse-proxies), and not when it arrived over plain HTTP. That is `auto`, what an unset `SPLENT_COOKIE_SECURE` means and the default in every config. In the `.env` only `true` and `false` are read, and any other value is ignored with a warning. A browser drops a `Secure` cookie that arrives over plain HTTP, so following the request is what lets the same image work everywhere. The production tutorial on `localhost` and a local rehearsal sign in without any setting, and a deployment behind TLS gets `Secure` cookies once the proxy is trusted.

| `SPLENT_COOKIE_SECURE` | Cookies | Links built outside a request |
|------------------------|---------|-------------------------------|
| unset (`auto`) | `Secure` when the request arrived over HTTPS | `https` in production |
| `true` | always `Secure` | `https` |
| `false` | never `Secure` | `http` |

Links built outside a request are those of a CLI command that sends a mail, for example. Inside a request a link takes the scheme the request arrived on. The variable is read only in production, and it wins over the product's config and over any feature. A product can also set `SPLENT_COOKIE_SECURE = True` in its `config.py`.

Behind the proxy, set `SPLENT_TRUSTED_PROXIES=1` (see [Reverse proxies](/framework/application-initialization#reverse-proxies)). Without it the app does not believe the `https` the proxy reports, so the cookies are not `Secure`, the links it builds start with `http://` and HSTS is never sent. The auth feature's [login throttle](/cli/product/deploy#failed-logins) also counts every visitor as the proxy's one address, so the failed logins of everyone together spend the budget of that address.

Two steps of the factory do the marking. The [cookie security step](/framework/application-initialization#cookie-security) marks every cookie of the response, and the [session cookies step](/framework/application-initialization#session-cookies) makes the session interface follow the request too, because the session cookie is written after every other hook.

### Security headers

Every response carries these headers unless a view or a feature already set them. Each setting is read from the product's `config.py` first and the environment second, so a product can fix a value and an operator can set the rest in the `.env`.

| Variable | Default | What it does |
|----------|---------|--------------|
| `SPLENT_SECURITY_HEADERS` | `true` | Sends the policy below. `false` sends none of it, for a proxy that already does. |
| (none) | always | `X-Content-Type-Options: nosniff`. A file is what its `Content-Type` says, never what a browser guesses from its bytes. |
| `SPLENT_FRAME_OPTIONS` | `SAMEORIGIN` | The product's own pages may frame each other (a preview in the admin panel), no other site may. `DENY` forbids it entirely, `off` sends nothing. |
| `SPLENT_REFERRER_POLICY` | `strict-origin-when-cross-origin` | Another site learns which site a visitor came from, not which page. Any Referrer-Policy value. |
| `SPLENT_PERMISSIONS_POLICY` | `camera=(), microphone=(), geolocation=(), payment=(), usb=()` | The whole Permissions-Policy value. Under the default an embedded map loses its location button and still works. A product that needs one of them allows it here, for example `geolocation=(self "https://www.google.com")`. |
| `SPLENT_NO_STORE_SIGNED_IN` | `true` | `Cache-Control: no-store` and `Vary: Cookie` on every page for a signed-in user, so a page with their data is not kept by the browser or by anything in between. Assets are left alone, and so is a response whose view chose its own caching (`public`, `private`, a `max-age`). |
| `SPLENT_HSTS_MAX_AGE` | `31536000` (a year) | `Strict-Transport-Security`, sent only over HTTPS, directly or through a trusted proxy. `0` turns it off. |
| `SPLENT_HSTS_INCLUDE_SUBDOMAINS`, `SPLENT_HSTS_PRELOAD` | `false` | The two optional HSTS directives. They stay off by default because they bind every other host of the same domain too. `preload` is only sent together with `includeSubDomains`, which the browsers' preload lists require as well, so `SPLENT_HSTS_PRELOAD=true` on its own changes nothing. |
| `SPLENT_CONTENT_SECURITY_POLICY` | none | A Content-Security-Policy to send. It is opt in, since templates written before this policy carry inline scripts and styles that a strict policy would block. |
| `SPLENT_CSP_REPORT_ONLY` | `false` | Sends that policy as `Content-Security-Policy-Report-Only`, which reports what would break without breaking it. Try a policy this way first. |

### Versioned assets

Every asset URL the app builds carries `?v=<mtime>`, the modification time of the file behind it, so the URL changes whenever the file does. A response whose version matches the file it serves is sent with `Cache-Control: public, max-age=31536000, immutable`, and a returning visitor fetches no stylesheet or script at all. Any other URL is revalidated as before.

| Variable | Default | What it does |
|----------|---------|--------------|
| `SPLENT_ASSET_MAX_AGE` | `31536000` (a year) | Seconds a versioned asset may be cached. `0` turns the long caching off. |
| `SPLENT_ASSET_VERSIONING` | `true` | `false` stops adding `?v=` to the URLs `url_for` builds. The asset registry still versions what it renders. |

Assets stay inside the feature that ships them, and the asset route never serves what only exists to build them (source maps, bundler and package manifests, dotfiles, `node_modules/`). See [Asset routes](/framework/architecture-layers/blueprints#asset-routes).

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
    # The product's features take uploads of up to 64 MB
    MAX_CONTENT_LENGTH = 64 * 1024 * 1024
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

class ProductionConfig(BaseProd):
    SESSION_COOKIE_HTTPONLY = True  # already True in Config
    SESSION_COOKIE_SAMESITE = "Lax" # already "Lax" in Config

# BAD: importing private helpers
from splent_framework.configuration.default_config import _build_db_uri

# BAD: hardcoding session type (this belongs to a session feature)
class TestingConfig(BaseTest):
    SESSION_TYPE = "cachelib"       # should come from splent_feature_session_filesystem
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

**splent_feature_session_filesystem** keeps sessions as files on disk, for a product whose workers all run on one host. Its `inject_config` sets `SESSION_TYPE` to `cachelib` and hands Flask-Session a `SessionFileCache`, a cachelib `FileSystemCache` that keeps signed-in members when the store fills up. Every setting has a default that works in production, and all four are declared in the feature's `[tool.splent.config]`.

| Variable | Default | What it does |
|----------|---------|--------------|
| `SESSION_FILE_DIR` | `/tmp/flask_sessions` | Where the session files are written. In production, a path on a named volume (see below). |
| `SESSION_FILE_THRESHOLD` | `100000` | How many sessions are kept before some are evicted. `0` means no limit. |
| `SESSION_FILE_ANONYMOUS_LIFETIME` | `86400` (a day) | Seconds a session nobody signed in to is kept. `0` gives it a member's lifetime, Flask's `PERMANENT_SESSION_LIFETIME`. |
| `SESSION_FILE_CLEANUP_INTERVAL` | `3600` (an hour) | Least seconds between two sweeps for expired sessions, counted for the whole directory, not per worker. `0` sweeps only when the store is over its threshold. |

A value that is not a whole number of zero or more stops the app at start with an error that names the variable. A blank line in the `.env` means the default.

Every page with a form, `/login` included, puts a CSRF token in the session, so every anonymous visit to one leaves a file. With cachelib's own limit of 500 files, a few hundred visits from a crawler evicted the signed-in members, whose sessions were the oldest. Now a visitor's session lives for a day and a member's for Flask's 31 days, so a full store evicts visitors first. A full store is pruned in one scan, down to a tenth below the threshold, and expired sessions are swept once per interval. Both scans run in a background thread of the worker, so no request waits on the directory. Keep `SESSION_FILE_ANONYMOUS_LIFETIME` at least as long as `WTF_CSRF_TIME_LIMIT` (an hour by default), or a slow visitor's form fails with "The CSRF session token is missing". The app logs a warning at start when the two disagree.

Under `/tmp` the sessions live inside the container, so every deploy of a new image signs everybody out. In production point `SESSION_FILE_DIR` at a named volume that every worker of the product sees.

```yaml
services:
  <product>_web_deploy:
    environment:
      SESSION_FILE_DIR: /var/lib/splent/sessions
    volumes:
      - sessions:/var/lib/splent/sessions
volumes:
  sessions:
```

Workers on more than one host each with a directory of their own would sign people out whenever a load balancer moved them. That case is what `splent_feature_session_redis` is for. The file format is the same as in earlier versions of the feature, which used Flask-Session's deprecated `filesystem` type, so existing sessions survive the upgrade.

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

A key the deployment's `.env` fixed (`MAX_CONTENT_LENGTH`, and `SPLENT_COOKIE_SECURE` in production) shows the source `operator environment`. If a feature overwrites a key an earlier layer set, a warning is displayed.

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
| `SPLENT_COOKIE_SECURE` | `auto` | `CookieSecurityManager`, `ProductionConfig` and the [operator settings step](/framework/application-initialization#operator-settings). Left unset, a cookie is `Secure` when the request arrived over HTTPS. `true` forces it, `false` never sets it. See [Cookies](#cookies) |
| `MAX_CONTENT_LENGTH` | `16M` | `Config` and the operator settings step. Bytes or a size with `K`, `M`, `G`, `0` for no limit. See [Request size](#request-size) |
| `SPLENT_SECURITY_HEADERS`, `SPLENT_FRAME_OPTIONS`, `SPLENT_REFERRER_POLICY`, `SPLENT_PERMISSIONS_POLICY`, `SPLENT_NO_STORE_SIGNED_IN`, `SPLENT_HSTS_*`, `SPLENT_CONTENT_SECURITY_POLICY`, `SPLENT_CSP_REPORT_ONLY` | see [Security headers](#security-headers) | `SecurityHeadersManager` |
| `SPLENT_ASSET_MAX_AGE`, `SPLENT_ASSET_VERSIONING` | `31536000`, `true` | `StaticCacheManager`. See [Versioned assets](#versioned-assets) |
| `SPLENT_FEATURE_SOURCES` | (none) | `FeatureLinkResolver`. Set by `feature:test`, never by hand. See [Feature loading](/framework/feature-loading#feature-sources) |
| `REDIS_URL` | `redis://redis:6379` | `splent_feature_redis` |
| `MAIL_HOST` | `localhost` | `splent_feature_mail` (with `MAIL_PORT` `1025`, `MAIL_USE_TLS` `0`, `MAIL_USERNAME`, `MAIL_PASSWORD` and `MAIL_FROM` `no-reply@localhost`) |
| `SESSION_FILE_DIR`, `SESSION_FILE_THRESHOLD`, `SESSION_FILE_ANONYMOUS_LIFETIME`, `SESSION_FILE_CLEANUP_INTERVAL` | `/tmp/flask_sessions`, `100000`, `86400`, `3600` | `splent_feature_session_filesystem` (see [Real examples](#real-examples)) |

{: .important }
> The `.env` file is git-ignored and generated from `.env.example`. Never commit credentials. See [Environment files](/foundations/sources-of-truth/env-files) for the full variable reference.

---

## See also

- [Feature anatomy (config.py)](/foundations/feature-anatomy/key-files#configpy). How features define `inject_config`
- [`feature:inject-config`](/cli/feature/inject-config). Auto-generate config.py from source code
- [`product:config`](/cli/product/config). Inspect resolved configuration
- [`check:env`](/cli/check/env). Validate environment variables
- [Application initialization](/framework/application-initialization). The full startup sequence
