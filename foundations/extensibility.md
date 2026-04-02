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
| **Template hooks** | Named slots in templates; features fill them with HTML callbacks |
| **Refinement** | A new feature overrides services, templates, hooks, or adds routes to an existing feature |
| **Service locator** | Features register replaceable service classes; routes resolve them at request time |

---

## Template hooks

Template hooks are named insertion points where features inject HTML at runtime. There are two levels:

| Level | Declared in | Example |
|-------|------------|---------|
| **Product hooks** | Product's `pyproject.toml` + `base_template.html` | `layout.navbar.authenticated` |
| **Inter-feature hooks** | A feature's own templates | `notes.index.before_list` |

Both use the same API. The only difference is where the slot lives.

### Product layout hooks

The product's `base_template.html` declares **hook slots** — named insertion points where features inject HTML at runtime. Features register callbacks for these slots, and the template iterates over them.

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

---

## Inter-feature template hooks

Product hooks live in the product layout. Inter-feature hooks live in a **feature's own templates** — they let other features inject UI into a base feature without modifying its files.

### The pattern

1. **Base feature** declares a hook slot in its template:

```html
{% raw %}{% for hook in get_template_hooks("notes.create.form_extra") %}
    {{ hook() | safe }}
{% endfor %}{% endraw %}
```

2. **Refinement feature** registers a callback for that slot in its `hooks.py`:

```python
register_template_hook("notes.create.form_extra", tags_form_field)
```

3. At render time, Flask calls the registered function and injects the HTML.

If no feature registers for a slot, it renders nothing. The base feature has no knowledge of what gets injected.

### Passing context to hooks

Hook callbacks can receive arguments. This is useful when the slot is inside a loop:

```html
{% raw %}{% for note in notes %}
    <h5>{{ note.title }}</h5>
    {% for hook in get_template_hooks("notes.index.note_extra") %}
        {{ hook(note) | safe }}
    {% endfor %}
{% endfor %}{% endraw %}
```

The refinement feature's callback receives the `note` object:

```python
def note_tag_badges(note):
    tags = note.get_tags_list()
    if not tags:
        return ""
    return render_template("hooks/note_tag_badges.html", tags=tags)

register_template_hook("notes.index.note_extra", note_tag_badges)
```

### Making form hooks work end-to-end

When a hook injects a form field (like a `tags` input), the base feature's route needs to pass that data through to the service. Use the **extra form fields** pattern:

```python
notes_service = service_proxy("NotesService")
FORM_BASE_FIELDS = {"title", "content"}

@notes_bp.route("/notes/create", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        # Collect extra fields injected by hook-based form extensions
        extra = {k: v for k, v in request.form.items() if k not in FORM_BASE_FIELDS}

        notes_service.create(user_id=current_user.id, title=title, content=content, **extra)
        ...
```

The base route doesn't know about tags — it just passes any extra form data through. The refined service (`NotesServiceWithTags`) picks up the `tags` kwarg and normalizes it. Remove the refinement feature and `**extra` is empty — no harm done.

### Hook naming convention

Use dot-separated names: `feature.view.slot`.

| Hook name | Where it renders |
|-----------|-----------------|
| `notes.index.before_list` | Above the notes list |
| `notes.index.note_extra` | Inside each note card |
| `notes.create.form_extra` | Extra fields in the create form |
| `auth.login.form_footer` | Below the login form |
| `layout.sidebar.authenticated.items` | Product sidebar items |

Product-level hooks start with `layout.`. Feature-level hooks start with the feature's short name.

### Visualizing hook usage

```bash
splent feature:xray
```

```
  splent_feature_notes (refined by splent_feature_notes_tags)
       service: NotesService  ← overridden by splent_feature_notes_tags
         model: Notes  ← extended by splent_feature_notes_tags
          hook: notes.create.form_extra  ← splent_feature_notes_tags
          hook: notes.index.before_list  ← splent_feature_notes_tags
          hook: notes.index.note_extra  ← splent_feature_notes_tags
```

By default, xray only shows active connections. Use `--full` to see all extensible points.

---

## Extension points (extensible contract)

Every feature can declare which parts of itself are safe to override. This is the `[tool.splent.contract.extensible]` section in `pyproject.toml`.

### What it means

