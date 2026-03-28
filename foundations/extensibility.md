---
layout: default
title: Extensibility
parent: Foundations
permalink: /foundations/extensibility
nav_order: 3
---

# Extensibility
{: .no_toc }

{% include splent.html %} features are self-contained, but products often need to customize them. The extensibility system lets you override services, templates, models, hooks, and routes **without forking** the original feature.
{: .fs-4 .fw-300 }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Why extensibility matters

Consider `splent_feature_auth`. It owns login, signup, and session management. Now your product needs two-factor authentication. Without extensibility you have two bad options:

1. **Fork auth** — you lose upstream updates forever.
2. **Edit the pinned copy** — the CLI blocks this (`.splent_cache/` is read-only).

{% include splent.html %} solves this with three mechanisms that work together:

| Mechanism | What it does |
|-----------|-------------|
| **Template hooks** | Product layout declares named slots; features fill them |
| **Refinement** | A new feature overrides services, templates, hooks, or adds routes to an existing feature |
| **Service locator** | Features register replaceable service classes; refiners swap them |

---

## Product layout hooks

The product's `base_template.html` declares **hook slots** — named insertion points where features inject HTML at runtime. Features register callbacks for these slots, and the template iterates over them.

### Declaring hooks in the product

In the product's `pyproject.toml`:

```toml
[tool.splent.layout]
base_template = "base_template.html"
hooks = [
    "layout.head.css",
    "layout.anonymous_sidebar",
    "layout.authenticated_sidebar",
    "layout.sidebar.authenticated.items",
    "layout.navbar.anonymous",
    "layout.navbar.authenticated",
    "layout.footer",
    "layout.scripts",
]
```

### The 8 standard hooks

| Hook | Location in layout | Typical use |
|------|--------------------|-------------|
| `layout.head.css` | `<head>` | Feature-specific CSS |
| `layout.anonymous_sidebar` | Sidebar (logged out) | Login/signup links |
| `layout.authenticated_sidebar` | Sidebar (logged in) | Logout link |
| `layout.sidebar.authenticated.items` | Sidebar (logged in, below main items) | Edit profile, settings |
| `layout.navbar.anonymous` | Navbar (logged out) | Sign in button |
| `layout.navbar.authenticated` | Navbar (logged in) | User name, avatar |
| `layout.footer` | Footer | Footer links |
| `layout.scripts` | Before `</body>` | Feature-specific JS |

### How the template renders hooks

In `base_template.html`, the `get_template_hooks()` global iterates over registered callbacks:

```html
{% raw %}{% for hook in get_template_hooks("layout.navbar.authenticated") %}
    {{ hook() | safe }}
{% endfor %}{% endraw %}
```

`JinjaManager` registers `get_template_hooks` as a Jinja global during app initialization, so it is available in every template without imports.

### Registering a hook from a feature

In `splent_feature_auth/hooks.py`:

```python
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template

def navbar_anonymous():
    return render_template("hooks/navbar_anonymous.html")

def navbar_authenticated():
    return render_template("hooks/navbar_authenticated.html")

register_template_hook("layout.navbar.anonymous", navbar_anonymous)
register_template_hook("layout.navbar.authenticated", navbar_authenticated)
```

### Multiple features, same hook

Hooks are **additive**. Both `auth` and `profile` register callbacks for `layout.navbar.authenticated`:

| Feature | Hook | Template rendered |
|---------|------|-------------------|
| `splent_feature_auth` | `layout.navbar.authenticated` | `hooks/navbar_authenticated.html` (logout button) |
| `splent_feature_profile` | `layout.navbar.authenticated` | `hooks/navbar_user_name.html` (user display name) |

Both callbacks execute in feature load order (UVL-determined). The HTML is concatenated.

### Bundle registration via `layout.scripts`

Features register their compiled JS bundles through the `layout.scripts` hook in `hooks.py`. The product's `base_template.html` renders all registered scripts automatically before `</body>` — features never hardcode `{% raw %}{% block scripts %}{% endraw %}` in their own templates.

```python
# splent_feature_auth/hooks.py
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template

def auth_scripts():
    return render_template("hooks/scripts.html")

register_template_hook("layout.scripts", auth_scripts)
```

Where `hooks/scripts.html` contains:

