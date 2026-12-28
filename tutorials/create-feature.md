---
layout: default
title: "3. Create a feature"
parent: Tutorials
nav_order: 3
permalink: /tutorials/create-feature
---

# Create a feature
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Build **splent_feature_notes**, a note-taking feature, and add it to your product.
{: .fs-5 .fw-300 }

---

## Prerequisites

You completed [Tutorial 2](/tutorials/exploring) and have `my_first_app` running. Run every `splent` command inside the CLI container.

---

## Step 1. Scaffold the feature

Deselect the product first. Step 7 needs no product selected.

```bash
splent product:deselect
```
{: .e2e-cli data-e2e="t3-deselect"}

Then create the feature.

```bash
splent feature:create splent-io/splent_feature_notes
```
{: .e2e-cli data-e2e="t3-create"}

```
  ✅ Feature 'splent-io/splent_feature_notes' created (full)
     /workspace/splent_feature_notes
     git  a repository on main, the scaffold its first commit (<hex>)
```
{: .e2e-expect}

The feature has three names.

| Name | Used |
|------|------|
| `splent-io/splent_feature_notes` | To create, add or release the feature |
| `splent_feature_notes` | In the other commands |
| `notes` | In the SPL's model and its constraints |

The feature is at `/workspace/splent_feature_notes/`.

```
splent_feature_notes/
├── pyproject.toml             # Package metadata + the feature contract
├── README.md                  # What the feature is, how to use, test and release it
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
            ├── commands.py        # CLI commands (a sample `hello`)
            ├── config.py          # Env vars read into app.config
            ├── signals.py         # Signals emitted / listened to
            ├── templates/         # Jinja2 templates
            ├── assets/            # JS (scripts.js and webpack.config.js)
            ├── translations/      # i18n catalogs
            ├── migrations/        # Alembic migrations
            │   └── env.py
            └── tests/
                ├── conftest.py
                ├── unit/
                ├── integration/
                ├── functional/
                ├── e2e/
                └── load/
```

Every file already has working boilerplate. The next steps replace some of it.

---

## Step 2. Define the model

Open `splent_feature_notes/src/splent_io/splent_feature_notes/models.py` in your editor and replace all of it with this. The path starts at your `splent_workspace` folder. In this and the next steps, always replace the whole file.

```python
from datetime import datetime

import pytz
from splent_framework.db import db


class Notes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(pytz.utc))

    user = db.relationship("User", backref=db.backref("notes", lazy=True))

    def __repr__(self):
        return f"<Notes {self.title}>"
```
{: .e2e-file data-path="splent_feature_notes/src/splent_io/splent_feature_notes/models.py"}

The foreign key `user.id` points at the `User` model of `splent_feature_auth`.

---

## Step 3. Add a custom query to the service

Replace `splent_feature_notes/src/splent_io/splent_feature_notes/services.py` with this. It adds `get_by_user()`, which returns the notes of one user.

```python
from splent_io.splent_feature_notes.repositories import NotesRepository
from splent_framework.services.BaseService import BaseService


class NotesService(BaseService):
    def __init__(self):
        super().__init__(NotesRepository())

    def get_by_user(self, user_id):
        return self.repository.get_by_column("user_id", user_id)
```
{: .e2e-file data-path="splent_feature_notes/src/splent_io/splent_feature_notes/services.py"}

`BaseService` already provides `create()`, `get_by_id()`, `update()`, `delete()` and `count()`.

---

## Step 4. Define the routes

Replace `splent_feature_notes/src/splent_io/splent_feature_notes/routes.py` with this.

```python
from flask import render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from splent_io.splent_feature_notes import notes_bp
from splent_io.splent_feature_notes.services import NotesService

notes_service = NotesService()


@notes_bp.route("/notes/", methods=["GET"])
@login_required
def index():
    notes = notes_service.get_by_user(current_user.id)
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

        notes_service.create(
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
    note = notes_service.get_or_404(note_id)
    if note.user_id != current_user.id:
        flash("Access denied.", "danger")
        return redirect(url_for("notes.index"))

    notes_service.delete(note_id)
    flash("Note deleted.", "success")
    return redirect(url_for("notes.index"))
```
{: .e2e-file data-path="splent_feature_notes/src/splent_io/splent_feature_notes/routes.py"}

---

## Step 5. Create the templates

Create `splent_feature_notes/src/splent_io/splent_feature_notes/templates/notes/index.html`.

