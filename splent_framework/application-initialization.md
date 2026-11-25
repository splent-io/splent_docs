---
layout: default
title: Application initialization
parent: SPLENT Framework
permalink: /framework/application-initialization
nav_order: 1
---

# Application initialization
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

Every product builds its app with one call, `create_splent_app()`. It runs 25 steps in a fixed order, loads your features in the middle, and returns a Flask app ready to serve. You rarely change it, but it tells you where your code runs and what every app gets for free.

This is the `src/<product>/__init__.py` that `product:create` writes.

```python
from splent_framework.app_factory import create_splent_app


def create_app(config_name=None):
    return create_splent_app(__name__, config_name)
```

---

## How the app is built

<figure class="splent-figure">
<svg viewBox="0 0 760 330" role="img" aria-labelledby="ai-fig-title">
  <title id="ai-fig-title">The 25 steps of create_splent_app, before, during and after the features</title>
  <defs>
    <marker id="ai-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">25 STEPS, ALWAYS IN THIS ORDER</text>

  <rect x="20" y="36" width="230" height="284" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="60" font-size="13" font-weight="600" fill="var(--fg-strong)">Before the features</text>
  <text x="36" y="78" font-size="11" fill="var(--fg-muted)">what a feature uses as it loads</text>
  <text x="58" y="102" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">1</text>
  <text x="66" y="102" font-size="11.5" fill="var(--fg)">Namespaces</text>
  <text x="58" y="118" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">2</text>
  <text x="66" y="118" font-size="11.5" fill="var(--fg)">Configuration</text>
  <text x="58" y="134" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">3</text>
  <text x="66" y="134" font-size="11.5" fill="var(--fg)">Reverse proxies</text>
  <text x="58" y="150" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">4</text>
  <text x="66" y="150" font-size="11.5" fill="var(--fg)">Security headers</text>
  <text x="58" y="166" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">5</text>
  <text x="66" y="166" font-size="11.5" fill="var(--fg)">Cookie security</text>
  <text x="58" y="182" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">6</text>
  <text x="66" y="182" font-size="11.5" fill="var(--fg)">Static cache</text>
  <text x="58" y="198" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">7</text>
  <text x="66" y="198" font-size="11.5" fill="var(--fg)">Database</text>
  <text x="58" y="214" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">8</text>
  <text x="66" y="214" font-size="11.5" fill="var(--fg)">Logging</text>
  <text x="58" y="230" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">9</text>
  <text x="66" y="230" font-size="11.5" fill="var(--fg)">Error pages</text>
  <text x="58" y="246" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">10</text>
  <text x="66" y="246" font-size="11.5" fill="var(--fg)">API errors</text>
  <text x="58" y="262" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">11</text>
  <text x="66" y="262" font-size="11.5" fill="var(--fg)">Locale</text>
  <text x="58" y="278" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">12</text>
  <text x="66" y="278" font-size="11.5" fill="var(--fg)">Jinja context</text>
  <text x="58" y="294" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">13</text>
  <text x="66" y="294" font-size="11.5" fill="var(--fg)">CSRF preparation</text>

  <line x1="252" y1="178" x2="270" y2="178" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ai-arrow)"/>

  <rect x="274" y="36" width="212" height="284" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.6"/>
  <circle cx="300" cy="64" r="14" fill="var(--brand)"/>
  <text x="300" y="68" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">14</text>
  <text x="322" y="69" font-size="15" font-weight="700" fill="var(--fg-strong)">Features</text>
  <text x="290" y="104" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">FeatureManager</text>
  <text x="290" y="124" font-size="11" fill="var(--fg-muted)">every declared feature,</text>
  <text x="290" y="140" font-size="11" fill="var(--fg-muted)">in the order of the UVL</text>
  <text x="290" y="172" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">inject_config(app)</text>
  <text x="290" y="192" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">init_feature(app)</text>
  <text x="290" y="212" font-size="11.5" fill="var(--fg)">blueprints</text>
  <text x="290" y="232" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">inject_context_vars</text>
  <text x="290" y="252" font-size="11.5" fill="var(--fg)">translations</text>
  <text x="290" y="272" font-size="11.5" fill="var(--fg)">CLI commands</text>

  <line x1="488" y1="178" x2="506" y2="178" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ai-arrow)"/>

  <rect x="510" y="36" width="230" height="284" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="526" y="60" font-size="13" font-weight="600" fill="var(--fg-strong)">After the features</text>
  <text x="526" y="78" font-size="11" fill="var(--fg-muted)">what reads what they set</text>
  <text x="548" y="102" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">15</text>
  <text x="556" y="102" font-size="11.5" fill="var(--fg)">Page script</text>
  <text x="548" y="118" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">16</text>
  <text x="556" y="118" font-size="11.5" fill="var(--fg)">Storage</text>
  <text x="548" y="134" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">17</text>
  <text x="556" y="134" font-size="11.5" fill="var(--fg)">Sitemap</text>
  <text x="548" y="150" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">18</text>
  <text x="556" y="150" font-size="11.5" fill="var(--fg)">Sessions</text>
  <text x="548" y="166" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">19</text>
  <text x="556" y="166" font-size="11.5" fill="var(--fg)">Session cookies</text>
  <text x="548" y="182" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">20</text>
  <text x="556" y="182" font-size="11.5" fill="var(--fg)">Operator settings</text>
  <text x="548" y="198" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">21</text>
  <text x="556" y="198" font-size="11.5" fill="var(--fg)">Derived keys</text>
  <text x="548" y="214" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">22</text>
  <text x="556" y="214" font-size="11.5" fill="var(--fg)">Cookie policy</text>
  <text x="548" y="230" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">23</text>
  <text x="556" y="230" font-size="11.5" fill="var(--fg)">Background tasks</text>
  <text x="548" y="246" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">24</text>
  <text x="556" y="246" font-size="11.5" fill="var(--fg)">CSRF protection</text>
  <text x="548" y="262" text-anchor="end" font-size="11" font-weight="700" fill="var(--brand-strong)">25</text>
  <text x="556" y="262" font-size="11.5" fill="var(--fg)">Health probes</text>