{% raw %}
```html
<script src="{{ url_for('auth.assets', filename='dist/auth.bundle.js') }}"></script>
```
{% endraw %}

This pattern has two important properties:

- **Each feature registers only its own bundle.** A feature must never reference another feature's assets in its templates or hooks.
- **No invisible frontend coupling.** Because the layout renders all `layout.scripts` callbacks automatically, adding or removing a feature automatically adds or removes its JS — no manual `{% raw %}{% block scripts %}{% endraw %}` edits needed.

### Visualizing hook usage

```bash
splent feature:xray --hooks
```

```
  Feature X-Ray — sample_splent_app

  sample_splent_app (product layout)
    template: base_template.html
        hook: layout.head.css  (unused)
        hook: layout.anonymous_sidebar  ← splent_feature_auth
        hook: layout.authenticated_sidebar  ← splent_feature_auth
        hook: layout.sidebar.authenticated.items  ← splent_feature_profile
        hook: layout.navbar.anonymous  ← splent_feature_auth
        hook: layout.navbar.authenticated  ← splent_feature_auth, splent_feature_profile
        hook: layout.footer  (unused)
        hook: layout.scripts  ← splent_feature_auth
```

---

## Extension points (extensible contract)

Every feature can declare which parts of itself are safe to override. This is the `[tool.splent.contract.extensible]` section in `pyproject.toml`.

### What it means

"These parts of my feature can be overridden by a refinement feature." If a refiner tries to override something **not** listed here, the framework raises an error at startup.

### Auth's extensible contract

```toml
[tool.splent.contract.extensible]
services  = ["AuthenticationService"]
templates = ["auth/login_form.html", "auth/signup_form.html"]
models    = ["User"]
hooks     = ["layout.anonymous_sidebar", "layout.authenticated_sidebar",
             "layout.navbar.anonymous", "layout.navbar.authenticated"]
routes    = true
```

### Categories

| Category | Meaning |
|----------|---------|
| `services` | Service classes that can be replaced via the service locator |
| `templates` | Jinja templates that can be overridden by a refiner's blueprint |
| `models` | SQLAlchemy models that can be extended with mixin columns/methods |
| `hooks` | Template hooks that can be replaced (not just appended to) |
| `routes` | If `true`, refiners can add new routes to this feature's blueprint |

### Auto-inference

By default, `feature:release` auto-generates the extensible section from `[tool.splent.contract.provides]` -- everything you provide is extensible. To restrict what can be overridden, edit the section manually after running `feature:contract --write`.

---

## Refinement (overriding a feature)

A **refinement** feature declares that it modifies another feature. It uses `[tool.splent.refinement]` in its `pyproject.toml` to specify exactly what it overrides, extends, or adds.

### Complete example: auth_2fa refining auth

Suppose you need two-factor authentication. You create `splent_feature_auth_2fa` as a refinement of `splent_feature_auth`.

#### pyproject.toml for the refinement feature

```toml
[project]
name = "splent_feature_auth_2fa"
version = "0.1.0"
dependencies = ["pyotp"]

[tool.splent.contract]
description = "Two-factor authentication refinement for auth"

[tool.splent.contract.requires]
features = ["auth"]

[tool.splent.refinement]
refines = "splent_feature_auth"

[tool.splent.refinement.overrides]
services  = [{ target = "AuthenticationService", replacement = "AuthenticationService2FA" }]
templates = [{ target = "auth/login_form.html" }]
hooks     = [{ target = "layout.navbar.authenticated" }]

[tool.splent.refinement.extends]
models = [{ target = "User", mixin = "User2FAMixin" }]
routes = [{ blueprint = "auth", module = "routes_2fa" }]
```

#### Override service: AuthenticationService -> AuthenticationService2FA

In `splent_feature_auth_2fa/__init__.py`:

```python
from splent_framework.services.service_locator import register_service
from .services import AuthenticationService2FA

def init_feature(app):
    register_service(app, "AuthenticationService", AuthenticationService2FA)
```

The base `auth` feature registered `AuthenticationService` first. Because UVL guarantees `auth_2fa` loads **after** `auth`, the refiner's `register_service` call overwrites the key.

#### Override template: auth/login_form.html

Place the replacement at the same path inside the refiner's package:

