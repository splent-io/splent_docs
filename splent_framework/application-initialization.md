---
layout: default
title: Application initialization
parent: SPLENT Framework
permalink: /framework/application-initialization
nav_order: 1
---

# Application initialization
{: .no_toc }

Every SPLENT product boots through one function, `create_splent_app()`. It creates the Flask app, runs a fixed pipeline of 21 steps and returns the configured application. The pipeline is `_PIPELINE` in `app_factory.py` and cannot be reordered.
{: .fs-4 .fw-300 }

<figure class="splent-figure">
<svg viewBox="0 0 760 486" role="img" aria-labelledby="ai-fig-title">
  <title id="ai-fig-title">The order in which create_splent_app builds the app</title>
  <defs>
    <marker id="ai-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">BEFORE THE FEATURES</text>

  <rect x="20" y="36" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="40" cy="59" r="11" fill="var(--brand)"/>
  <text x="40" y="63" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">1</text>
  <text x="60" y="55" font-size="12" font-weight="600" fill="var(--fg-strong)">Namespaces</text>
  <text x="60" y="72" font-size="11" fill="var(--fg-muted)">features importable</text>

  <rect x="203" y="36" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="223" cy="59" r="11" fill="var(--brand)"/>
  <text x="223" y="63" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">2</text>
  <text x="243" y="55" font-size="12" font-weight="600" fill="var(--fg-strong)">Configuration</text>
  <text x="243" y="72" font-size="11" fill="var(--fg-muted)">loads config.py</text>

  <rect x="386" y="36" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="406" cy="59" r="11" fill="var(--brand)"/>
  <text x="406" y="63" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">3</text>
  <text x="426" y="55" font-size="12" font-weight="600" fill="var(--fg-strong)">Reverse proxies</text>
  <text x="426" y="72" font-size="11" fill="var(--fg-muted)">ProxyFix if trusted</text>

  <rect x="569" y="36" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="589" cy="59" r="11" fill="var(--brand)"/>
  <text x="589" y="63" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">4</text>
  <text x="609" y="55" font-size="12" font-weight="600" fill="var(--fg-strong)">Security headers</text>
  <text x="609" y="72" font-size="11" fill="var(--fg-muted)">on every response</text>

  <rect x="20" y="92" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="40" cy="115" r="11" fill="var(--brand)"/>
  <text x="40" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">5</text>
  <text x="60" y="111" font-size="12" font-weight="600" fill="var(--fg-strong)">Cookie security</text>
  <text x="60" y="128" font-size="11" fill="var(--fg-muted)">Secure over HTTPS</text>

  <rect x="203" y="92" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="223" cy="115" r="11" fill="var(--brand)"/>
  <text x="223" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">6</text>
  <text x="243" y="111" font-size="12" font-weight="600" fill="var(--fg-strong)">Static cache</text>
  <text x="243" y="128" font-size="11" fill="var(--fg-muted)">versioned asset URLs</text>

  <rect x="386" y="92" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="406" cy="115" r="11" fill="var(--brand)"/>
  <text x="406" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">7</text>
  <text x="426" y="111" font-size="12" font-weight="600" fill="var(--fg-strong)">Database</text>
  <text x="426" y="128" font-size="11" fill="var(--fg-muted)">db and Alembic</text>

  <rect x="569" y="92" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="589" cy="115" r="11" fill="var(--brand)"/>
  <text x="589" y="119" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">8</text>
  <text x="609" y="111" font-size="12" font-weight="600" fill="var(--fg-strong)">Logging</text>
  <text x="609" y="128" font-size="11" fill="var(--fg-muted)">handlers</text>

  <rect x="20" y="148" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="40" cy="171" r="11" fill="var(--brand)"/>
  <text x="40" y="175" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">9</text>
  <text x="60" y="167" font-size="12" font-weight="600" fill="var(--fg-strong)">Error handlers</text>
  <text x="60" y="184" font-size="11" fill="var(--fg-muted)">400 to 500 pages</text>

  <rect x="203" y="148" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="223" cy="171" r="11" fill="var(--brand)"/>
  <text x="223" y="175" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">10</text>
  <text x="243" y="167" font-size="12" font-weight="600" fill="var(--fg-strong)">Locale</text>
  <text x="243" y="184" font-size="11" fill="var(--fg-muted)">Flask-Babel</text>

  <rect x="386" y="148" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="406" cy="171" r="11" fill="var(--brand)"/>
  <text x="406" y="175" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">11</text>
  <text x="426" y="167" font-size="12" font-weight="600" fill="var(--fg-strong)">Jinja context</text>
  <text x="426" y="184" font-size="11" fill="var(--fg-muted)">globals and context</text>

  <rect x="569" y="148" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="589" cy="171" r="11" fill="var(--brand)"/>
  <text x="589" y="175" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">12</text>
  <text x="609" y="167" font-size="12" font-weight="600" fill="var(--fg-strong)">CSRF preparation</text>
  <text x="609" y="184" font-size="11" fill="var(--fg-muted)">exemptions allowed</text>

  <line x1="380" y1="198" x2="380" y2="226" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ai-arrow)"/>
  <text x="394" y="216" font-size="11" fill="var(--fg-muted)">config, db, Babel and Jinja are ready</text>

  <rect x="20" y="230" width="720" height="72" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="50" cy="266" r="14" fill="var(--brand)"/>
  <text x="50" y="270" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">13</text>
  <text x="76" y="260" font-size="15" font-weight="700" fill="var(--fg-strong)">Features</text>
  <text x="76" y="284" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">FeatureManager(app).register_features()</text>
  <text x="450" y="260" font-size="12" fill="var(--fg)">every declared feature, in load order</text>
  <text x="450" y="280" font-size="12" fill="var(--fg-muted)">config, init, blueprints, translations</text>

  <line x1="380" y1="306" x2="380" y2="362" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ai-arrow)"/>
  <text x="394" y="338" font-size="11" fill="var(--fg-muted)">they read what the features set</text>
  <text x="20" y="352" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">AFTER THE FEATURES</text>

  <rect x="20" y="366" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="40" cy="389" r="11" fill="var(--brand)"/>
  <text x="40" y="393" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">14</text>
  <text x="60" y="385" font-size="12" font-weight="600" fill="var(--fg-strong)">Sessions</text>
  <text x="60" y="402" font-size="11" fill="var(--fg-muted)">type from a feature</text>
  <rect x="203" y="366" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="223" cy="389" r="11" fill="var(--brand)"/>
  <text x="223" y="393" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">15</text>
  <text x="243" y="385" font-size="12" font-weight="600" fill="var(--fg-strong)">Session cookies</text>
  <text x="243" y="402" font-size="11" fill="var(--fg-muted)">follow the request</text>
  <rect x="386" y="366" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="406" cy="389" r="11" fill="var(--brand)"/>
  <text x="406" y="393" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">16</text>
  <text x="426" y="385" font-size="12" font-weight="600" fill="var(--fg-strong)">Operator settings</text>
  <text x="426" y="402" font-size="11" fill="var(--fg-muted)">the .env wins</text>
  <rect x="569" y="366" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="589" cy="389" r="11" fill="var(--brand)"/>
  <text x="589" y="393" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">17</text>
  <text x="609" y="385" font-size="12" font-weight="600" fill="var(--fg-strong)">Derived keys</text>
  <text x="609" y="402" font-size="11" fill="var(--fg-muted)">a key per purpose</text>

  <rect x="20" y="422" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="40" cy="445" r="11" fill="var(--brand)"/>
  <text x="40" y="449" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">18</text>
  <text x="60" y="441" font-size="12" font-weight="600" fill="var(--fg-strong)">Cookie policy</text>
  <text x="60" y="458" font-size="11" fill="var(--fg-muted)">SameSite=None warned</text>
  <rect x="203" y="422" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="223" cy="445" r="11" fill="var(--brand)"/>
  <text x="223" y="449" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">19</text>
  <text x="243" y="441" font-size="12" font-weight="600" fill="var(--fg-strong)">Background tasks</text>
  <text x="243" y="458" font-size="11" fill="var(--fg-muted)">TASKS_MODE checked</text>
  <rect x="386" y="422" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="406" cy="445" r="11" fill="var(--brand)"/>
  <text x="406" y="449" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">20</text>
  <text x="426" y="441" font-size="12" font-weight="600" fill="var(--fg-strong)">CSRF protection</text>
  <text x="426" y="458" font-size="11" fill="var(--fg-muted)">binds CSRFProtect</text>
  <rect x="569" y="422" width="171" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="589" cy="445" r="11" fill="var(--brand)"/>
  <text x="589" y="449" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">21</text>
  <text x="609" y="441" font-size="12" font-weight="600" fill="var(--fg-strong)">Health probes</text>
  <text x="609" y="458" font-size="11" fill="var(--fg-muted)">/healthz and /readyz</text>
