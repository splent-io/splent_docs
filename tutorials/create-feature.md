---
layout: default
title: "3. Create a feature"
parent: Tutorials
nav_order: 3
permalink: /tutorials/create-feature
---

# Create a feature
{: .no_toc }

Build **splent_feature_notes** from scratch -- a note-taking feature with models, services, routes, templates, hooks, and UVL integration.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Prerequisites

You completed [Tutorial 2](/tutorials/exploring) and have `my_first_app` running with auth, public, redis, and profile.

---

## Step 1 -- Scaffold the feature

First, deselect the product (feature creation happens at workspace level):

```bash
splent product:deselect
```

Then create the feature:

```bash
splent feature:create splent-io/splent_feature_notes
```

This generates a full feature scaffold at `/workspace/splent_feature_notes/`:

```
splent_feature_notes/
├── pyproject.toml
└── src/
    └── splent_io/
        └── splent_feature_notes/
            ├── __init__.py        # Blueprint + init_feature()
            ├── models.py          # SQLAlchemy models
            ├── repositories.py    # Data access layer
            ├── services.py        # Business logic
            ├── routes.py          # URL endpoints
            ├── hooks.py           # Template hook registrations
            ├── seeders.py         # Test data seeders
            ├── forms.py           # WTForms definitions
            ├── templates/         # Jinja2 templates
            ├── assets/            # JS and CSS
            ├── migrations/        # Alembic migrations
            │   └── env.py
            └── tests/
                ├── conftest.py
                ├── unit/
                ├── integration/
                ├── functional/
                └── e2e/
```

Every file has working boilerplate. You will now fill in the real logic.

---

## Step 2 -- Define the model

Edit `splent_feature_notes/src/splent_io/splent_feature_notes/models.py`:

```python
from datetime import datetime

import pytz
from splent_framework.db import db


class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(pytz.utc))

    user = db.relationship("User", backref=db.backref("notes", lazy=True))

    def __repr__(self):
        return f"<Note {self.title}>"
```

The foreign key `user.id` references the `User` model from `splent_feature_auth`. This cross-feature dependency is why UVL constraints matter -- they guarantee auth is migrated before notes.

---

## Step 3 -- Define the repository

Edit `splent_feature_notes/src/splent_io/splent_feature_notes/repositories.py`:

```python
from splent_io.splent_feature_notes.models import Note
from splent_framework.repositories.BaseRepository import BaseRepository


class NoteRepository(BaseRepository):
    def __init__(self):
        super().__init__(Note)
```

`BaseRepository` provides `create()`, `get_by_id()`, `get_by_column()`, `update()`, `delete()`, and `count()` out of the box. The `get_by_column()` method is what you will use to filter notes by user.

---

## Step 4 -- Define the service

Edit `splent_feature_notes/src/splent_io/splent_feature_notes/services.py`:

```python
from splent_io.splent_feature_notes.repositories import NoteRepository
from splent_framework.services.BaseService import BaseService


class NoteService(BaseService):
    def __init__(self):
        super().__init__(NoteRepository())

    def get_by_user(self, user_id):
        return self.repository.get_by_column("user_id", user_id)
```

`BaseService` delegates to the repository and provides `create()`, `get_by_id()`, `update()`, `delete()`, and `count()`. You only add methods for domain-specific queries.

---

## Step 5 -- Define the routes

Edit `splent_feature_notes/src/splent_io/splent_feature_notes/routes.py`:

```python
from flask import render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from splent_io.splent_feature_notes import notes_bp
from splent_io.splent_feature_notes.services import NoteService

note_service = NoteService()


@notes_bp.route("/notes/", methods=["GET"])
@login_required
def index():
    notes = note_service.get_by_user(current_user.id)
    return render_template("notes/index.html", notes=notes)


@notes_bp.route("/notes/create", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not title:
            flash("Title is required.", "danger")
            return render_template("notes/create.html")

        note_service.create(
            user_id=current_user.id,
            title=title,
            content=content,
        )
        flash("Note created.", "success")
        return redirect(url_for("notes.index"))

    return render_template("notes/create.html")


@notes_bp.route("/notes/<int:note_id>/delete", methods=["POST"])
@login_required
def delete(note_id):
    note = note_service.get_or_404(note_id)
    if note.user_id != current_user.id:
        flash("Access denied.", "danger")
        return redirect(url_for("notes.index"))

    note_service.delete(note_id)
    flash("Note deleted.", "success")
    return redirect(url_for("notes.index"))
```