```
splent_feature_auth_2fa/
└── src/splent_io/splent_feature_auth_2fa/
    └── templates/
        └── auth/
            └── login_form.html    # 2FA version with TOTP field
```

Flask searches blueprints in reverse registration order. The refiner's blueprint registers after `auth`, so its template wins automatically.

#### Extend model: User + totp_secret column

In `splent_feature_auth_2fa/models.py`:

```python
from splent_framework.db import db

class User2FAMixin:
    totp_secret = db.Column(db.String(32), nullable=True)
    totp_enabled = db.Column(db.Boolean, default=False)

    def verify_totp(self, token):
        import pyotp
        totp = pyotp.TOTP(self.totp_secret)
        return totp.verify(token)
```

At startup, `FeatureIntegrator._apply_model_extensions()` finds the mixin and injects its columns and methods into the `User` model via `apply_model_mixin()`. No changes to `splent_feature_auth` are needed.

#### Migrations for extended models

The refiner owns its own migrations with **manual `ALTER TABLE` operations**. It never uses autogenerate for shared tables.

In `splent_feature_auth_2fa/migrations/env.py`:

```python
from splent_framework.migrations.feature_env import run_feature_migrations

FEATURE_NAME = "splent_feature_auth_2fa"
FEATURE_TABLES = set()  # Empty — no autogenerate for shared tables

run_feature_migrations(FEATURE_NAME, FEATURE_TABLES)
```

In `splent_feature_auth_2fa/migrations/versions/001_add_totp.py`:

```python
def upgrade():
    op.add_column("user", sa.Column("totp_secret", sa.String(32), nullable=True))
    op.add_column("user", sa.Column("totp_enabled", sa.Boolean, default=False))

def downgrade():
    op.drop_column("user", "totp_enabled")
    op.drop_column("user", "totp_secret")
```

`FEATURE_TABLES = set()` is the key: Alembic autogenerate ignores all tables for this feature, so `db:migrate` won't interfere with `auth`'s table. Only the manual migration applies.

To uninstall:

```bash
splent db:rollback splent_feature_auth_2fa    # DROP COLUMN
splent feature:detach splent_feature_auth_2fa  # remove from product
```

{: .warning }
> `feature:detach` blocks if the feature has applied migrations. Always roll back first.

#### Add routes: /login/2fa

In `splent_feature_auth_2fa/routes_2fa.py`:

```python
from splent_feature_auth_2fa import auth_2fa_bp

@auth_2fa_bp.route("/login/2fa", methods=["GET", "POST"])
def verify_2fa():
    ...
```

#### UVL constraint

The UVL model enforces load order:

```
splent_feature_auth_2fa => splent_feature_auth
```

This means `auth_2fa` **requires** `auth` and always loads after it. The framework uses this order for migrations, service registration, and blueprint registration.

### feature:xray with refinements

```bash
splent feature:xray
```

```
  Feature X-Ray — sample_splent_app

  splent_feature_auth (refined by splent_feature_auth_2fa)
      service: AuthenticationService  ← overridden by splent_feature_auth_2fa
     template: auth/login_form.html  ← overridden by splent_feature_auth_2fa
     template: auth/signup_form.html  (extensible)
        model: User  ← extended by splent_feature_auth_2fa
         hook: layout.navbar.authenticated  ← overridden by splent_feature_auth_2fa
       routes: routes_2fa  ← added by splent_feature_auth_2fa

  splent_feature_auth_2fa (refines splent_feature_auth)
      service: AuthenticationService → AuthenticationService2FA
     template: auth/login_form.html
        model: User + User2FAMixin
        route: auth + routes_2fa
```

---

## Service locator pattern

Features register replaceable service classes on `app.splent_services`. Routes look up the current implementation at request time.

### Base feature registers

```python
# splent_feature_auth/__init__.py
from splent_framework.services.service_locator import register_service
from .services import AuthenticationService

def init_feature(app):
    register_service(app, "AuthenticationService", AuthenticationService)
```

### Routes consume via locator

```python
# splent_feature_auth/routes.py
from splent_framework.services.service_locator import get_service_class
from flask import current_app

@auth_bp.route("/login", methods=["POST"])
def login():
    svc_cls = get_service_class(current_app, "AuthenticationService")
    svc = svc_cls()
    user = svc.authenticate(email, password)
    ...
```