</svg>
<figcaption>Steps 1 to 13 prepare what a feature uses while it loads. Steps 15 to 25 read what the features set, and the health probes wrap everything else.</figcaption>
</figure>

Your feature's code runs in step 14, when `FeatureManager` calls its `inject_config(app)` and `init_feature(app)`. Everything before it is ready by then, such as the config, `db`, Babel and the Jinja globals. Everything after it can read what your feature set. A step that raises stops the boot, and the log names the step. [The startup steps](#the-startup-steps) lists them all.

---

## Running code at startup

Put it in your feature's `init_feature(app)`. It runs once per boot, in load order, after the features you require.

```python
from splent_framework.services.service_locator import register_service


def init_feature(app):
    register_service(app, "NotesService", NotesService)
```

Code that every product of the line needs belongs in a feature, not in a product's `create_app()`. [Feature loading](/framework/feature-loading) has the full order.

---

## Choosing the configuration profile

Leave `config_name` empty and `SPLENT_ENV` picks the class of your product's `config.py`. The CLI sets it for you.

| `SPLENT_ENV`, else `FLASK_ENV` | Class |
|--------------------------------|-------|
| `prod`, `production` | `ProductionConfig` |
| `test`, `testing` | `TestingConfig` |
| `dev`, `development`, or anything else | `DevelopmentConfig` |

Pass `"development"`, `"testing"` or `"production"` to force one, as tests do with `create_app("testing")`. A product without `config.py` runs on the framework's classes. A `config.py` that fails to import stops the boot, and names the package it needs. See [Configuration](/framework/configuration).

---

