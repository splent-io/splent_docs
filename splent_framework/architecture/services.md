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

Services hold a feature's business logic. A service wraps a repository, receives data, applies the rules and returns results, never HTTP responses. Routes call services and services call repositories, so the rules live in one place, testable and reusable.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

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

`BaseService` gives you CRUD, delegated to the repository.

| Method | What it does |
|--------|-------------|
| `create(**kwargs)` | Create and persist a record |
| `get_by_id(id)` | Find by primary key |
| `get_or_404(id)` | Find or abort 404 |
| `update(id, **kwargs)` | Update fields and commit |
| `delete(id)` | Delete by primary key |
| `count()` | Total records |

---

## Example of a service with rules

The part of a notes service that creates a note. The rules about what a new note may be live here, whoever calls it.

```python
# splent_feature_notes/services.py (excerpt)
class NotesService(BaseService):
    def __init__(self, notes_repository=None):
        super().__init__(notes_repository or NotesRepository())

    def create_note(self, **kwargs):
        """Create a note only. Emits note_created for dependent features."""
        try:
            title = (kwargs.pop("title", None) or "").strip()
            content = kwargs.pop("content", None)
            published = kwargs.pop("published", None)
            if published is None:
                published = not review_installed()

            if not title:
                raise ValueError("Title is required.")
            if not content:
                raise ValueError("Content is required.")

            note_data = {
                "title": title,
                "content": content,
                "published": bool(published),
                # Never pinned unless the caller says so; a public form
                # must not put a note on top of everyone's list.
                "pinned": bool(kwargs.pop("pinned", False)),
            }
            note = self.create(**note_data)

            # Emit signal: reports, followers, etc. can react
            note_created.send(current_app._get_current_object(), note=note, **kwargs)

            return note
        except Exception as exc:
            self.repository.session.rollback()
            raise exc
```

A note starts unpublished while a feature that reviews notes is installed, so a route, a command and a signal handler get the same answer.

---

## Example of an update

The same service lets an author change their own note. It validates, writes and returns the note, or raises `ValueError` with a message the route can flash, with no redirect and no template.

```python
# splent_feature_notes/services.py (excerpt)
    def change_own_note(self, note, user, *, title: str, content: str | None = None):
        """What an author may change about their own note.

        Never the published flag and never the pin: an author cannot
        publish past a review.
        """
        if note.user_id != user.id:
            raise ValueError("That note is not yours.")
        title = (title or "").strip()
        if not title:
            raise ValueError("Title is required.")
        try:
            note.title = title
            if content is not None:
                note.content = content
            self.repository.session.commit()
            return note
        except Exception:
            self.repository.session.rollback()
            raise
```

---

## Why services don't handle HTTP

A service is called from routes, signal handlers (no request context), CLI commands and tests (no browser). A service that returned `redirect(...)` could not serve a signal handler. Returning data lets each caller decide how to present it.

---

## Form helpers

For the common form POST pattern (validate, flash, redirect or re-render), the framework ships two helpers in `splent_framework.utils.form_helpers`.

```python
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


---

## Service locator

Features register services in `init_feature(app)`, so other features can find and refine them by name.

```python
# splent_feature_notes/__init__.py
from splent_framework.services.service_locator import register_service

def init_feature(app):
    register_service(app, "NotesService", NotesService)
```

Routes use them through `service_proxy`.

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