"These parts of my feature can be overridden or extended by a refinement feature." If a refiner tries to override something **not** listed here, the framework raises an error at startup.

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
| `hooks` | Template hook slots (from `get_template_hooks()` in templates) and registered hooks that can be replaced |
| `routes` | If `true`, refiners can add new routes to this feature's blueprint |

### Auto-inference

`feature:contract --write` and `feature:release` auto-generate the extensible section from source code:

- **services, models** — from class definitions in `services.py` and `models.py`
- **templates** — from HTML files in the `templates/` directory
- **hooks** — from `register_template_hook()` calls in `hooks.py` **and** `get_template_hooks()` slots in templates
- **routes** — `true` if the feature defines a blueprint

The extensible section is always regenerated from source code. To restrict what can be overridden, remove the code that provides it rather than editing the TOML manually.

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
from splent_framework.refinement import refine_model, refine_service
from .models import User2FAMixin
from .services import AuthenticationService2FA

def init_feature(app):
    refine_model("User", User2FAMixin)
    refine_service(app, "AuthenticationService", AuthenticationService2FA)
```

`refine_service` resolves the base service, builds a new class that inherits from both the replacement and the base (so `super()` works correctly), and registers it under the same name. Because UVL guarantees `auth_2fa` loads **after** `auth`, the refiner's class wins.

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

---

## Service locator pattern

Features register replaceable service classes on `app.splent_services`. Routes look up the current implementation at request time.

### Base feature registers

```python
# splent_feature_notes/__init__.py
from splent_framework.services.service_locator import register_service
from .services import NotesService

def init_feature(app):
    register_service(app, "NotesService", NotesService)
```

### Routes consume via proxy

```python
# splent_feature_notes/routes.py
from splent_framework.services.service_locator import service_proxy

notes_service = service_proxy("NotesService")

@notes_bp.route("/notes/", methods=["GET"])
@login_required
def index():
    notes = notes_service.get_by_user(current_user.id)
    ...
```

`service_proxy` looks and works like a regular service instance, but resolves the registered class at request time — after all features (including refiners) have loaded. Same pattern Flask uses with `current_app`.

{: .important }
> Never import the service class directly in routes (`from .services import NotesService`). Direct imports create the instance at module load, before refiners have registered their overrides. Use `service_proxy()` instead.

### Refiner overrides

```python
# splent_feature_notes_tags/__init__.py
from splent_framework.refinement import refine_model, refine_service
from .models import NotesTagsMixin
from .services import NotesServiceWithTags

def init_feature(app):
    refine_model("Notes", NotesTagsMixin)
    refine_service(app, "NotesService", NotesServiceWithTags)
```

`refine_service` builds a merged class that inherits from both `NotesServiceWithTags` and `NotesService`, so `super()` works correctly in the replacement. Routes using `service_proxy("NotesService")` automatically get the merged class without any code changes.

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
| **Template hook** (`register`) | Feature adds UI to a slot | auth registers `layout.navbar.anonymous` |
| **Template hook** (`replace`) | Refiner replaces a hook entirely | auth_2fa replaces `layout.navbar.authenticated` |
| **Inter-feature hook** | Feature adds UI to another feature's template | notes_tags fills `notes.create.form_extra` |
| **Service locator** | Refiner swaps business logic | notes_tags overrides `NotesService` |
| **Template override** | Refiner replaces a page template | auth_2fa overrides `auth/login_form.html` |
| **Model extension** | Refiner adds columns/methods to a model | notes_tags adds `tags` to `Notes` |
| **Route addition** | Refiner adds new endpoints to a base blueprint | auth_2fa adds `/login/2fa` |
| **Extra form fields** | Base route passes hook-injected form data to service | notes passes `**extra` to `NotesService.create()` |
| **Signal** | React to domain events across features (no override) | profile listens to `user_registered` from auth |
| **Extensible contract** | Declare what can be overridden | auth declares `AuthenticationService` as extensible |

---

## See also

- [Feature lifecycle](/foundations/feature-lifecycle) -- states, transitions, signals
- [Feature anatomy](/foundations/feature-anatomy) -- directory structure, hooks.py, services.py
- [pyproject.toml reference](/foundations/sources-of-truth/pyproject) -- contract and refinement format
- [feature:xray](/cli/feature/xray) -- visualize refinements and hook usage
- [feature:contract](/cli/feature/contract) -- generate the extensible contract