```html
{% raw %}{% extends "base_template.html" %}

{% block title %}My Notes{% endblock %}

{% block content %}
<div class="container">
    <div class="d-flex justify-content-between align-items-center mb-4">
        <h1 class="h2">My Notes</h1>
        <a href="{{ url_for('notes.create') }}" class="btn btn-primary">New Note</a>
    </div>

    {% with messages = get_flashed_messages(with_categories=true) %}
        {% for category, message in messages %}
            <div class="alert alert-{{ category }}">{{ message }}</div>
        {% endfor %}
    {% endwith %}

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
                        <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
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
{% endblock %}

{% block scripts %}
{% endblock %}{% endraw %}
```
{: .e2e-file data-path="splent_feature_notes/src/splent_io/splent_feature_notes/templates/notes/index.html"}

Create `splent_feature_notes/src/splent_io/splent_feature_notes/templates/notes/create.html`.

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
        <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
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
{% endblock %}

{% block scripts %}
{% endblock %}{% endraw %}
```
{: .e2e-file data-path="splent_feature_notes/src/splent_io/splent_feature_notes/templates/notes/create.html"}

Every `POST` form needs the hidden `csrf_token` field. Without it the app answers **400 Bad Request**.

---

## Step 6. Register hooks

A hook adds content to a slot of another template. This one adds a **Notes** link to the sidebar of logged-in users. Replace `splent_feature_notes/src/splent_io/splent_feature_notes/hooks.py` with this.

```python
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template


def notes_sidebar_item():
    return render_template("hooks/sidebar_notes.html")


register_template_hook("layout.sidebar.authenticated.items", notes_sidebar_item)
```
{: .e2e-file data-path="splent_feature_notes/src/splent_io/splent_feature_notes/hooks.py"}

Create the hook template at `splent_feature_notes/src/splent_io/splent_feature_notes/templates/hooks/sidebar_notes.html`.

```html
{% raw %}<li class="sidebar-item {{ 'active' if request.endpoint and request.endpoint.startswith('notes.') else '' }}">
    <a class="sidebar-link" href="{{ url_for('notes.index') }}">
        <i class="align-middle" data-feather="file-text"></i> <span class="align-middle">Notes</span>
    </a>
</li>{% endraw %}
```
{: .e2e-file data-path="splent_feature_notes/src/splent_io/splent_feature_notes/templates/hooks/sidebar_notes.html"}

---

## Step 7. Integrate into the SPL

Notes uses auth's `user` table, so the SPL must say that `notes` depends on `auth`. That makes auth load and migrate first, and `product:validate` checks it. SPL commands need no product selected, and you deselected it in Step 1. Press **Y** when it asks.

```bash
splent spl:add-feature sample_splent_spl splent_feature_notes
```
{: .e2e-cli data-e2e="t3-spl-add"}

```
  Adding notes to sample_splent_spl

  Scanning for dependencies...

  Detected dependencies:
    notes => auth

  Add 'notes' to sample_splent_spl? [Y/n]: y

  sample_splent_spl came from the cache (.splent_cache/spls/sample_splent_spl@v4/sample_splent_spl.uvl), which is never edited.
  Created your working copy at splent_spl_sample_splent/ and changed it there. It now wins over the cache for every product that uses this line.

  ✅ Feature 'notes' added to sample_splent_spl.
     Model: splent_spl_sample_splent/sample_splent_spl.uvl
     Constraints: notes => auth
```
{: .e2e-expect}

The command found `db.ForeignKey("user.id")` in `models.py` and added `notes => auth`.

It changes your own copy of the model, in `splent_spl_sample_splent/`. Every command that reads `sample_splent_spl` uses that copy from now on. List its features.

```bash
splent spl:features sample_splent_spl
```
{: .e2e-cli data-e2e="t3-spl-features"}

`notes` appears in the list. Check its dependency.

```bash
splent spl:deps notes sample_splent_spl
```
{: .e2e-cli data-e2e="t3-spl-deps"}

```
SPL deps
SPL      : sample_splent_spl
UVL      : /workspace/splent_spl_sample_splent/sample_splent_spl.uvl
Features : 18

Dependencies of 'notes' (features it requires):
- auth
```
{: .e2e-expect}

Select the product again.

```bash
splent product:select my_first_app
```
{: .e2e-cli data-e2e="t3-select"}

---

## Step 8. Add the feature to the product

```bash
splent feature:add splent-io/splent_feature_notes
```
{: .e2e-cli data-e2e="t3-add"}

```
  notes added to features
    reinstalling in web container...
  done.
