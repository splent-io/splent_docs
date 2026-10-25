---
layout: default
title: Configuration
parent: SPLENT Framework
permalink: /framework/configuration
nav_order: 2
---

# Configuration
{: .no_toc }

A product's `app.config` is built in four layers, and a stronger layer wins whatever order the code runs in: the framework's defaults, then the features, then the product, then the environment. The framework records which layer set every key, and [`product:config`](/cli/product/config) shows it.
{: .fs-4 .fw-300 }

<figure class="splent-figure">
<svg viewBox="0 0 760 300" role="img" aria-labelledby="cf-fig-title">
  <title id="cf-fig-title">How the configuration layers override each other</title>
  <defs>
    <marker id="cf-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">A STRONGER LAYER WINS, WHATEVER RUNS FIRST</text>

  <rect x="20" y="36" width="165" height="136" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="44" cy="62" r="11" fill="var(--brand)"/>
  <text x="44" y="66" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">1</text>
  <text x="64" y="67" font-size="13" font-weight="600" fill="var(--fg-strong)">Framework</text>
  <text x="36" y="96" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">default_config.py</text>
  <text x="36" y="118" font-size="11" fill="var(--fg-muted)">config classes with</text>
  <text x="36" y="134" font-size="11" fill="var(--fg-muted)">production defaults</text>
  <text x="36" y="160" font-size="11" fill="var(--fg)">factory step 2</text>

  <line x1="187" y1="104" x2="203" y2="104" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cf-arrow)"/>

  <rect x="205" y="36" width="165" height="136" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="229" cy="62" r="11" fill="var(--brand)"/>
  <text x="229" y="66" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">2</text>
  <text x="249" y="67" font-size="13" font-weight="600" fill="var(--fg-strong)">Features</text>
  <text x="221" y="96" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">inject_config(app)</text>
  <text x="221" y="118" font-size="11" fill="var(--fg-muted)">one feature after</text>
  <text x="221" y="134" font-size="11" fill="var(--fg-muted)">another, in load order</text>
  <text x="221" y="160" font-size="11" fill="var(--fg)">factory step 13</text>

  <line x1="372" y1="104" x2="388" y2="104" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cf-arrow)"/>

  <rect x="390" y="36" width="165" height="136" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="414" cy="62" r="11" fill="var(--brand)"/>
  <text x="414" y="66" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">3</text>
  <text x="434" y="67" font-size="13" font-weight="600" fill="var(--fg-strong)">Product</text>
  <text x="406" y="96" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">config.py</text>
  <text x="406" y="118" font-size="11" fill="var(--fg-muted)">the keys its classes</text>
  <text x="406" y="134" font-size="11" fill="var(--fg-muted)">set themselves</text>
  <text x="406" y="160" font-size="11" fill="var(--fg)">factory step 2</text>

  <line x1="557" y1="104" x2="573" y2="104" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cf-arrow)"/>

  <rect x="575" y="36" width="165" height="136" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <circle cx="599" cy="62" r="11" fill="var(--brand)"/>
  <text x="599" y="66" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">4</text>
  <text x="619" y="67" font-size="13" font-weight="600" fill="var(--fg-strong)">Environment</text>
  <text x="591" y="96" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">the .env</text>
  <text x="591" y="118" font-size="11" fill="var(--fg-muted)">a variable named</text>
  <text x="591" y="134" font-size="11" fill="var(--fg-muted)">like the key</text>
  <text x="591" y="160" font-size="11" fill="var(--fg)">operator settings, step 16</text>

  <path d="M 102 172 v 14 H 657 v -14 M 287 172 v 14 M 472 172 v 14" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <line x1="380" y1="186" x2="380" y2="212" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cf-arrow)"/>

  <rect x="20" y="216" width="720" height="66" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="40" y="246" font-size="15" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">app.config</text>
  <text x="40" y="268" font-size="11" fill="var(--fg-muted)">what the running app reads</text>
  <text x="300" y="246" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">app.extensions["splent_config_trace"]</text>
  <text x="300" y="268" font-size="11" fill="var(--fg-muted)">the value and source of every key, shown by product:config</text>
</svg>
<figcaption>The features load after the product's config, but a feature's default never replaces a value the product chose. Only the environment beats the product, and the trace records which layer set each key and what it overruled.</figcaption>
</figure>

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Configuration hierarchy

Weakest first.

| Strength | Layer | Source | Example keys |
|----------|-------|--------|--------------|
| 1 | Framework defaults | `splent_framework.configuration.default_config` | `SECRET_KEY`, `SQLALCHEMY_ENGINE_OPTIONS` |
| 2 | Feature config | `inject_config(app)` in each feature's `config.py`, with the default the feature chose | `REDIS_URL`, `MAIL_HOST`, `SESSION_TYPE` |
| 3 | Product config | The keys the classes of `<product>/src/<product>/config.py` set themselves, not the ones they inherit | A test database, a larger upload limit |
| 4 | Environment | A variable named like the key, which is where a feature's and the product's `[tool.splent.config]` and the deployment's `.env` land, and the operator settings | `MAX_CONTENT_LENGTH`, `SPLENT_COOKIE_SECURE`, `SESSION_COOKIE_SAMESITE` |