---

## Step 6 -- Update the blueprint

Edit `splent_feature_notes/src/splent_io/splent_feature_notes/__init__.py`:

```python
from splent_framework.blueprints.base_blueprint import BaseBlueprint

notes_bp = BaseBlueprint("notes", __name__, template_folder="templates")


def init_feature(app):
    pass


def inject_context_vars(app):
    return {}
```

The `init_feature()` function is called during Flask startup. For notes, there is nothing to initialize, but the function must exist. `inject_context_vars()` lets you inject variables into every Jinja template -- leave it empty for now.

---

## Step 7 -- Create the templates

Create `splent_feature_notes/src/splent_io/splent_feature_notes/templates/notes/index.html`:

```html
{% raw %}{% extends "base_template.html" %}

{% block title %}My Notes{% endblock %}

{% block content %}
<div class="container">
    <div class="d-flex justify-content-between align-items-center mb-4">
        <h1 class="h2">My Notes</h1>
        <a href="{{ url_for('notes.create') }}" class="btn btn-primary">New Note</a>
    </div>

    {% if notes %}
        <div class="list-group">
            {% for note in notes %}
            <div class="list-group-item">
                <div class="d-flex justify-content-between align-items-start">
                    <div>
                        <h5 class="mb-1">{{ note.title }}</h5>
                        <p class="mb-1 text-muted">{{ note.content or "No content" }}</p>
                        <small class="text-muted">{{ note.created_at.strftime('%Y-%m-%d %H:%M') }}</small>
                    </div>
                    <form method="POST" action="{{ url_for('notes.delete', note_id=note.id) }}">
                        <button type="submit" class="btn btn-sm btn-outline-danger">Delete</button>
                    </form>
                </div>
            </div>
            {% endfor %}
        </div>
    {% else %}
        <p class="text-muted">No notes yet. Create your first one.</p>
    {% endif %}
</div>
{% endblock %}{% endraw %}
```

Create `splent_feature_notes/src/splent_io/splent_feature_notes/templates/notes/create.html`:

```html
{% raw %}{% extends "base_template.html" %}

{% block title %}New Note{% endblock %}

{% block content %}
<div class="container">
    <h1 class="h2 mb-3">New Note</h1>

    {% with messages = get_flashed_messages(with_categories=true) %}
        {% if messages %}
            {% for category, message in messages %}
                <div class="alert alert-{{ category }}">{{ message }}</div>
            {% endfor %}
        {% endif %}
    {% endwith %}

    <form method="POST" action="{{ url_for('notes.create') }}">
        <div class="mb-3">
            <label for="title" class="form-label">Title</label>
            <input type="text" class="form-control" id="title" name="title" required>
        </div>
        <div class="mb-3">
            <label for="content" class="form-label">Content</label>
            <textarea class="form-control" id="content" name="content" rows="5"></textarea>
        </div>
        <a href="{{ url_for('notes.index') }}" class="btn btn-secondary me-2">Cancel</a>
        <button type="submit" class="btn btn-primary">Save</button>
    </form>
</div>
{% endblock %}{% endraw %}
```

---

## Step 8 -- Register hooks

Edit `splent_feature_notes/src/splent_io/splent_feature_notes/hooks.py`:

```python
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template


def notes_sidebar_item():
    return render_template("hooks/sidebar_notes.html")


register_template_hook("layout.sidebar.authenticated.items", notes_sidebar_item)
```

Create the hook template at `splent_feature_notes/src/splent_io/splent_feature_notes/templates/hooks/sidebar_notes.html`:

```html
{% raw %}<li class="nav-item">
    <a class="nav-link" href="{{ url_for('notes.index') }}">
        <i class="bi bi-journal-text"></i> Notes
    </a>
</li>{% endraw %}
```

