---
layout: default
title: Key files
parent: Feature anatomy
grand_parent: Foundations
permalink: /foundations/feature-anatomy/key-files
nav_order: 3
---

# Key files
{: .no_toc }

What each file of a feature does, with real code from the shipped features.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## `__init__.py`

The entry point. It defines the blueprint, registers services and gives the framework its hooks.

```python
# splent_feature_auth/__init__.py
from splent_framework.blueprints.base_blueprint import create_blueprint
from splent_framework.services.service_locator import register_service
from splent_io.splent_feature_auth.services import AuthenticationService

auth_bp = create_blueprint(__name__)

def init_feature(app):
    register_service(app, "AuthenticationService", AuthenticationService)

def inject_context_vars(app):
    return {}
```

---

## `config.py`

Puts environment variables into `app.config`, so a product changes what a feature reads by setting a variable instead of editing the feature. Here is `splent_feature_mail`.

```python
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

{: .important }
> Without `config.py`, variables read with `os.getenv()` are invisible to the framework. [`feature:inject-config`](/cli/feature/inject-config) generates it.

---

## `models.py`

SQLAlchemy models. A model imports models only from features this one depends on.

```python
from splent_framework.db import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(256), unique=True)
    password = db.Column(db.String(256), nullable=False)
    active = db.Column(db.Boolean, default=True)
```

{: .warning }
> With `profile => auth` in the UVL, profile may import from auth, and auth never imports from profile. See [Dependency rules](/foundations/feature-anatomy/contract#dependency-rules).

---

## `services.py`

Business logic, on `BaseService`. It may emit signals for other features.

```python
from splent_framework.services.BaseService import BaseService

class AuthenticationService(BaseService):
    def __init__(self, user_repository=None):
        super().__init__(user_repository or UserRepository())

    def login(self, email, password, remember=True):
        user = self.repository.get_by_email(email)
        if user is not None and user.check_password(password):
            login_user(user, remember=remember)
            return True
        return False
```

See [Services](/framework/architecture-layers/services) for the full pattern.

---

## `repositories.py`

Data access, one repository per model.

```python
from splent_framework.repositories.BaseRepository import BaseRepository
from splent_io.splent_feature_auth.models import User

class UserRepository(BaseRepository):
    def __init__(self):
        super().__init__(User)

    def get_by_email(self, email, active=True):
        return self.model.query.filter_by(email=email, active=active).first()
```

See [Repositories](/framework/architecture-layers/repositories) for the full pattern.

---

## `routes.py`

Flask routes. They handle HTTP and delegate logic to services, resolved with `service_proxy`.

```python
from splent_io.splent_feature_auth import auth_bp
from splent_framework.services.service_locator import service_proxy

auth_service = service_proxy("AuthenticationService")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    ...
```

---

## `hooks.py`

Registers template hook callbacks, the HTML this feature puts into named slots. `auth` adds its log out link to the sidebar signed-in users see.

```python
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template


def logout_item():
    return render_template("hooks/authenticated_sidebar_items.html")


register_template_hook("layout.authenticated_sidebar", logout_item)
```

The slot must be one a template renders, such as `layout.authenticated_sidebar` or `layout.anonymous_sidebar` in the product's base template. A callback registered under a name no template renders shows nowhere.

See [Template hooks](/foundations/extensibility/template-hooks).

---

## `commands.py`

CLI commands, run as `splent feature:<name> <command>`. `auth` ships four, and `splent feature:auth list-users` runs the one below.

```python
import click

from splent_io.splent_feature_auth.models import User


@click.command("list-users")
def list_users():
    """List all users in the active product."""
    users = User.query.order_by(User.id).all()
    ...


cli_commands = [set_password, list_users, create_user, set_role]
```

They run inside the active product's app context, so they reach its database directly.

---

## `signals.py`

Listens to signals from features this one depends on. A listener connects by the signal's name and never imports the producer.

```python
# splent_feature_profile/signals.py (illustrative)
from splent_framework.signals.signal_utils import connect_signal


@connect_signal("user-registered", "splent_feature_profile")
def on_user_registered(sender, user, **kwargs):
    ...  # create the default profile
```

The framework imports `signals.py` when it loads the feature, so `__init__.py` does not. If the producer is not installed, the handler never fires. See [Signals](/foundations/feature-lifecycle/signals).

---

## `decorators.py`

Decorators that other features import.

```python
from flask_login import login_required  # noqa: F401
# Other features: from splent_io.splent_feature_auth.decorators import login_required
```

The import makes the dependency visible to `product:validate`.

---

## `seeders.py`

Seeds development and test data.

```python
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_io.splent_feature_auth.models import User

class AuthSeeder(BaseSeeder):
    def run(self):
        self.seed([User(email="admin@example.com", password="1234")])
```

See [Seeders](/framework/architecture-layers/seeders).

---

## `migrations/`

Alembic migrations of this feature only, tracked in its own `alembic_<feature>` version table. `splent db:migrate` generates them and `splent db:upgrade` applies them.

---

## See also

- [Directory structure](/foundations/feature-anatomy/directory-structure). The full file tree
- [Architecture layers](/framework/architecture-layers). How services, repositories, and seeders work
- [Extensibility](/foundations/extensibility). Hooks, refinement, service locator