A stronger layer wins whatever order the code runs in, and within one layer the later writer wins. `ConfigManager` loads the product's config class, which inherits from the framework's, or the framework's own when the product has no `config.py`. It tells the keys the product's classes set themselves from the ones they inherit: the first are traced as `product (<SPLENT_APP>)`, the others as `framework default`.

The features load after it, in load order, and every key a feature adds or changes is traced as `feature (<package>)`. A feature's value counts as the environment when a variable named like the key is set and not blank, since that is what its `inject_config` read. A feature value weaker than what is there is undone, so a feature's default never replaces what the product chose in its `config.py`, and the trace says `kept`, with the value it overruled. A feature that changes what another feature set is traced as `overwritten`. The environment winning over the product is accepted, and marked as drift. The operator settings, the few that describe the deployment, are applied again after the features load ([operator settings](/framework/application-initialization#operator-settings)) and traced as `operator environment`. Up to framework 1.20 the features simply ran after the product, so their defaults replaced the product's values.

{: .note }
> In development [`product:env --merge`](/cli/product/env) writes every feature's declared default into the product's `.env`, so there the environment wins over `config.py` for any key a feature declares. A product decides a feature's key in its own `[tool.splent.config]`, which that merge puts above the feature's, and keeps `config.py` for the keys no feature reads from the environment. A key the feature declares in [`[tool.splent.config_schema]`](/foundations/feature-settings#typed-parameters) is resolved by the framework, which knows its default, so an environment value that only carries the merged default does not beat `config.py`.

---

## Framework defaults

**File**. `splent_framework/src/splent_framework/configuration/default_config.py`

```python
class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev_test_key_...")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    TEMPLATES_AUTO_RELOAD = True
    UPLOAD_FOLDER = "uploads"

    SPLENT_DERIVED_KEYS = False

    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True, "pool_recycle": 3600}
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
    SPLENT_COOKIE_SECURE = "auto"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    REMEMBER_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_SAMESITE = "Lax"

    TASKS_MODE = ""                                       # thread, sync under testing
    TASKS_THREAD_WORKERS = 2
    TASKS_DEFAULT_TIMEOUT = 180
    TASKS_REDIS_URL = ""
    TASKS_QUEUE = ""
    TASKS_RUN_TTL = 86400

    TIMEZONE = "Europe/Madrid"
    BABEL_DEFAULT_LOCALE = "en"
    BABEL_SUPPORTED_LOCALES = None
    BABEL_NEGOTIATE_FROM_HEADER = False

    def __init__(self):
        # A variable of the same name wins over the class attribute, the
        # product's when its config.py sets one.
        self.TIMEZONE = (os.getenv("TIMEZONE") or "").strip() or self.TIMEZONE
        self.SQLALCHEMY_ENGINE_OPTIONS = dict(self.SQLALCHEMY_ENGINE_OPTIONS or {})
        for key, value in operator_settings(production=False).items():
            setattr(self, key, value)                     # MAX_CONTENT_LENGTH, the cookies
        self.BABEL_DEFAULT_LOCALE = ...                   # the variable, else the class attribute
        self.BABEL_SUPPORTED_LOCALES = _locales(...)      # BABEL_SUPPORTED_LOCALES
        self.BABEL_NEGOTIATE_FROM_HEADER = ...            # BABEL_NEGOTIATE_FROM_HEADER
        for key in TASK_SETTINGS:                         # TASKS_MODE and the rest
            ...                                           # the variable, when set
        self.SPLENT_DERIVED_KEYS = env_flag("SPLENT_DERIVED_KEYS", ...)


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

- **`SECRET_KEY`** has a development value in dev and test. `ProductionConfig` refuses to start when it is unset, blank, the `<SET>` placeholder of the example env files or the development key, and logs a warning when it is shorter than 32 characters. Generate one with `python -c "import secrets; print(secrets.token_urlsafe(48))"`.
- **`TIMEZONE`, the `BABEL_` locales and the `TASKS_` settings** are class attributes a product's `config.py` sets like any other key, and a variable of the same name in the environment wins over both. Before framework 1.21 the framework's own default replaced a product's choice of timezone or languages.
- **`SPLENT_DERIVED_KEYS`** is off. On, each purpose signs with a key of its own derived from `SECRET_KEY`, and `SECRET_KEY` itself signs nothing (see [Keys per purpose](#keys-per-purpose)).
- **`SESSION_TYPE`** is not set. The feature that keeps the sessions sets it in its `inject_config`. Without one, `SessionManager` stops the app and says what is missing, not which feature to add.
  ```
  RuntimeError: SESSION_TYPE is not set, so there is nowhere to keep sessions. Add a feature that keeps them to the product (one whose inject_config sets SESSION_TYPE), or set SESSION_TYPE in the product's config.
  ```
- **Database URIs** are built when the class is instantiated, from `MARIADB_USER`, `MARIADB_PASSWORD`, `MARIADB_HOSTNAME`, `MARIADB_PORT` (`3306` when unset or blank) and `MARIADB_DATABASE`. The user and password are percent-encoded, so a password may contain `@ / # : ? %`. A `MARIADB_PORT` that is not a port number raises `ValueError` when the class is instantiated.
- **`SQLALCHEMY_ENGINE_OPTIONS`** is copied per instance, so a product or feature that edits it in place changes only its own app.

---

## Keys per purpose

A product signs its sessions, its CSRF tokens, the one-time tokens its links carry and its signed URLs. With `SECRET_KEY` signing all of them, a key that leaks through one forges every other, and rotating it for one reason ends them all. With `SPLENT_DERIVED_KEYS` on, `splent_framework.keys` derives a key per purpose from `SECRET_KEY` with HKDF-SHA256 (RFC 5869), in step 17 of the [pipeline](/framework/application-initialization), once every layer of the configuration is in.

| Purpose | Signs | Where it goes |
|---|---|---|
| `sessions` | Flask's session cookie, Flask-Session's signer, Flask-Login's remember-me cookie, and whatever reads `SECRET_KEY` directly | `app.config["SECRET_KEY"]` |
| `csrf` | Flask-WTF's CSRF tokens | `WTF_CSRF_SECRET_KEY`, unless the product set one |
| `tokens` | The one-time tokens of a link (a confirmation, a sign-up link) | `purpose_key(TOKENS)` |
| `signed_urls` | URLs that open something for a while | `purpose_key(SIGNED_URLS)` |

A feature may name a purpose of its own, small letters, digits, `.`, `_` and `-` (`notes.share`). `serializer(purpose, salt)` gives an itsdangerous `URLSafeTimedSerializer` with the purpose's key.

```python
from splent_framework.keys import TOKENS, serializer

token = serializer(TOKENS, "invite-link").dumps({"email": address})
data = serializer(TOKENS, "invite-link").loads(token, max_age=3600)
```

**The switch.** `SPLENT_DERIVED_KEYS` is off by default: `SECRET_KEY` stays what the environment says and signs everything, as before, and `purpose_key` answers `SECRET_KEY` for every purpose, so a feature can ask for its purpose's key now and sign exactly as it did. A product turns it on with `SPLENT_DERIVED_KEYS = true` in its `[tool.splent.config]` or its `config.py`; the deployment's `.env` wins over both. Turning it on is a rotation for everything signed before: every session and remember-me cookie ends, and every link signed with `SECRET_KEY` opens nothing. Do it when keys rotate anyway, at a migration or a new deployment, or accept that everyone signs in again. `SECRET_KEY` stays the one secret to keep and to rotate; the derived keys are never stored, and rotating `SECRET_KEY` rotates all of them. Without a `SECRET_KEY` the app refuses to start with the switch on. Came in splent_framework 1.26.0.

## Production defaults

A product built with `create_splent_app` gets these with no code. The product changes them in its `config.py`, the deployment in its `.env`, as each subsection says. The scaffolded `docker/.env.prod.example`, and the `deploy/.env.example` and `deploy/.env` that [`product:build`](/cli/product/build) and [`product:deploy`](/cli/product/deploy) write, list the ones an operator is most likely to touch, commented out with their explanation.

### Database connections

```python
SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True, "pool_recycle": 3600}
```

MariaDB closes a connection idle for `wait_timeout` seconds (eight hours by default) and forgets every connection when it restarts. `pool_pre_ping` tests a connection when it leaves the pool and replaces a dead one, so the first request after a restart or a quiet night does not fail. `pool_recycle` retires a connection after an hour, well before the server drops it. To change one option and keep the others, spread the default.

```python
class ProductionConfig(BaseProd):
    SQLALCHEMY_ENGINE_OPTIONS = {**BaseProd.SQLALCHEMY_ENGINE_OPTIONS, "pool_size": 20}
```

### Request size

`MAX_CONTENT_LENGTH` is the largest request body the app reads, 16 MB by default. Werkzeug refuses anything bigger with 413 before a view sees it, and the [413 handler](/framework/application-initialization#request-body-too-large) answers JSON to an API client and the product's `413.html` (or the plain page) to a browser.

| Who | How |
|-----|-----|
| The product | `MAX_CONTENT_LENGTH` in its `config.py` |
| The deployment | The `MAX_CONTENT_LENGTH` variable, which wins over the product and any feature. Bytes or a size with `K`, `M` or `G` (`16777216`, `16M`, `64MB`). `0`, `none` or `unlimited` removes the limit. An unreadable value stops the app at start |

### Cookies

The session cookie and Flask-Login's remember-me cookie are `HttpOnly` in every config, and `SameSite=Lax` unless the deployment says otherwise (see [SameSite](#samesite)). Every cookie the app sets is `Secure` when the request arrived over HTTPS, directly or through a [trusted proxy](/framework/application-initialization#reverse-proxies), and not over plain HTTP, where a browser would drop it. That is `auto`, the default, so the same image works on `localhost` and behind TLS.

| `SPLENT_COOKIE_SECURE` | Cookies | Links built outside a request |
|------------------------|---------|-------------------------------|
| unset (`auto`) | `Secure` when the request arrived over HTTPS | `https` in production |
| `true` | always `Secure` | `https` |
| `false` | never `Secure` | `http` |

A link built outside a request is one in a mail a CLI command sends, for example. Inside a request a link takes the scheme the request arrived on. In the `.env` the variable is read only in production, only `true` and `false` count (anything else is ignored with a warning), and it wins over the product and any feature. A product can also set `SPLENT_COOKIE_SECURE = True` in its `config.py`.

Behind a proxy, set `SPLENT_TRUSTED_PROXIES=1`. Without it the app does not believe the `https` the proxy reports, so cookies are not `Secure`, links start with `http://`, HSTS is never sent, and anything that counts per address, a login throttle say, counts every visitor as the proxy's one address.

The [cookie security step](/framework/application-initialization#cookie-security) marks the cookies of each response, and the [session cookies step](/framework/application-initialization#session-cookies) makes the session cookie, written after every other hook, follow the request too.

#### SameSite
{: #samesite }

`Lax` keeps both cookies off a cross-site `POST`, which is right for a product whose pages are its only client. A client on another site that signs in with the cookie, such as an IDE that asks the hub whether its user is signed in, needs `None`. These are operator settings: read from the environment, they win over the product's `config.py` and over any feature.

| Variable | Default | What it does |
|----------|---------|--------------|
| `SESSION_COOKIE_SAMESITE` | `Lax` | `Lax`, `Strict` or `None`, in any case. Anything else stops the app at start, since a typo that kept `Lax` would leave the cross-site client signed out with nothing in the log |
| `SESSION_COOKIE_SECURE` | unset | `true` marks the session cookie `Secure` on every request, even under `auto`. `SPLENT_COOKIE_SECURE=false` still wins for the session cookie |
| `REMEMBER_COOKIE_SAMESITE`, `REMEMBER_COOKIE_SECURE` | the session cookie's | The remember-me cookie follows the session cookie unless its own variable is set |

Browsers refuse a `SameSite=None` cookie without `Secure`, so the [cookie policy step](/framework/application-initialization#cookie-policy) warns at start when one may go out without it. `None` also lets any site post with the user's session, so every view exempt from CSRF that accepts the session needs a defence of its own first (a token the page cannot read, an `Origin` check). The same step names each of them in the log, at start and when a feature exempts one later.

### Security headers

Every response carries these headers unless a view or a feature already set them. Each setting is read from the product's `config.py` first and the environment second.

| Variable | Default | What it does |
|----------|---------|--------------|
| `SPLENT_SECURITY_HEADERS` | `true` | `false` sends none of the policy below, for a proxy that already does. |
| (none) | always | `X-Content-Type-Options: nosniff`. A file is what its `Content-Type` says. |
| `SPLENT_FRAME_OPTIONS` | `SAMEORIGIN` | The product's pages may frame each other (an admin preview), no other site may. `DENY` forbids it, `off` sends nothing. |
| `SPLENT_REFERRER_POLICY` | `strict-origin-when-cross-origin` | Another site learns which site a visitor came from, not which page. Any Referrer-Policy value. |
| `SPLENT_PERMISSIONS_POLICY` | `camera=(), microphone=(), geolocation=(), payment=(), usb=()` | The whole Permissions-Policy value. An embedded map loses its location button and still works. Allow one, for example `geolocation=(self "https://www.google.com")`. |
| `SPLENT_NO_STORE_SIGNED_IN` | `true` | `Cache-Control: no-store` and `Vary: Cookie` on every page for a signed-in user. Assets are left alone, and so is a response whose view chose its own caching. |
| `SPLENT_HSTS_MAX_AGE` | `31536000` (a year) | `Strict-Transport-Security`, sent only over HTTPS, directly or through a trusted proxy. `0` turns it off. |
| `SPLENT_HSTS_INCLUDE_SUBDOMAINS`, `SPLENT_HSTS_PRELOAD` | `false` | The optional HSTS directives, off because they bind every host of the domain. `preload` is sent only together with `includeSubDomains`, as the preload lists require. |
| `SPLENT_CONTENT_SECURITY_POLICY` | none | A Content-Security-Policy to send. Opt in, since templates with inline scripts and styles break under a strict policy. |
| `SPLENT_CSP_REPORT_ONLY` | `false` | Sends that policy as `Content-Security-Policy-Report-Only`, which reports what would break without breaking it. Try a policy this way first. |
| `SPLENT_CSP` | `auto` | Without a policy written above, every HTML page gets one composed from the features it drew, report-only. `auto` turns it on when the product has a `[tool.splent.csp]` table, `report-only` turns it on anyway, `off` sends nothing. See [Content-Security-Policy per page](#content-security-policy-per-page). |

### Content-Security-Policy per page
{: #content-security-policy-per-page }

One policy for the whole app either forbids what a single page needs, such as the WebAssembly of an in-browser runtime or the host a model is downloaded from, or allows it on every page. So the policy is composed per response: a base, the same for every page, plus what each feature drawn in that response asks for, and only what the product approved.

```
default-src 'self'; script-src 'self' 'nonce-<n>'; style-src 'self' 'nonce-<n>';
style-src-attr 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self';
connect-src 'self'; worker-src 'self'; object-src 'none'; base-uri 'self';
form-action 'self'; frame-ancestors 'self'
```

`<n>` is the request's [nonce](/framework/menus-and-shells#the-csp-nonce), which `feature_script`, `feature_style`, `render_assets` and any tag a template owns carry. `style-src-attr 'unsafe-inline'` stays while templates still write `style=` attributes.

A feature asks in `splent.csp` of its `frontend/package.json`, which its build carries into its manifest (see [`feature:compile`](/cli/feature/compile#a-feature-with-frontend)):

```json
"csp": { "script-src": ["'wasm-unsafe-eval'"], "connect-src": ["https://models.example.org"] }
```

The product approves, in its `pyproject.toml`, one line per directive:

```toml
[tool.splent.csp]
sandbox = ["script-src 'wasm-unsafe-eval'", "connect-src https://models.example.org"]
```

- **Only what both say.** A source a feature asks for and the product does not approve is not added, and neither is one the product approves and the feature does not ask for. [`product:validate`](/cli/product/validate#phase-7-frontend) says which.
- **Never.** `'unsafe-inline'`, `'unsafe-eval'`, `'unsafe-hashes'`, `*`, any `http:` source, and `data:` or `blob:` in `script-src`, whoever asks. A table that approves one stops the boot with the reason, and so does a malformed one.
- **Only where it is drawn.** The features of a response are the view's own and those that `feature_script`, `feature_style`, the asset registry and the template hooks drew in it: a hook draws one feature's markup in another's page, and its sources go with it. A directive the base leaves out, such as `frame-src`, starts from `default-src`.

The policy goes out as `Content-Security-Policy-Report-Only` on every HTML page, which reports what would break without breaking anything. Enforcing it comes in a later version. A view that sets a policy of its own keeps it, and so does a product that writes one in `SPLENT_CONTENT_SECURITY_POLICY`.

### Versioned assets

Every asset URL the app builds carries `?v=<mtime>`, the modification time of the file. A response whose version matches the file is sent with `Cache-Control: public, max-age=31536000, immutable`. Any other URL is revalidated on every request.

| Variable | Default | What it does |
|----------|---------|--------------|
| `SPLENT_ASSET_MAX_AGE` | `31536000` (a year) | Seconds a versioned asset may be cached. `0` turns the long caching off. |
| `SPLENT_ASSET_VERSIONING` | `true` | `false` stops adding `?v=` to the URLs `url_for` builds. The asset registry still versions what it renders. |

The asset route never serves what only exists to build the assets (source maps, bundler and package manifests, dotfiles, `node_modules/`). See [Asset routes](/framework/architecture-layers/blueprints#asset-routes).

---

## Product configuration

**File**. `<product>/src/<product>/config.py`

The scaffold extends the framework's classes and overrides nothing. `ConfigManager` imports this module and picks the class for the profile ([step 2](/framework/application-initialization#2-configuration)).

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

Override only what differs from the defaults.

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
            f"{os.getenv('MARIADB_HOSTNAME', 'localhost')}:"
            f"{os.getenv('MARIADB_PORT') or 3306}/"
            f"{os.getenv('MARIADB_TEST_DATABASE', 'my_product_test_db')}"
        )


class ProductionConfig(BaseProd):
    # The product's features take uploads of up to 64 MB
    MAX_CONTENT_LENGTH = 64 * 1024 * 1024
```

Quote the user and password with `quote(..., safe="")`, not `quote_plus`, which SQLAlchemy reads back with a literal `+` for each space. Unquoted, a password with `@`, `/`, `#`, `:` or `?` moves part of itself into the host name. Do not import `_build_db_uri`, which is internal.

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
    SESSION_TYPE = "cachelib"       # should come from a session feature
```

---

## Feature configuration

**File**. `<feature>/src/<namespace>/<feature>/config.py`

A feature sets configuration in `inject_config(app)`, which runs after the product config. It adds keys and fills in its defaults, but a value the product's `config.py` chose stays, unless the feature read its value from the environment (see [Configuration hierarchy](#configuration-hierarchy)).

```python
import os

def inject_config(app):
    app.config.update({
        "KEY": os.getenv("KEY", "default"),
    })
```

### Rules

1. **Read from environment variables**, with `os.getenv()` and a working default. Never hardcode secrets or host-specific values.
2. **Read what another feature set with `app.config.get()`.** That is how `sessions_in_cache` below reads `REDIS_SESSION_URL` from `cache`, and refuses to start without it rather than guess a default.
3. **Among features, load order is override order.** If the UVL says `sessions_in_cache` requires `cache`, cache's `inject_config` runs first. `app.config.update()` overwrites what an earlier feature set, `setdefault()` only fills gaps. Neither replaces what the product's `config.py` chose, which the framework puts back.
4. **Leave `SESSION_TYPE` to a session feature**, never the product config.

A key the feature declares in [`[tool.splent.config_schema]`](/foundations/feature-settings#typed-parameters) is resolved by the framework right after `inject_config`, whatever `inject_config` wrote for it: the default, then a value another feature set first, then the product's `[tool.splent.config]` or `config.py`, then the environment, typed and checked. A value of the wrong type stops the start, and the environment overriding a `derivation` key is traced as drift. Read it with `param("feature", "KEY")`, or from `app.config` as before.

A feature that calls `os.getenv()` in its services or routes and has no `config.py` gives the framework nothing to trace. [`feature:inject-config`](/cli/feature/inject-config) scans those calls and generates the `config.py`.

```bash
splent feature:inject-config splent_feature_notes
```

### Examples

| Feature | What its `inject_config` sets |
|---------|-------------------------------|
| `splent_feature_cache` | `REDIS_URL` with `REDIS_PASSWORD` in it, and a URL per use on a logical database of its own: `REDIS_SESSION_URL` (0), `REDIS_TASKS_URL` (1) and `REDIS_CACHE_URL` (2). The [task queue](/framework/tasks) takes `REDIS_TASKS_URL` when `TASKS_REDIS_URL` is empty |
| `splent_feature_sessions_in_cache` | `SESSION_TYPE` `redis`, the Redis client of `REDIS_SESSION_URL`, and a per-product key prefix and cookie name |
| `splent_feature_mailer` | The SMTP settings, with `setdefault`, so the product or its `.env` wins, typed by its schema |

`splent_feature_sessions_in_cache` gives each product its own key prefix and session cookie name, because two products on the same host (localhost on two ports) share cookies and would overwrite each other's sessions in one Redis. Any session backend should do the same.

```python
import os
import redis


def session_url(config) -> str:
    """Where the sessions live, as splent_feature_cache states it."""
    url = config.get("REDIS_SESSION_URL") or config.get("REDIS_URL")
    if not url:
        raise RuntimeError(
            "No REDIS_SESSION_URL or REDIS_URL in the app's configuration. "
            "splent_feature_sessions_in_cache keeps sessions in the Redis that "
            "splent_feature_cache configures, so add that feature to the "
            "product."
        )
    return url


def inject_config(app):
    # Isolate sessions per product. Two products served from the same host
    # (e.g. localhost on different ports) share cookies, and a shared Redis
    # store would otherwise mix their sessions. A per-product key prefix and
    # cookie name keep them fully separate.
    product = os.getenv("SPLENT_APP") or app.import_name.split(".")[0]

    app.config.update(
        {
            "SESSION_TYPE": "redis",
            "SESSION_PERMANENT": False,
            "SESSION_REDIS": redis.from_url(session_url(app.config)),
            "SESSION_KEY_PREFIX": f"{product}:",
            "SESSION_COOKIE_NAME": f"{product}_session",
        }
    )
```

`product:config` hides `SESSION_COOKIE_NAME` with Flask's other internal keys. Pass `--all` to see it.

A session feature that keeps the sessions as files suits a product whose workers all run on one host. Every page with a form puts a CSRF token in the session, so every anonymous visit leaves a file, and a session lifetime for visitors shorter than `WTF_CSRF_TIME_LIMIT` (an hour by default) makes a slow visitor's form fail with "The CSRF session token is missing". Under `/tmp` the files live in the container, so every deploy signs everybody out. In production keep them on a named volume that every worker sees.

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

Workers on more than one host need a session store they all reach, such as Redis.

`splent_feature_mailer` fills gaps with `setdefault`, and its defaults target a mail catcher in development (`localhost`, port `1025`, no TLS, no credentials), so development works with no setting. For a real SMTP server, the deployment's `.env` sets `MAIL_HOST`, `MAIL_PORT`, `MAIL_USE_TLS`, `MAIL_USERNAME`, `MAIL_PASSWORD` and `MAIL_FROM`. Each key also has its type in the feature's `[tool.splent.config_schema]`, which the framework resolves right after `inject_config`, so a port that is not a number stops the start, naming the key.

```python
def inject_config(app):
    # setdefault: respect anything the product/.env already set; only fill gaps.
    app.config.setdefault("MAIL_HOST", os.getenv("MAIL_HOST", "localhost"))
    app.config.setdefault("MAIL_PORT", int(os.getenv("MAIL_PORT", "1025")))
    app.config.setdefault("MAIL_USE_TLS", _flag(os.getenv("MAIL_USE_TLS"), False))
    app.config.setdefault("MAIL_USERNAME", os.getenv("MAIL_USERNAME", ""))
    app.config.setdefault("MAIL_PASSWORD", os.getenv("MAIL_PASSWORD", ""))
    app.config.setdefault("MAIL_FROM", os.getenv("MAIL_FROM", "no-reply@localhost"))
    ...
```

---

## Inspecting the resolved configuration

```bash
splent product:config
```

Each key shows its value and the layer that set it. Flask's own keys (including `SECRET_KEY` and the `SESSION_COOKIE_*` family) are hidden unless you pass `--all`.

```
  my_first_app  [dev]  4 feature(s) injecting config

  KEY                      VALUE                                SOURCE
  ─────────────────────────────────────────────────────────────────────────────────────────
  MAIL_HOST                'localhost'                          feature (splent_feature_mailer)
  REDIS_URL                'redis://splent_feature_cache:6379'  feature (splent_feature_cache)
  SESSION_TYPE             'redis'                              feature (splent_feature_sessions_in_cache)
  SQLALCHEMY_DATABASE_URI  'mysql+pymysql://…'                  framework default
  TIMEZONE                 'Europe/Madrid'                      framework default
```

A key the `.env` fixed shows `operator environment`. A feature that overwrites a key another feature set gets a warning, and the environment overriding what the product chose is listed under `Drift` (see [`product:config`](/cli/product/config#drift)).

```
  ⚠  Overwritten keys:
     <KEY>: <old value> (<the feature that set it>) → <new value> (feature (<the feature that changed it>))
```

```bash
splent product:config --all                 # Include Flask's internal keys
splent product:config --feature cache       # Only keys set by cache-related features
splent product:config --key session         # Only keys containing "session"
```

[`check:env`](/cli/check/env) validates the workspace environment (`.env`, `SPLENT_APP`, tool versions, credentials), and [`product:validate`](/cli/product/validate) the whole product.

---

## The product's version
{: #the-products-version }

`get_app_version()`, in `splent_framework.configuration.configuration`, is the version a feature shows or reports for the running product (in a footer, in the release an error report names).

1. The first line of `WORKING_DIR/.version`, when the file is there, so a deployment can stamp its own tag.
2. Otherwise the version of the product's package (`SPLENT_APP`). For an editable install, the product in development, it is the `[project].version` its checkout's `pyproject.toml` declares, found through the `direct_url.json` pip writes for it (framework 1.29 and later). pip records an editable install's version once, so up to 1.28 a product showed the version of the day its container was built. Every installed copy of that name is asked, since setuptools also leaves an egg-info in the checkout's `src/`, ahead of pip's record on the path.
3. `unknown` without either.

---

## Environment variables

The variables the framework reads. [Env files](/foundations/sources-of-truth/env-files) explains where each one is set. The `.env` is generated and git-ignored, so never commit credentials.

| Variable | Default | Used by |
|----------|---------|---------|
| `SPLENT_APP` | (none, required) | `ConfigManager` (imports `<SPLENT_APP>.config`) and `FeatureManager` (refuses to load features without it) |
| `SPLENT_ENV` | (none) | The config class when `create_app()` gets no name (see [step 2](/framework/application-initialization#2-configuration)), and the feature list (`features_dev` or `features_prod`, the long spellings counting as the short ones). `FLASK_ENV` only picks the config class. Not in the workspace `.env`. `product:env --merge` injects it in dev, `product:build` and `product:deploy` in prod, and `product:containers` reads it from the running web container |
| `SECRET_KEY` | dev fallback | `Config` |
| `MARIADB_USER`, `MARIADB_PASSWORD`, `MARIADB_HOSTNAME` | `default_user`, `default_password`, `localhost` | Database URI |
| `MARIADB_PORT` | `3306` | Database URI of every config class, the test one too. Blank is the default, and anything but a port number raises `ValueError` |
| `MARIADB_DATABASE` | `default_db` | Dev and prod database name |
| `MARIADB_TEST_DATABASE` | `default_test_db` | Test database name |
| `TIMEZONE` | `Europe/Madrid` | `Config` |
| `BABEL_DEFAULT_LOCALE`, `BABEL_SUPPORTED_LOCALES`, `BABEL_NEGOTIATE_FROM_HEADER` | `en`, the default locale, off | `Config` and `LocaleManager`, see [i18n](/framework/i18n#product-configuration) |
| `SPLENT_TRUSTED_PROXIES` | `0` | `ProxyManager`, the number of reverse proxies in front of the app |
| `SPLENT_TRUSTED_PROXY_HEADERS` | (none) | `ProxyManager`. `prefix` and `port`, comma separated, trust `X-Forwarded-Prefix` and `X-Forwarded-Port`. Read only when `SPLENT_TRUSTED_PROXIES` is 1 or more. The scaffolded `docker/.env.prod.example` carries `# SPLENT_TRUSTED_PROXY_HEADERS=prefix`. Uncomment it only behind a proxy that sets the header |
| `SPLENT_COOKIE_SECURE` | `auto` | `CookieSecurityManager`, `ProductionConfig` and the operator settings step. See [Cookies](#cookies) |
| `SESSION_COOKIE_SAMESITE`, `SESSION_COOKIE_SECURE`, `REMEMBER_COOKIE_SAMESITE`, `REMEMBER_COOKIE_SECURE` | `Lax`, unset, the session cookie's | The operator settings step and the cookie policy step. See [SameSite](#samesite) |
| `SPLENT_DERIVED_KEYS` | off | `splent_framework.keys`. See [Keys per purpose](#keys-per-purpose) |
| `TASKS_MODE`, `TASKS_THREAD_WORKERS`, `TASKS_DEFAULT_TIMEOUT`, `TASKS_REDIS_URL`, `TASKS_QUEUE`, `TASKS_RUN_TTL` | `thread`, `2`, `180`, `REDIS_TASKS_URL`, the product's name, `86400` | `splent_framework.tasks`. See [Background tasks](/framework/tasks#settings) |
| `TASKS_WORKER_HEARTBEAT_FILE` | `splent-tasks-worker.heartbeat` in the temporary directory | The rq worker and its `--check`. See [The worker](/framework/tasks#the-worker) |
| `SPLENT_HEALTH_PATH`, `SPLENT_READY_PATH`, `SPLENT_READY_TIMEOUT` | `/healthz`, `/readyz`, `3` | `HealthManager`. See [Health probes](/framework/application-initialization#health-probes) |
| `MAX_CONTENT_LENGTH` | `16M` | `Config` and the operator settings step. See [Request size](#request-size) |
| `PROTECTED_UPLOADS_DIR` | the app's `instance/protected_uploads` | `protected_uploads_dir()` in `splent_framework.utils.path_utils`, where features keep the files the app serves behind an access check. The production compose mounts it as a named volume, so its contents survive a redeploy |
| `SPLENT_SECURITY_HEADERS`, `SPLENT_FRAME_OPTIONS`, `SPLENT_REFERRER_POLICY`, `SPLENT_PERMISSIONS_POLICY`, `SPLENT_NO_STORE_SIGNED_IN`, `SPLENT_HSTS_*`, `SPLENT_CONTENT_SECURITY_POLICY`, `SPLENT_CSP_REPORT_ONLY` | see [Security headers](#security-headers) | `SecurityHeadersManager` |
| `RICH_TEXT_EMBED_HOSTS` | (none) | The `rich_text` filter. The hosts, comma separated, whose iframes a stored body may embed. See [Embedded players](/framework/template-system#embedded-players) |
| `SPLENT_ASSET_MAX_AGE`, `SPLENT_ASSET_VERSIONING` | `31536000`, `true` | `StaticCacheManager`. See [Versioned assets](#versioned-assets) |
| `SPLENT_FEATURE_SOURCES` | (none) | `FeatureLinkResolver`. Set by `feature:test`, never by hand. See [Feature loading](/framework/feature-loading#feature-sources) |
| `REDIS_TASKS_URL`, `REDIS_URL` | (none) | `splent_framework.tasks`, the Redis of the rq queue when `TASKS_REDIS_URL` is empty, in that order. The feature that runs Redis sets them |

---

## See also

- [Feature anatomy (config.py)](/foundations/feature-anatomy/key-files#configpy). How features define `inject_config`
- [`feature:inject-config`](/cli/feature/inject-config). Generate `config.py` from source code
- [`product:config`](/cli/product/config). Inspect the resolved configuration
- [`check:env`](/cli/check/env). Validate environment variables
- [Application initialization](/framework/application-initialization). The full startup sequence