This registers a sidebar link that appears for authenticated users. The hook name `layout.sidebar.authenticated.items` is a product layout extension point -- any feature can register items into it.

---

## Step 9 -- Integrate into the SPL

Your feature imports `User` from auth (the FK), so the SPL needs to know that `notes` depends on `auth`. Without this constraint, `product:validate` would not enforce the dependency and `feature:order` could load notes before auth.

First, deselect the product (SPL commands require detached mode):

```bash
splent product:deselect
```

Now run `spl:fix` to auto-detect the missing constraint from your code:

```bash
splent spl:fix sample_splent_spl
```

```
  splent_feature_notes imports splent_feature_auth
    → constraint "notes => auth" not in UVL
    Add it? [Y/n]: y
    ✅ Added: notes => auth

  1 constraint(s) added.
```

`spl:fix` scanned the source code of all features declared in the SPL, found that `splent_feature_notes` imports from `splent_feature_auth`, and offered to add the constraint.

Verify the result:

```bash
splent spl:features sample_splent_spl
```

```
  - auth
  - confirmemail
  - mail
  - notes          ← your new feature
  - profile
  - public
  - redis
  - reset
  - sample_splent_spl  (root)
```

Check the dependency:

```bash
splent spl:deps notes sample_splent_spl
```

```
  Dependencies of 'notes' (features it requires):
  - auth
```

{: .note }
> You can also edit the UVL file manually at `splent_catalog/sample_splent_spl/sample_splent_spl.uvl`. Add `notes` as an optional feature with `{org 'splent-io', package 'splent_feature_notes'}` and the constraint `notes => auth`. `spl:fix` does this automatically.

Now re-select the product:

```bash
splent product:select my_first_app
```

---

## Step 10 -- Add the feature to the product

```bash
splent feature:add splent-io/splent_feature_notes
```

This declares the feature in `pyproject.toml` and creates the symlink in `my_first_app/features/splent_io/`. Since the feature lives at workspace root (editable mode), the symlink points directly there.

---

## Step 11 -- Generate and apply the migration

```bash
splent db:migrate splent_feature_notes
```

SPLENT auto-detects which tables belong to the feature by scanning the imported models. You should see:

```
Detected added table 'note'
📝 splent_feature_notes: new migration generated
✅ splent_feature_notes → a35d10f0157f
```

Check the migration status:

```bash
splent db:status
```

```
  splent_feature_notes      a35d10f0157f    a35d10f0157f    ✔ synced
```

The migration ran in UVL order — auth's tables were already in place, so the `user.id` foreign key resolved correctly.

---

## Step 12 -- Restart and verify

```bash
splent product:run --dev
```

Open the browser. You will see **Notes** in the sidebar. Click it, create a note, verify it appears in the list. The feature is fully integrated.

---

## Step 13 -- Inspect the composition

```bash
splent feature:xray
```

The notes feature now appears in the composition map with its routes (`/notes/`, `/notes/create`, `/notes/<id>/delete`), its model (`Note`), and its hook registration (`layout.sidebar.authenticated.items`).

---

## Step 14 -- View the feature contract

```bash
splent feature:contract splent_feature_notes
```

This auto-infers and displays the feature's contract: which models it provides, which models it depends on (User from auth), which hooks it registers, and which routes it exposes. Contracts are the formal interface between features.

---

## What you learned

| Concept | Summary |
|---------|---------|
| **Scaffold** | `feature:create` generates a complete feature package |
| **Model** | Standard SQLAlchemy models with `db.Model`, cross-feature FKs are valid |
| **Repository** | Extends `BaseRepository` for data access (CRUD + custom queries) |
| **Service** | Extends `BaseService` for business logic, delegates to repository |
| **Routes** | Standard Flask routes on a `BaseBlueprint`, use `@login_required` from auth |
| **Hooks** | `register_template_hook()` injects content into product layout extension points |
| **UVL** | Features and constraints are declared in the SPL's `.uvl` file |
| **Migration** | `db:migrate` generates, `db:upgrade` applies, UVL order ensures FK safety |

---

## Next

[Tutorial 4: Testing](/tutorials/testing) -- write unit, integration, and functional tests for the notes feature.