</svg>
<figcaption>Steps 1 to 12 prepare what a feature uses while it loads. Steps 14 to 21 depend on what the features set, and the probes wrap everything else.</figcaption>
</figure>

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## The product's factory

A product's `src/<product>/__init__.py` is this.

```python
from splent_framework import create_splent_app


def create_app(config_name=None):
    return create_splent_app(__name__, config_name)
```

| Argument | Default | Effect |
|----------|---------|--------|
| `config_name` | `None` | The config profile. `None` follows `SPLENT_ENV`, see [step 2](#2-configuration) |
| `strict` | `False` | Turns an incomplete feature into a `FeatureError`, see [strict mode](#strict-mode) |
| `extra_context` | `None` | Extra variables for every template, merged into the base context `{"SPLENT_APP": ...}` |

Besides the app, features fill a few module-level registries while they load (template hooks, signals, nav items, assets, settings schemas, file access resolvers, search sources). `FeatureManager` clears the nav, asset, settings, file access and search registries first, so a product only sees what its own features registered. A step that raises stops the boot, and the log names the step.

---

## The pipeline

| # | Step | Manager | Must come after |
|---|------|---------|-----------------|
| 1 | Namespaces | `NamespaceManager.init_app` | Nothing, it runs first |
| 2 | Configuration | `ConfigManager.init_app` | Namespaces (the product module is importable) |
| 3 | Reverse proxies | `ProxyManager.init_app` | Config (`SPLENT_TRUSTED_PROXIES`) |
| 4 | Security headers | `SecurityHeadersManager.init_app` | Proxies (HSTS needs to know the request came over HTTPS). Before the features |
| 5 | Cookie security | `CookieSecurityManager.init_app` | Proxies. Before the features |
| 6 | Static cache | `StaticCacheManager.init_app` | Security headers. Before the features |
| 7 | Database | `MigrationManager` | Config (`SQLALCHEMY_*`) |
| 8 | Logging | `LoggingManager` | Config |
| 9 | Error handlers | `ErrorHandlerManager` | Config |
| 10 | Locale | `LocaleManager` | Config (`BABEL_*`) |
| 11 | Jinja context | `JinjaManager` | Nothing strict |
| 12 | CSRF preparation | `CSRFManager.prepare` | Config (`WTF_CSRF_ENABLED`). Before the features |
| 13 | Features | `FeatureManager` | Everything above |
| 14 | Sessions | `SessionManager` | Features (a session feature sets `SESSION_TYPE`) |
| 15 | Session cookies | `CookieSecurityManager.follow_the_request` | Sessions |
| 16 | Operator settings | `apply_operator_settings` | Config and features |
| 17 | Derived keys | `splent_framework.keys.init_app` | Operator settings: `SECRET_KEY` and `SPLENT_DERIVED_KEYS` are final. Before CSRF protection |
| 18 | Cookie policy | `CookieSecurityManager.check_samesite` | Operator settings: the cookies' `SameSite` and `Secure` are final |
| 19 | Background tasks | `TaskManager.init_app` | Operator settings: `TASKS_MODE` is the one the deployment chose |
| 20 | CSRF protection | `CSRFManager` | CSRF preparation, features and sessions |
| 21 | Health probes | `HealthManager.init_app` | Everything: its middleware wraps every other one |

To run custom logic at startup, use a feature's `init_feature(app)`, which runs in step 13.

---

## Before the features

### 1. Namespaces

`NamespaceManager` reads the active product's `pyproject.toml` (`SPLENT_APP`) and puts on `sys.path` the `src/` of each feature declared for the current `SPLENT_ENV`, resolved through the product's `features/` link as the feature loader resolves it.

- It runs before any feature is imported, so a feature can import another declared feature at module level whatever the load order.
- Only declared features become importable, the same set a production image can import. Undeclared working copies and other cached versions stay out.
- Nothing is written to `.splent_cache`. An entry that cannot be resolved on disk (a pip-installed feature in an image) is skipped. Without `SPLENT_APP` or a product `pyproject.toml` (the CLI container), `sys.path` is left alone.
- It then imports the namespace package of each declared org, or `splent_io` when none is declared. One that cannot be imported logs a warning.

### 2. Configuration

`ConfigManager` imports `<SPLENT_APP>.config`, picks the class for the profile and copies its uppercase attributes into `app.config`. An explicit `config_name` (`development`, `testing` or `production`) names the profile. Without one, `SPLENT_ENV` decides, then `FLASK_ENV`.

| `SPLENT_ENV`, else `FLASK_ENV` | Class |
|--------------------------------|-------|
| `prod`, `production` | `ProductionConfig` |
| `test`, `testing` | `TestingConfig` |
| `dev`, `development`, or neither set to one of these values | `DevelopmentConfig` |

A product without `config.py` runs on the framework's `default_config.py`, and [`product:config`](/cli/product/config) shows those keys as `framework default`. A `config.py` that exists but fails to import stops the boot with an error naming the missing module. The same rule applies to `<product>.logging` and `<product>.errors`. The layers and the [production defaults](/framework/configuration#production-defaults) are in [Configuration](/framework/configuration).

### 3. Reverse proxies
{: #reverse-proxies }

`ProxyManager` installs Werkzeug's `ProxyFix` when `SPLENT_TRUSTED_PROXIES` (from `app.config` or the environment) is greater than `0`, the number of proxies in front of the app whose values reach it in the `X-Forwarded` headers. `ProxyFix` takes the value that many places from the right of each header and ignores a header with fewer values, so a number above the real count leaves the app on plain `http` (behind one reverse proxy it is `1`, see [Behind a proxy](/cli/product/deploy#the-trusted-proxies-warning)). With the default `0`, `request.remote_addr` is the peer. Behind a proxy that peer is the proxy, so everything that counts per client sees one visitor, a login throttle included.

| Header | Trusted when |
|--------|--------------|
| `X-Forwarded-For`, `X-Forwarded-Proto`, `X-Forwarded-Host` | `SPLENT_TRUSTED_PROXIES` is above `0`, for that many hops |
| `X-Forwarded-Prefix`, `X-Forwarded-Port` | Also listed in `SPLENT_TRUSTED_PROXY_HEADERS` (`prefix`, `port`, comma separated) |

The last two stay untrusted by default because a proxy that does not set them passes the caller's values through, and those would rewrite every external URL the app builds. Set `SPLENT_TRUSTED_PROXY_HEADERS=prefix` for an app mounted under a path behind a proxy that sets the header.

### 4. Security headers

`SecurityHeadersManager` adds an after-request hook that gives every response these headers.

- `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`, `Referrer-Policy: strict-origin-when-cross-origin`.
- A `Permissions-Policy` that turns off camera, microphone, geolocation, payment and USB.
- `Cache-Control: no-store` with `Vary: Cookie` on the pages of a signed-in user.
- `Strict-Transport-Security` only on a request that arrived over HTTPS, directly or through a trusted proxy.
- A `Content-Security-Policy` only when the product opts in.

The hook never replaces a header a view or a feature already set. Every header has a `SPLENT_*` setting, read from `app.config` first and the environment second, listed in [Security headers](/framework/configuration#security-headers). When a request says `X-Forwarded-Proto: https` but `SPLENT_TRUSTED_PROXIES` is `0`, the app logs once that it does not believe the proxy, builds `http://` links and sends no HSTS.

### 5. Cookie security
{: #cookie-security }

`CookieSecurityManager` adds an after-request hook that marks every cookie `Secure` when the request arrived over HTTPS, directly or through a trusted proxy, and leaves it alone over plain HTTP, where a browser would drop it. That covers Flask-Login's remember-me cookie and any cookie a feature sets. `SPLENT_COOKIE_SECURE=true` marks every cookie whatever the request, and `false` marks none. See [Cookies](/framework/configuration#cookies).

### 6. Static cache

`StaticCacheManager` adds `?v=<mtime>` to every asset URL `url_for` builds, for the `static` route, a blueprint's `static` route and the `<feature>.assets` route of [`BaseBlueprint`](/framework/architecture-layers/blueprints). A response whose `v` matches the file is sent with `Cache-Control: public, max-age=31536000, immutable`. An unversioned or stale URL keeps Flask's default and is revalidated. The asset registry (`get_assets`) does not add a second version. See [Versioned assets](/framework/configuration#versioned-assets).

Steps 4 to 6 come before the features because Flask runs after-request hooks in the reverse order of registration. A feature's hook runs first, so its headers are kept and its cookies are there when the cookie hook looks. The static cache hook runs before the security hook, so a versioned asset already carries its caching when the `no-store` rule looks.

### 7. Database

`MigrationManager` initializes the `db` singleton with `SQLALCHEMY_ENGINE_OPTIONS` (see [Database connections](/framework/configuration#database-connections)), initializes Flask-Migrate and creates the `splent_migrations` table if it is missing. The per-feature version tables are not created here. See [Database](/framework/database).

### 8. Logging

`LoggingManager` calls `configure_logging(app)` from `<product>.logging` when the product defines it. Otherwise it adds a rotating file handler at `ERROR` (to `LOG_FILE`, default `app.log` in the working directory) and, in debug mode, a console handler at `INFO` that replaces Flask's own. Building the app again in one process adds no duplicate handlers.

The rotating handler is not safe for several processes writing one file, such as gunicorn workers. The `logging.py` that `product:create` scaffolds logs to stderr instead, removes Flask's default handler, never adds a handler twice and, only when `LOG_FILE` is set, adds a `WatchedFileHandler` and leaves rotation to logrotate.

### 9. Error handlers

`ErrorHandlerManager` registers handlers for `400`, `401`, `403`, `404`, `413` and `500`. It first looks for `handle_400` to `handle_500` in `<product>.errors`, each called with the app and the error.

```python
# sample_splent_app/src/sample_splent_app/errors.py
from flask import render_template

def handle_500(app, e):
    return render_template("errors/500.html"), 500

def handle_404(app, e):
    return render_template("errors/404.html"), 404
```

A missing handler falls back to a default. For `400`, `401`, `404`, `413` and `500` the default renders `<code>.html` from the product's templates (the framework ships none), or answers the plain error page when that template is missing too.

A feature can register a handler of its own, as a [theme](/framework/theme-system) does for the 404. Its `init_feature` runs after the framework has registered its handlers, so the feature's wins, and the product gets the theme's `errors/404.html` inside the public shell. A 500 page is best left self-contained, since a 500 may mean the database or the theme's context is down, and a product that wants one declares `handle_500` as above. A product shadows either template in its own `templates/`.

#### 403, a screen the account cannot open
{: #forbidden-page }

`role_required` answers 403 in every feature, so the framework gives that status a page. The default takes the first of these.

1. The product's `403.html`.
2. An `errors/403.html` that a feature ships, a theme or a skin for instance.
3. The framework's own page, inside the product's `base_template.html`, so the account keeps its sidebar.

The framework's page shows `403`, "Access denied" and a button back to `/`. It tells a signed-in account "Your account cannot open this screen." and a visitor "Sign in with an account that can open this screen." Its title is `Access denied · <SITE_NAME>` (or the `SPLENT_APP` name), and it asks search engines not to index it. The strings come from the framework's catalog (step 10), so a Spanish product shows "Acceso denegado". Without a `base_template.html`, or when the page cannot be drawn, the answer is the plain 403. `product:create` scaffolds no `403.html`.

#### 413, a request body that is too large
{: #request-body-too-large }

A body over [`MAX_CONTENT_LENGTH`](/framework/configuration#request-size) is refused before any view reads it. A client that sent JSON, or prefers JSON in its `Accept` header (the splent CLI, any API client), gets this.

```json
{"error": "The request body is larger than the 16 MB limit.", "code": "body_too_large"}
```

A browser gets the product's `413.html` when it ships one, otherwise the plain 413.

### 10. Locale

`LocaleManager` initializes Flask-Babel with the locale selector and adds `html_lang`, `current_locale` and `supported_locales` to every template. It registers the framework's own catalog (`splent_framework/translations/`, for the 403 page and the 413 message) before any feature, so a feature that words the same message differently wins in its product. Features register their `translations/` in step 13. See [Internationalization](/framework/i18n).

### 11. Jinja context

`JinjaManager` registers a context processor that merges the base context (`SPLENT_APP` plus `extra_context`) with each feature's `inject_context_vars(app)`, and adds the Jinja globals `get_template_hooks`, `render_template_hooks`, `get_assets`, `localized`, `feature_setting`, `feature_settings`, `param`, `has_endpoint`, `has_role`, `menu`, `menu_sections`, `user_menu`, `user_menu_sections`, `shell` and `csp_nonce`, the `rich_text` filter for stored HTML and the `safe_url` filter for a stored address. See [Template system](/framework/template-system).

### 12. CSRF preparation

`CSRFManager.prepare(app)` creates the product's `CSRFProtect`, unbound, in `app.extensions["splent_csrf"]`. A feature exempts a token-authenticated endpoint from its `init_feature(app)` with `app.extensions["splent_csrf"].exempt(view)`. Exemptions are read on every request, so they apply once step 20 binds the protection. With `WTF_CSRF_ENABLED = False` nothing is created.

---

## 13. Features

`FeatureManager` reads the features for the current `SPLENT_ENV`, orders them by the UVL model with each refiner after its base, validates the refinements and stops with `FeatureError` when two refiners collide. Then, for each feature in order, it finds its copy, imports it and its `routes`, `models`, `hooks` and `signals`, and calls `inject_config(app)`, applies refiner model mixins, calls `init_feature(app)`, registers its blueprints and registers its context processor, translations and CLI commands. [Feature loading](/framework/feature-loading) has every phase.

---

## After the features

### 14. Sessions

`SessionManager` initializes Flask-Session from `SESSION_TYPE`, which the framework does not set. A session feature sets it in its `inject_config`, one that keeps the sessions in Redis or one that keeps them on disk, say. A product with none fails here with a `RuntimeError` that asks for a session feature or a `SESSION_TYPE`.

### 15. Session cookies
{: #session-cookies }

The session cookie is written after every after-request hook, so the hook of step 5 never sees it. This step wraps the `get_cookie_secure` of the session interface the session feature installed, so the session cookie follows the request in the same way. `SPLENT_COOKIE_SECURE=false` keeps it from being `Secure` even when `SESSION_COOKIE_SECURE` says otherwise.

### 16. Operator settings
{: #operator-settings }

Two settings describe the deployment, not the product, so the deployment's environment has the last word. The config classes apply them in step 2, and this step applies them again after every feature's `inject_config`.

| Setting | Applied when |
|---------|--------------|
| `MAX_CONTENT_LENGTH` | The variable is set |
| `SPLENT_COOKIE_SECURE` | In production, when the variable is `true` or `false`. It also sets `SESSION_COOKIE_SECURE`, `REMEMBER_COOKIE_SECURE` and `PREFERRED_URL_SCHEME`. Unset, it stays `auto` and cookies follow the request |
| `SESSION_COOKIE_SAMESITE`, `SESSION_COOKIE_SECURE` | The variable is set. The remember-me cookie follows the session cookie unless its own `REMEMBER_COOKIE_SAMESITE` or `REMEMBER_COOKIE_SECURE` is set. A variable that names one cookie wins over `SPLENT_COOKIE_SECURE` |

Each key it sets is traced with the source `operator environment`, which [`product:config`](/cli/product/config) shows. See [Cookies](/framework/configuration#cookies).

### 17. Derived keys
{: #derived-keys }

With `SPLENT_DERIVED_KEYS` on, `splent_framework.keys.init_app` derives a key for each purpose from `SECRET_KEY` (sessions, CSRF, one-time tokens, signed URLs) and `SECRET_KEY` becomes the sessions' key. It comes once every layer has said what `SECRET_KEY` and the switch are, and before CSRF protection, which signs with its own key. Off, the default, it changes nothing. See [Keys per purpose](/framework/configuration#keys-per-purpose).

### 18. Cookie policy
{: #cookie-policy }

Browsers refuse a `SameSite=None` cookie that is not `Secure`, so a client on another site would never stay signed in, with nothing in the log to say why. Once the operator's settings are in, `CookieSecurityManager.check_samesite` warns at start about the session or remember-me cookie when it is `SameSite=None` and may go out without `Secure`: always under `SPLENT_COOKIE_SECURE=false`, and over plain HTTP under `auto` unless the cookie's own `Secure` is forced.

Under `Lax` a browser leaves the session off a `POST` from another site, so a view exempt from CSRF cannot be posted to as the user from elsewhere. Under `None` it can, so the step also names every view and blueprint exempt from CSRF, and one exempted later is named when it is (`<view> is exempt from CSRF while the session cookie is SameSite=None ...`). With `WTF_CSRF_ENABLED` off outside the tests it warns that a page on any site can post every form as the signed-in user.

### 19. Background tasks
{: #background-tasks }

`TaskManager` reads `TASKS_MODE` once every layer of the config is in, so a typo, an `rq` mode without `rq` installed or without a Redis stops the app at start instead of at the first upload. In `rq` mode it also makes `/readyz` depend on that Redis. The executor itself is made on first use. See [Background tasks](/framework/tasks).

### 20. CSRF protection
{: #csrf-protection }

`CSRFManager` binds the `CSRFProtect` of step 12, with the features' exemptions, for the whole product. It sets `SESSION_COOKIE_SAMESITE` (`Lax`) and `SESSION_COOKIE_HTTPONLY` (`True`) only when they are empty, which matters only for a config class that does not inherit from the framework's `Config`.

From a view module, `splent_framework.managers.csrf_manager.exempt(view)` exempts on the current app, or on the app passed as `app=`. Used as a decorator at import time, it applies to every app created afterwards. `WTF_CSRF_ENABLED = False` (the testing configuration) turns the protection off. [Forms and CSRF](/framework/architecture-layers/blueprints#forms-and-csrf) shows how a form or a `fetch` call sends the token.

### 21. Health probes
{: #health-probes }

`HealthManager` wraps the whole app in a WSGI middleware that answers two probes, `GET` and `HEAD` only.

| Probe | Answers | `200` when |
|-------|---------|------------|
| `/healthz` | Is the process alive | Always, while the process answers |
| `/readyz` | Can it serve | Every readiness check passes within `SPLENT_READY_TIMEOUT` seconds (3 by default) |

The framework registers the `database` check (`SELECT 1`) when the app has one, `sessions` when the session store answers a ping (Redis), and `tasks` in `rq` mode. A feature adds its own service in `init_feature`.

```python
from splent_framework.health import register_readiness_check

register_readiness_check("index", lambda: client.ping(), app)
```

A check is ready when it returns anything but `False` and raises nothing. The checks run in an app context, in a thread of their own, and while a slow one is still running the next probes answer `503` at once instead of piling up threads on the same hung service. The body is `{"status": "ok"}` or `{"status": "unavailable"}` and nothing else: which check failed, and why, goes to the log, and to the [readiness listeners](/framework/audit-and-reports#readiness-listeners).

It is the last step, so a probe runs no feature's `before_request`, opens no session, sets no cookie and is never subject to CSRF, and a feature that redirects every request (a setup wizard, a maintenance page) cannot make the process look dead. The web service's healthcheck and `product:deploy`'s wait ask `/readyz` (see [`product:build`](/cli/product/build)), and so can a feature that [deploys the product](/foundations/continuous-delivery#automatic-deployment).

| Setting | Default | Effect |
|---------|---------|--------|
| `SPLENT_HEALTH_PATH` | `/healthz` | Where the liveness probe answers. `off` turns it off |
| `SPLENT_READY_PATH` | `/readyz` | Where the readiness probe answers. `off` turns it off |
| `SPLENT_READY_TIMEOUT` | `3` | Seconds a readiness probe may take |

Each is read from the environment first and the product's config second.

---

## Strict mode

`create_splent_app()` loads features with `strict=False`.

| Situation | `strict=False` | `strict=True` |
|-----------|----------------|---------------|
| A feature without `config.py`, `init_feature(app)` or a Blueprint | Loads, with a warning for the missing Blueprint | `FeatureError` |
| A missing `routes`, `models`, `hooks` or `signals` submodule | Skipped | Skipped |
| A submodule that exists but fails to import | `FeatureError` | `FeatureError` |

Strict mode is useful in CI or when debugging feature loading.

```python
def create_app(config_name=None):
    return create_splent_app(__name__, config_name, strict=True)
```

## Testing mode

Tests call the factory with `"testing"`, which loads `TestingConfig`. It sets `TESTING = True` and `WTF_CSRF_ENABLED = False` and uses the database `MARIADB_TEST_DATABASE`. The session backend still comes from the product's session feature. The framework's pytest fixtures do this for you, see [Testing the Framework](/contributing/testing-the-framework).

```python
app = create_app("testing")
```