## Customizing error pages
{: #error-pages }

Define a `handle_<code>(app, e)` in your product's `errors.py` for any of `400`, `401`, `403`, `404`, `413` and `500`.

```python
from flask import render_template


def handle_404(app, e):
    return render_template("errors/404.html"), 404
```

Without one, the framework renders `<code>.html` from your templates, or the plain error page when that is missing too. The 403 has rules of its own, below. A feature can register a handler of its own in `init_feature`, as a theme does for the 404, and it wins over the framework's. Keep your 500 page self-contained, since the database may be what failed.

If drawing an error page fails, the app answers the plain page, or JSON to a client that asked for it, never an empty 500. Under `/api/` every error is [problem+json](/framework/http-apis#answering-errors) instead.

### The 403 page
{: #forbidden-page }

`role_required` answers 403 in every feature, so the framework always has a page for it. It takes the first of these.

1. Your product's `403.html`.
2. An `errors/403.html` a feature ships, such as a theme.
3. The framework's own page, inside your application shell (`base_template.html`), so the account keeps its sidebar.

The framework's page says "Access denied", tells a signed-in account "Your account cannot open this screen." and a visitor to sign in with an account that can, and offers "Back to the site". It is translated, so a Spanish product shows "Acceso denegado", and search engines are told not to index it.

### A request that is too large
{: #request-body-too-large }

A body over [`MAX_CONTENT_LENGTH`](/framework/configuration#request-size) is refused before any view reads it. A client that sent JSON, or prefers it, gets this.

```json
{"error": "The request body is larger than the 16 MB limit.", "code": "body_too_large"}
```

A browser gets your `413.html`, or the plain 413.

---

## Changing how the app logs
{: #logging }

Define `configure_logging(app)` in your product's `logging.py`. The one `product:create` writes logs to stderr and, when `LOG_FILE` is set, to a file that logrotate can rotate.

```python
import logging


def configure_logging(app):
    app.logger.setLevel(logging.INFO)
```

It may run more than once in one process, so never add a handler that is already there. Without the file, the app logs `ERROR` to a rotating `app.log` (or `LOG_FILE`) and, in debug mode, `INFO` to the console. That rotating file is not safe for several workers, so keep the scaffolded `logging.py` in production.

---

## Exempting a view from CSRF
{: #csrf-protection }

Every `POST`, `PUT`, `PATCH` and `DELETE` of every feature must carry a CSRF token. A view authenticated by a token, not by the session cookie, can leave the check.

```python
from splent_framework.managers.csrf_manager import exempt


def init_feature(app):
    exempt(api_bp, app)
```

`exempt` takes a blueprint or a view, from `init_feature` or as a decorator. Never exempt a view the session can reach. `WTF_CSRF_ENABLED = False`, as in `TestingConfig`, turns the check off. [Forms and CSRF](/framework/architecture-layers/blueprints#forms-and-csrf) shows how a form or a `fetch` sends the token.

---

## Health probes
{: #health-probes }

Every app answers two probes before any feature sees the request, for `GET` and `HEAD` only.

```
GET /readyz

200 OK
{"status": "ok"}
```

| Probe | Asks | `200` when |
|-------|------|------------|
| `/healthz` | Is the process alive | Always, while it answers |
| `/readyz` | Can it serve | Every readiness check passes within `SPLENT_READY_TIMEOUT` seconds |

Otherwise `/readyz` answers `503` with `{"status": "unavailable"}`. Which check failed, and why, goes to the log and to the [readiness listeners](/framework/audit-and-reports#readiness-listeners). The web service's healthcheck and `product:deploy` ask `/readyz` (see [`product:build`](/cli/product/build)).

### Adding a readiness check

The framework checks the database, the session store when it answers a ping, and Redis in the `rq` task mode. Add the service your feature needs in `init_feature`.

```python
from splent_framework.health import register_readiness_check


def init_feature(app):
    register_readiness_check("index", lambda: client.ping(), app)
```

A check passes when it returns anything but `False` and raises nothing. While a slow check is still running, the next probes answer `503` at once.

{: .note }
> A probe runs no `before_request`, opens no session and sets no cookie. A feature that redirects every request, such as a setup wizard, cannot make the process look dead.

### Which release is running
{: #version }

`/version` names the product and the release it is running, so after a deploy you can tell the new one is live.

```
GET /version

200 OK
{"product": "splent_marketplace_app", "version": "0.3.2"}
```

The version is read once at start from the product's `pyproject.toml`, which [`product:release`](/cli/product/release) writes before it builds the image, or from the installed package when there is no `pyproject.toml`. It never shows the framework's or the features' versions. When no version can be read, the path is left to the app. Set `SPLENT_VERSION_PATH=off` to hide it.

---

## Checking the task mode at start
{: #background-tasks }

The app reads `TASKS_MODE` once every layer of the config is in. An unknown mode, or `rq` without the package or a Redis, stops the app at start instead of at the first upload. In `rq` mode `/readyz` also checks that Redis. See [Background tasks](/framework/tasks).

---

## Failing on an incomplete feature
{: #strict-mode }

```python
def create_app(config_name=None):
    return create_splent_app(__name__, config_name, strict=True)
```

By default a feature without `config.py`, `init_feature(app)` or a blueprint still loads, with a warning for the blueprint. With `strict=True` each of those is a `FeatureError`. Use it in CI, or when a feature loads but serves nothing. [Errors while loading](/framework/feature-loading#errors-while-loading) lists every case.

---

## Testing the app

```python
app = create_app("testing")
```

`TestingConfig` sets `TESTING`, turns CSRF off, runs tasks in `sync` mode and uses `MARIADB_TEST_DATABASE`. Sessions still come from your session feature. The framework's pytest fixtures do this for you, see [Testing the framework](/contributing/testing-the-framework).

---

## Advanced

{: .note }
> Flask runs after-request hooks in reverse order, and the security headers, the cookie flags and the asset cache register before the features. So a header or a cookie flag your feature sets is kept.

{: .note }
> Features fill registries while they load, such as menus, assets, settings, file access and search. Each boot clears them first, so several apps built in one process see only their own features.

{: .note }
> The deployment's `MAX_CONTENT_LENGTH` and cookie variables are applied again after the features, so a feature never overrules them.

---

## Reference

### The startup steps
{: #the-startup-steps }

| # | Step | What it does |
|---|------|--------------|
| 1 | Namespaces | Puts the `src/` of each feature the product declares for `SPLENT_ENV` on `sys.path`, so a feature can import a declared sibling at module level. Nothing undeclared becomes importable |
| 2 | Configuration | Loads the class of your `config.py`, or the framework's, into `app.config` |
| 3 | Reverse proxies | Trusts `X-Forwarded-*` from `SPLENT_TRUSTED_PROXIES` proxies. See [Securing cookies](/framework/configuration#cookies) |
| 4 | Security headers | Adds the [security headers](/framework/configuration#security-headers) to every response, never replacing one already set |
| 5 | Cookie security | Marks every cookie `Secure` when the request came over HTTPS |
| 6 | Static cache | Versions asset URLs and caches them. See [Caching assets](/framework/configuration#versioned-assets) |
| 7 | Database | Binds `db`, Flask-Migrate and the `splent_migrations` table. See [Database](/framework/database) |
| 8 | Logging | Your `configure_logging(app)`, or the defaults. See [Changing how the app logs](#logging) |
| 9 | Error pages | The 400, 401, 403, 404, 413 and 500 handlers. See [Customizing error pages](#error-pages) |
| 10 | API errors | Errors under `/api/` as problem+json. See [HTTP APIs](/framework/http-apis) |
| 11 | Locale | Flask-Babel and the framework's own catalog, before any feature's. See [i18n](/framework/i18n) |
| 12 | Jinja context | The globals and filters of every template. See [Template system](/framework/template-system#summary-of-variables-available-in-every-template) |
| 13 | CSRF preparation | Creates the product's `CSRFProtect`, so a feature can exempt a view while it loads |
| 14 | Features | Loads every feature in order. See [Feature loading](/framework/feature-loading) |
| 15 | Page script | Adds the framework's [page script](/framework/template-system#using-the-page-script) to the `layout.scripts` slot of every shell |
| 16 | Storage | Serves `/files/<feature>/...` and adds `flask storage`. See [Storage](/framework/storage) |
| 17 | Sitemap | Serves `/sitemap.xml` from what the features register. See [Adding pages to the sitemap](/framework/content#adding-pages-to-the-sitemap) |
| 18 | Sessions | Flask-Session, with the `SESSION_TYPE` a feature set. Without one the app stops with a `RuntimeError` |
| 19 | Session cookies | The session cookie follows the request's HTTPS like every other cookie |
| 20 | Operator settings | Applies the deployment's `MAX_CONTENT_LENGTH` and cookie variables again, over any feature's value |
| 21 | Derived keys | A key per purpose, with `SPLENT_DERIVED_KEYS`. See [Signing with a key per purpose](/framework/configuration#keys-per-purpose) |
| 22 | Cookie policy | Warns when a `SameSite=None` cookie may go out without `Secure`, and names every view exempt from CSRF. See [Sharing the session](/framework/configuration#samesite) |
| 23 | Background tasks | Checks `TASKS_MODE`. See [Checking the task mode](#background-tasks) |
| 24 | Scheduled jobs | Checks the jobs the features declare against their commands, and has the serving processes start the scheduler. See [Scheduled jobs](/framework/schedule) |
| 25 | CSRF protection | Binds `CSRFProtect` with the features' exemptions. See [Exempting a view](#csrf-protection) |
| 26 | Health probes | Wraps the whole app in `/healthz`, `/readyz` and `/version`. See [Health probes](#health-probes) |

The order is `_PIPELINE` in `app_factory.py`.

### `create_splent_app()`

| Argument | Default | Effect |
|----------|---------|--------|
| `import_name` | Required | Your product package's `__name__` |
| `config_name` | `None` | The profile. `None` follows `SPLENT_ENV` |
| `strict` | `False` | An incomplete feature is a `FeatureError`. See [strict mode](#strict-mode) |
| `extra_context` | `None` | Variables added to every template |

### Health probe settings

Each is read from the environment first, then from `app.config`.

| Setting | Default | Effect |
|---------|---------|--------|
| `SPLENT_HEALTH_PATH` | `/healthz` | Where the liveness probe answers. `off` turns it off |
| `SPLENT_READY_PATH` | `/readyz` | Where the readiness probe answers. `off` turns it off |
| `SPLENT_READY_TIMEOUT` | `3` | Seconds a readiness probe may take |
| `SPLENT_VERSION_PATH` | `/version` | Where the [product's version](#version) answers. `off` turns it off |

---

## See also

- [Configuration](/framework/configuration), the settings every step reads.
- [Feature loading](/framework/feature-loading), everything step 14 does.
- [Testing the framework](/contributing/testing-the-framework), the fixtures that build the app for tests.
