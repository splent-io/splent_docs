---
layout: default
title: Services
parent: Architecture layers
grand_parent: SPLENT Framework
permalink: /framework/architecture-layers/services
nav_order: 2
---

# Services
{: .no_toc }

Services contain business logic. They receive data, apply rules, and return results, never HTTP responses.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## What they do

A service wraps a repository and adds domain-specific methods. Routes call services; services call repositories. This keeps business rules in one place, testable and reusable.

---

## Creating a service

```python
# splent_feature_notes/services.py
from splent_framework.services.BaseService import BaseService
from splent_io.splent_feature_notes.repositories import NotesRepository

class NotesService(BaseService):
    def __init__(self):
        super().__init__(NotesRepository())

    def get_by_user(self, user_id):
        return self.repository.get_by_column("user_id", user_id)
```

The base class gives you CRUD for free.

| Method | What it does |
|--------|-------------|
| `create(**kwargs)` | Create and persist a record |
| `get_by_id(id)` | Find by primary key |
| `get_or_404(id)` | Find or abort 404 |
| `update(id, **kwargs)` | Update fields and commit |
| `delete(id)` | Delete by primary key |
| `count()` | Total records |

---

## Real example of authentication

Here is the login and registration part of `splent_feature_auth/services.py`.

```python
# splent_feature_auth/services.py (excerpt)
class AuthenticationService(BaseService):
    def __init__(self, user_repository=None):
        super().__init__(user_repository or UserRepository())

    def login(self, email, password, remember=True):
        user = self.repository.get_by_email(email)
        if user is not None and user.check_password(password):
            login_user(user, remember=remember)
            return True
        return False

    def is_email_available(self, email: str) -> bool:
        return not self.repository.email_exists(email)

    def create_user(self, **kwargs):
        """Create a User only. Emits user_registered signal for dependent features."""
        try:
            email = kwargs.pop("email", None)
            password = kwargs.pop("password", None)

            if not email:
                raise ValueError("Email is required.")
            if not password:
                raise ValueError("Password is required.")

            user_data = {
                "email": email,
                "password": password,
                "active": False,
                # Least privilege unless the caller says otherwise; public
                # signup and SSO flows must never mint privileged accounts.
                "role": kwargs.pop("role", None) or "user",
            }
            user = self.create(**user_data)

            from flask import current_app

            user_registered.send(current_app._get_current_object(), user=user, **kwargs)

            return user
        except Exception as exc:
            self.repository.session.rollback()
            raise exc
```

`is_email_available` asks the repository's `email_exists`, which looks at every account state. `get_by_email` filters on `active`, because login must ignore disabled accounts, and sign-up creates users inactive, so an active-only check would report a just-registered address as free and the insert would then fail on the unique index.

---

## Real example of an account update

The same service lets a person change their own account. It validates, writes and returns the user, or raises `ValueError` with a message the route can flash. No redirect, no template.

```python
# splent_feature_auth/services.py (excerpt)
    def change_own_account(
        self,
        user: User,
        *,
        email: str,
        current_password: str | None = None,
        new_password: str | None = None,
    ) -> User:
        """What a person may change about their own account.

        Never the role and never the active flag: an account cannot promote
        itself. A new password costs the current one, so a session left open
        on a shared machine cannot be turned into a permanent one.
        """
        email = (email or "").strip()
        if not email:
            raise ValueError("Email is required.")
        if email != user.email and not self.is_email_available(email):
            raise ValueError("That email already has an account.")
        if new_password:
            if not user.check_password(current_password or ""):
                raise ValueError("The current password is not right.")
        try:
            user.email = email
            if new_password:
                user.set_password(new_password)
            self.repository.session.commit()
            return user
        except Exception:
            self.repository.session.rollback()
            raise
```

---

## Why services don't handle HTTP

Services need to work from anywhere.

- **Routes**. HTTP responses
- **Signal handlers**. No request context
- **CLI commands**. No Flask app
- **Tests**. No browser

If a service returned `redirect(...)`, you couldn't call it from a signal handler. By returning data, each caller decides how to present it.

---

## Form helpers

For the common form POST pattern (validate, flash, redirect or re-render), the framework ships two helpers in `splent_framework.utils.form_helpers`. The route below is illustrative; no shipped feature uses them yet.

```python
# illustrative
from splent_framework.utils.form_helpers import form_success, form_error

@notes_bp.route("/notes/<int:note_id>/edit", methods=["GET", "POST"])
@login_required
def edit(note_id):
    note = notes_service.get_or_404(note_id)
    form = NoteForm(obj=note)
    if request.method == "POST":
        if form.validate():
            notes_service.update(note.id, title=form.title.data, content=form.content.data)
            return form_success("notes.index", "Note updated.")
        return form_error("notes/edit.html", form, form.errors, note=note)

    return render_template("notes/edit.html", form=form, note=note)
```

| Helper | What it does |
|--------|-------------|
| `form_success(endpoint, message, category="success", **url_kwargs)` | Flash `message` under `category` and redirect to `url_for(endpoint, **url_kwargs)` |
| `form_error(template, form, errors=None, **context)` | Flash every field error as `"<field>: <message>"` under `error` and re-render `template` with `form` and `context` |

Two lines instead of seven.

---

## Service locator

Features register services during `init_feature(app)` so other features can discover and override them.

```python
# splent_feature_notes/__init__.py
from splent_framework.services.service_locator import register_service

def init_feature(app):
    register_service(app, "NotesService", NotesService)
```

Routes consume them via `service_proxy`.

```python
from splent_framework.services.service_locator import service_proxy

notes_service = service_proxy("NotesService")
```

A refinement feature replaces a service with `refine_service(app, "NotesService", NotesServiceWithTags)`, after declaring it in `[tool.splent.refinement.overrides] services`. An undeclared call, or a second refiner of the same service, stops startup. `register_service` under another feature's service name still replaces it without any check, so use `refine_service` for that. See [Service locator](/foundations/extensibility/service-locator#refiner-overrides).

---

## See also

- [Repositories](/framework/architecture-layers/repositories). The layer services delegate to
- [Blueprints](/framework/architecture-layers/blueprints). The layer that calls services
- [Extensibility](/foundations/extensibility). Service overrides via the service locator