```
{: .e2e-expect}

The feature is now in the product's `pyproject.toml`, as editable, so the product uses the files you are working on.

---

## Step 9. Generate and apply the migration

```bash
splent db:migrate splent_feature_notes
```
{: .e2e-cli data-e2e="t3-migrate"}

After some log lines you see this. The revision ID is random.

```
INFO  [alembic.autogenerate.compare.tables] Detected added table 'notes'
Generating /workspace/my_first_app/features/splent_io/splent_feature_notes/src/splent_io/splent_feature_notes/migrations/versions/ee9262d3b6c0_splent_feature_notes.py ...  done
  📝 splent_feature_notes: new migration generated
```
{: .e2e-expect}

This only **generates** the migration. Check the status.

```bash
splent db:status
```
{: .e2e-cli data-e2e="t3-status"}

```
📊 Migration Status

  Feature                  Applied         Latest          Status
  -----------------------  --------------  --------------  ------------
  splent_feature_auth      auth0009_email  auth0009_email  ✔ synced
  splent_feature_notes     -               ee9262d3b6c0    ⚠ not applied
  splent_feature_profile   29f0c82ca134    29f0c82ca134    ✔ synced
  splent_feature_settings  settings0001    settings0001    ✔ synced

  1 feature(s) out of sync. Run 'splent db:upgrade' to apply pending migrations.
```
{: .e2e-expect}

**Apply** it.

```bash
splent db:upgrade
```
{: .e2e-cli data-e2e="t3-upgrade"}

The status is now synced.

```bash
splent db:status
```
{: .e2e-cli data-e2e="t3-status-synced"}

```
  splent_feature_notes     ee9262d3b6c0    ee9262d3b6c0    ✔ synced
```
{: .e2e-expect}

---

## Step 10. Verify in the browser

Open [http://localhost:5591/login](http://localhost:5591/login) (`splent product:port` prints the URL) and log in with the seeded test user.

- Email is `user1@example.com`
- Password is `1234`

You land on the public home page, which has no sidebar. Go to [http://localhost:5591/notes/](http://localhost:5591/notes/), whose sidebar lists **Notes**. Click **New Note** and save one. It appears with "Note created.". Delete it and you get "Note deleted.".

---

## Step 11. Inspect the composition

```bash
splent feature:xray
```
{: .e2e-cli data-e2e="t3-xray"}

It warns that the contract of `splent_feature_notes`, the list of what the feature provides and requires, is out of date.

```
  ⚠ 1 feature(s) with potentially stale contracts:
    - splent_feature_notes

  Update stale contracts now? [Y/n]:
```
{: .e2e-expect}

Press **Y** to update it.

```
    ✔ splent_feature_notes contract updated.
```
{: .e2e-expect}

Then it shows notes in the sidebar slot, next to profile.

```
  my_first_app (product layout)
      template: base_template.html
          ...
          hook: layout.sidebar.authenticated.items  ← splent_feature_profile, splent_feature_notes
          ...

  splent_feature_notes
          hook: layout.sidebar.authenticated.items  ← splent_feature_profile
```
{: .e2e-expect}

---

## Step 12. View the feature contract

```bash
splent feature:contract splent_feature_notes
```
{: .e2e-cli data-e2e="t3-contract"}

```
  feature:contract · splent_feature_notes
  ────────────────────────────────────────────────────────────
  🔍 Scanning source code…
  Inferred contract:

  [tool.splent.contract]
  archetype  = "full"

  [tool.splent.contract.provides]
  routes     = ["/notes/", "/notes/<int:note_id>/delete", "/notes/create"]
  blueprints = ["notes_bp"]
  models     = ["Notes"]
  commands   = ["hello"]
  hooks      = ["layout.sidebar.authenticated.items"]
  services   = ["NotesService"]
  signals    = []
  translations = []
  docker     = []

  [tool.splent.contract.requires]
  features   = ["auth"]
  features_optional = []
  env_vars   = []
  signals    = []

  [tool.splent.contract.extensible]
  services   = ["NotesService"]
  templates  = ["hooks/sidebar_notes.html", "notes/create.html", "notes/index.html"]
  models     = ["Notes"]
  hooks      = ["layout.sidebar.authenticated.items"]
  routes     = True

  ✅ Contract is already up to date.
```
{: .e2e-expect}

The contract lists what the feature provides, what it requires and what it lets other features extend.

> `commands = ["hello"]` is the sample command in `commands.py`. To remove it, delete the file and run `splent feature:contract splent_feature_notes --write`. `splent feature:clean splent_feature_notes` lists the unused stubs, and `--apply` deletes them.
{: .note }

---

## Next

Continue with Tutorial 4, [Testing](/tutorials/testing), to test the notes feature.