### Refiner overrides

```python
# splent_feature_auth_2fa/__init__.py
from splent_framework.services.service_locator import register_service
from .services import AuthenticationService2FA

def init_feature(app):
    register_service(app, "AuthenticationService", AuthenticationService2FA)
```

The refiner calls `register_service` with the **same key**. Because UVL load order guarantees the refiner runs after the base, the refiner's class wins. Routes that call `get_service_class("AuthenticationService")` now get `AuthenticationService2FA` without any code changes.

---

## Template override mechanism

Template overrides require **no framework magic**. They rely on Flask's built-in blueprint template resolution.

1. The refiner places a template at the **same path** as the base feature (e.g., `templates/auth/login_form.html`).
2. Flask searches blueprints in **reverse registration order**.
3. The refiner's blueprint registers after the base (UVL order), so its template is found first.

The only requirement: the refiner's `templates/` directory must mirror the base feature's directory structure.

---

## Hook replacement

Two functions exist for template hooks, and the distinction matters:

| Function | Behavior | Use case |
|----------|----------|----------|
| `register_template_hook(name, func)` | **Additive** -- appends to existing callbacks | Multiple features contribute to the same slot |
| `replace_template_hook(name, func)` | **Exclusive** -- replaces all existing callbacks | Refiner replaces a base feature's hook content |

### Example: profile adds, auth_2fa replaces

```python
# splent_feature_profile/hooks.py — additive
register_template_hook("layout.navbar.authenticated", navbar_user_name)

# splent_feature_auth_2fa/hooks.py — replaces ALL existing callbacks
from splent_framework.hooks.template_hooks import replace_template_hook

def navbar_2fa_status():
    return render_template("hooks/navbar_2fa_status.html")

replace_template_hook("layout.navbar.authenticated", navbar_2fa_status)
```

After this, `get_template_hooks("layout.navbar.authenticated")` returns only `[navbar_2fa_status]` -- both auth's and profile's original callbacks are gone.

{: .warning }
> Use `replace_template_hook` sparingly. It removes **all** prior registrations for that slot, not just the base feature's.

---

## Validation guardrails

The framework validates refinement declarations at startup and through CLI commands.

### Startup validation

`FeatureIntegrator` reads `[tool.splent.contract.extensible]` from every base feature and `[tool.splent.refinement]` from every refiner. The `RefinementValidator` checks three rules:

| Rule | Error message |
|------|---------------|
| Override targets an extensible point | `"overrides service 'X' from auth, but auth does not declare it as extensible"` |
| No duplicate overrides | `"overrides service 'X' from auth, but it is already overridden by auth_sso"` |
| Base feature exists in product | `"refines 'auth' but it is not declared in the product"` |

If any rule fails, the app refuses to start.

### CLI validation

```bash
splent feature:xray --validate
```

Runs the same validation without starting Flask. Use this in CI or before deploying.

---

## Quick reference

| Mechanism | When to use | Example |
|-----------|-------------|---------|
| **Template hook** (`register`) | Feature adds UI to product layout | auth registers `layout.navbar.anonymous` |
| **Template hook** (`replace`) | Refiner replaces a hook entirely | auth_2fa replaces `layout.navbar.authenticated` |
| **Service locator** | Refiner swaps business logic | auth_2fa overrides `AuthenticationService` |
| **Template override** | Refiner replaces a page template | auth_2fa overrides `auth/login_form.html` |
| **Model extension** | Refiner adds columns/methods to a model | auth_2fa adds `totp_secret` to `User` |
| **Route addition** | Refiner adds new endpoints to a base blueprint | auth_2fa adds `/login/2fa` |
| **Signal** | React to domain events across features (no override) | profile listens to `user_registered` from auth |
| **Extensible contract** | Declare what can be overridden | auth declares `AuthenticationService` as extensible |

---

## See also

- [Feature lifecycle](/foundations/feature-lifecycle) -- states, transitions, signals
- [Feature anatomy](/foundations/feature-anatomy) -- directory structure, hooks.py, services.py
- [pyproject.toml reference](/foundations/sources-of-truth/pyproject) -- contract and refinement format
- [feature:xray](/cli/feature/xray) -- visualize refinements and hook usage
- [feature:contract](/cli/feature/contract) -- generate the extensible contract
