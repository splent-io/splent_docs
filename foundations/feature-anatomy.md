---
layout: default
title: Feature anatomy
parent: Foundations
permalink: /foundations/feature-anatomy
nav_order: 2
---

# Feature anatomy
{: .no_toc }

A feature in SPLENT is an **independent, self-contained Python package** that adds a specific capability to a product. It ships its own models, routes, templates, migrations, assets, tests, and configuration — everything needed to function as a standalone unit within the product line.
{: .fs-4 .fw-300 }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## What is a feature

A feature is:

- A **Python package** under the `splent_io` namespace (e.g., `splent_io.splent_feature_auth`)
- Published to **GitHub** (versioned via git tags) and **PyPI** (installable via pip)
- Declared in a product's `pyproject.toml` under `[tool.splent.features]`
- Managed through an explicit [lifecycle](/foundations/feature-lifecycle) (declared → installed → migrated → active)
- Described by a machine-readable [contract](/foundations/sources-of-truth/pyproject#in-a-feature) in its own `pyproject.toml`

A feature is **not** a plugin, a module, or a loose collection of files. It is a formally defined variability unit in a Software Product Line, with declared dependencies, a versioned API surface, and an observable lifecycle.

---

## Directory structure

```
splent_feature_auth/
├── pyproject.toml              # Package metadata + feature contract
├── MANIFEST.in                 # Files to include in distribution
├── .gitignore
│
├── src/
│   └── splent_io/              # Namespace package (shared across all features)
│       └── splent_feature_auth/
│           ├── __init__.py     # Blueprint + init_feature() + inject_context_vars()
│           ├── config.py       # inject_config(app) — env vars → app.config
│           ├── commands.py     # CLI commands contributed to `splent feature:<name>`
│           ├── models.py       # SQLAlchemy models
│           ├── repositories.py # Data access layer (BaseRepository)
│           ├── services.py     # Business logic (BaseService) + signals
│           ├── routes.py       # Flask routes (registered via blueprint)
│           ├── forms.py        # WTForms form classes
│           ├── decorators.py   # Feature-specific decorators
│           ├── hooks.py        # Template hook registrations
│           ├── seeders.py      # Database seeder (BaseSeeder)
│           ├── signals.py      # Signal handlers (listens to other features)
│           │
│           ├── translations/   # i18n (Flask-Babel .po/.mo files per locale)
│           │   └── es/
│           │       └── LC_MESSAGES/
│           │
│           ├── templates/      # Jinja2 templates
│           │   ├── auth/       # Feature templates (namespaced by blueprint)
│           │   │   ├── login_form.html
│           │   │   └── signup_form.html
│           │   └── hooks/      # Template hook fragments
│           │       └── sidebar_items.html
│           │
│           ├── assets/         # Frontend assets
│           │   ├── js/
│           │   │   ├── scripts.js          # Entry point
│           │   │   └── webpack.config.js   # Webpack config
│           │   ├── css/
│           │   └── dist/                   # Compiled bundles
│           │       └── auth.bundle.js
│           │
│           ├── migrations/     # Alembic migrations (per-feature)
│           │   ├── alembic.ini
│           │   ├── env.py
│           │   ├── script.py.mako
│           │   └── versions/
│           │       └── 990210b54b52_splent_feature_auth.py
│           │
│           └── tests/          # Feature tests (layered)
│               ├── conftest.py
│               ├── unit/          # Mocked, no DB — fast
│               │   └── test_services.py
│               ├── integration/   # Real test DB
│               │   └── test_repositories.py
│               ├── functional/    # Flask test_client, HTTP
│               │   └── test_routes.py
│               ├── e2e/           # Selenium (browser)
│               │   └── test_browser.py
│               └── load/          # Locust (performance)
│                   └── locustfile.py
│
└── docker/                     # Optional: Docker services for this feature
    ├── docker-compose.yml
    ├── docker-compose.dev.yml
    └── .env.example
```

---

## Where features live

Features exist in one of two locations depending on their mode:

| Mode | Location | Permissions |
|------|----------|-------------|
| **Editable** | Workspace root (`/workspace/splent_feature_auth/`) | Read-write |
| **Pinned** | Cache (`.splent_cache/features/splent_io/splent_feature_auth@v1.2.7/`) | Read-only |

Editable features are what you work with day to day. They live alongside `splent_framework/` and `splent_cli/` at the workspace root. When released and pinned, they move to the read-only cache. See [SPLENT Cache](/cache) for details.

---

## Key files explained

### `__init__.py`

The entry point. Defines the Flask blueprint and two optional hooks:

```python
from splent_framework.blueprints.base_blueprint import BaseBlueprint

auth_bp = BaseBlueprint("auth", __name__, template_folder="templates")

def init_feature(app):
    """Called once during app initialization. Use for app-level setup."""
    pass

def inject_context_vars(app):
    """Return a dict of variables available in all Jinja templates."""
    return {}
```

`BaseBlueprint` extends Flask's `Blueprint` with automatic asset route registration and feature path resolution.

### `config.py`

Injects environment variables into `app.config` during feature loading. This is how the framework tracks which env vars a feature uses, and how refinement features (like mailhog overriding mail's SMTP settings) work:

```python
import os

def inject_config(app):
    app.config.update({
        "MAIL_SERVER": os.getenv("MAIL_SERVER", "smtp.example.com"),
        "MAIL_PORT": int(os.getenv("MAIL_PORT", "587")),
        "MAIL_USE_TLS": os.getenv("MAIL_USE_TLS", "True").lower() == "true",
    })
```

{: .important }
> Without `config.py`, env vars used directly via `os.getenv()` in services are invisible to the framework. Use [`feature:inject-config`](/cli/feature/inject-config) to auto-generate this file from your source code.

### `commands.py`

Optional. Defines CLI commands contributed by the feature. Commands are auto-discovered by the framework and exposed as `splent feature:<name> <command>`:

```python
import click
from flask import current_app

@click.command("test")
@click.option("--to", required=True, metavar="EMAIL")
def mail_test(to):
    """Send a test email to verify SMTP configuration."""
    svc = current_app.extensions["splent_mail_service"]
    svc.send_email(subject="Test", recipients=[to], body="Test email.")
    click.secho(f"  Sent to {to}.", fg="green")

cli_commands = [mail_test]
```

The `cli_commands` list is what the framework looks for. Use [`product:commands`](/cli/product/commands) to see all registered feature commands.

### `models.py`

SQLAlchemy models. Each model should be **self-contained** — it must not import models from other features.

```python
from splent_framework.db import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(256), unique=True)
    password = db.Column(db.String(256), nullable=False)
    active = db.Column(db.Boolean, default=True)
```

{: .warning }
> If the UVL declares `profile => auth`, then **profile may import from auth**, but **auth must not import from profile**. The dependency direction in code must match the UVL. Use [`check:deps`](/cli/check/deps) to validate this.

### `services.py`

Business logic layer. Extends `BaseService` for CRUD operations. Can emit **signals** for cross-feature communication:

```python
from blinker import Namespace
from splent_framework.services.BaseService import BaseService

auth_signals = Namespace()
user_registered = auth_signals.signal("user-registered")

class AuthenticationService(BaseService):
    def create_user(self, **kwargs):
        user = self.create(**kwargs)
        user_registered.send(current_app._get_current_object(), user=user, **kwargs)
        return user
```

### `decorators.py`

Feature-specific decorators that other features can import. The `auth` feature exports `login_required` here — any feature that needs authentication imports it from auth, not from `flask_login` directly:

```python
# splent_feature_auth/decorators.py
from flask_login import current_user, login_required  # noqa: F401

# Other features import from here:
# from splent_io.splent_feature_auth.decorators import login_required
```

This makes the dependency explicit — `check:deps` detects it and the UVL constraint `notes => auth` is enforced.

### `signals.py`

Listens to signals from features this one depends on. Created in features that need to react to events in upstream features:

```python
from splent_io.splent_feature_auth.services import user_registered
from splent_io.splent_feature_profile.models import UserProfile
from splent_framework.db import db

@user_registered.connect
def on_user_registered(sender, user, **kwargs):
    profile = UserProfile(user_id=user.id, name=kwargs.get("name", ""))
    db.session.add(profile)
    db.session.commit()
```

Must be imported in `__init__.py` to register the handlers:

```python
from splent_io.splent_feature_profile import signals  # noqa: F401
```

### `hooks.py`

Registers template hooks — named slots where this feature injects HTML into the product layout. This includes UI fragments (sidebar items, navbar entries) and **bundle registration** via the `layout.scripts` hook:

```python
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template

def sidebar_items():
    return render_template("hooks/sidebar_items.html")

def auth_scripts():
    return render_template("hooks/scripts.html")

register_template_hook("layout.sidebar", sidebar_items)
register_template_hook("layout.scripts", auth_scripts)
```

Features register their compiled JS bundles through `layout.scripts` rather than hardcoding block-scripts tags in templates. This ensures that adding or removing a feature automatically includes or excludes its frontend assets.

### `seeders.py`

Database seeder for development/testing data. Extends `BaseSeeder`:

```python
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_io.splent_feature_auth.models import User

class AuthSeeder(BaseSeeder):
    priority = 1  # Lower number = runs first

    def run(self):
        self.seed([
            User(email="admin@example.com", password="1234"),
        ])
```

### `migrations/`

Per-feature Alembic migrations. Each feature has its own `alembic_<feature>` version table in the database, so migrations never conflict between features.

Generated with `splent db:migrate <feature>`, applied with `splent db:upgrade`.

### `docker/`

Optional. Features that need infrastructure (Redis, MailHog, etc.) ship their own `docker-compose.yml`. These are started by `product:up` alongside the product's containers.

Compose templates use pinned image versions (e.g., `mariadb:11.4` instead of `latest`) to ensure reproducible builds. During `product:build`, all feature docker-compose files are merged into a single compose configuration; if multiple features declare conflicting services or ports, the CLI emits warnings. Use [`check:infra`](/cli/check/infra) to validate infrastructure declarations before starting containers.

---

## Feature contract

Every feature's `pyproject.toml` contains a `[tool.splent.contract]` section — a machine-readable declaration of what it provides and requires:

```toml
[tool.splent.contract]
description = "Authentication feature"

[tool.splent.contract.provides]
routes       = ["/login", "/logout", "/signup/"]
blueprints   = ["auth_bp"]
models       = ["User"]
commands     = []
hooks        = ["layout.anonymous_sidebar"]
services     = ["AuthenticationService"]
signals      = ["user-registered"]
translations = ["es"]
docker       = []

[tool.splent.contract.requires]
features   = []
env_vars   = ["SECRET_KEY"]
signals    = []
```

The contract is **auto-generated** by [`feature:contract --write`](/cli/feature/contract) and updated automatically during [`feature:release`](/cli/feature/release). If `config.py` is missing or stale, `feature:contract --write` prompts to run [`feature:inject-config`](/cli/feature/inject-config).

See [pyproject.toml reference](/foundations/sources-of-truth/pyproject#in-a-feature) for the full format.

---

## Extension points

Features can declare which parts of themselves are safe for refinement features to override. This is done via the `[tool.splent.contract.extensible]` section in `pyproject.toml`:

```toml
[tool.splent.contract.extensible]
services   = ["AuthenticationService"]
models     = ["User"]
templates  = ["auth/login_form.html"]
hooks      = ["layout.anonymous_sidebar"]
```

Each key lists the names of services, models, templates, or hooks that refinement features are allowed to extend or replace.

### Auto-inferred by `feature:release`

You do not need to maintain this section manually. When you run [`feature:release`](/cli/feature/release), the CLI auto-infers extensible items from the source code and writes them to the contract. If you need finer control — for example, marking a service as extensible but a model as not — you can edit the section by hand after the auto-inference runs.

### How refinements use it

A refinement feature declares what it overrides in its own `[tool.splent.contract.refines]` section. The framework validates at load time that every override target is listed as extensible in the base feature. If a refinement tries to override something not marked extensible, the framework raises a warning (or an error in `strict=True` mode).

See [Extensibility](/foundations/extensibility) for the full explanation of how extension points, refinement features, and the `RefinementRegistry` work together.

---

## Dependency rules

Features declare dependencies via the UVL model. The fundamental rule:

> **If A depends on B (`A => B`), then A may import from B, but B must never import from A.**

| Allowed | Forbidden |
|---------|-----------|
| `profile` imports from `auth` | `auth` imports from `profile` |
| `confirmemail` imports from `auth` | `auth` imports from `confirmemail` |
| `confirmemail` imports from `mail` | `mail` imports from `confirmemail` |

For business logic that needs to flow "upstream" (e.g., auth notifying profile when a user registers), use [signals](/foundations/feature-lifecycle#signal-based-decoupling) — never direct imports.

Validate with:

```bash
splent check:deps
```

---

## Naming conventions

| Element | Convention | Example |
|---------|-----------|---------|
| Package name | `splent_feature_<name>` | `splent_feature_auth` |
| Namespace | `splent_io` (org underscore-safe) | `splent_io.splent_feature_auth` |
| Blueprint | `<name>_bp` | `auth_bp` |
| Template dir | `templates/<name>/` | `templates/auth/` |
| Bundle file | `<name>.bundle.js` | `auth.bundle.js` |
| Migration message | `splent_feature_<name>` | `splent_feature_auth` |
| Seeder class | `<Name>Seeder` | `AuthSeeder` |
| Service class | `<Name>Service` | `AuthenticationService` |

---

## Creating a feature

```bash
splent feature:create splent-io/splent_feature_notes
```

This scaffolds the full directory structure from templates. See [`feature:create`](/cli/feature/create) for details.

---

## See also

- [Feature lifecycle](/foundations/feature-lifecycle) — states, transitions, guards, signals
- [pyproject.toml](/foundations/sources-of-truth/pyproject) — contract format, feature declarations
- [feature:create](/cli/feature/create) — scaffold a new feature
- [feature:contract](/cli/feature/contract) — infer contract from source
- [feature:inject-config](/cli/feature/inject-config) — auto-generate config.py from env vars
- [product:commands](/cli/product/commands) — list all feature-contributed CLI commands
- [check:deps](/cli/check/deps) — validate dependency constraints
- [check:product](/cli/check/product) — validate env vars, symlinks, config
- [export:puml --classes](/cli/export/puml) — generate UML class diagram
