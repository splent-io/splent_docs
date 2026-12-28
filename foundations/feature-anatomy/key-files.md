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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

What each file of a feature does, with `notes`, a typical full feature, as the example. [Directory structure](/foundations/feature-anatomy/directory-structure) shows the whole tree.

## `__init__.py`

Defines the blueprint and registers services. The framework calls `init_feature` when the feature loads.

```python
# splent_feature_notes/__init__.py
from splent_framework.blueprints.base_blueprint import create_blueprint
from splent_framework.services.service_locator import register_service
from splent_io.splent_feature_notes.services import NotesService

notes_bp = create_blueprint(__name__)

def init_feature(app):
    register_service(app, "NotesService", NotesService)

def inject_context_vars(app):
    return {}
```

---

## `config.py`

Puts environment variables into `app.config`. `setdefault` keeps whatever your product already set.

```python
import os


def inject_config(app):
    app.config.setdefault("NOTES_PATH", os.getenv("NOTES_PATH", "notes"))
    app.config.setdefault("NOTES_PAGE_SIZE", int(os.getenv("NOTES_PAGE_SIZE", "20")))
    app.config.setdefault(
        "NOTES_NAV",
        os.getenv("NOTES_NAV", "1").strip().lower() in ("1", "true", "yes", "on"),
    )
```

Declare the same keys and defaults in the feature's `pyproject.toml`, as [Feature settings](/foundations/feature-settings) shows.

{: .important }
> Without `config.py`, variables read with `os.getenv()` are invisible to the framework. [`feature:inject-config`](/cli/feature/inject-config) generates it.

---

## `models.py`

SQLAlchemy models. A model imports models only from features [this one depends on](/foundations/feature-anatomy/contract#dependency-rules).

```python
from splent_framework.db import db

class Notes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(256), nullable=False)
    content = db.Column(db.Text, nullable=False)
    published = db.Column(db.Boolean, default=False)
```

---

## `services.py`

Business logic, on [`BaseService`](/framework/architecture-layers/services). It may emit signals for other features.

```python
from splent_framework.services.BaseService import BaseService

class NotesService(BaseService):
    def __init__(self, notes_repository=None):
        super().__init__(notes_repository or NotesRepository())

    def published(self):
        return self.repository.get_published()

    def publish(self, note_id):
        return self.update(note_id, published=True)
```

---

## `repositories.py`

Data access, one [repository](/framework/architecture-layers/repositories) per model.

```python
from splent_framework.repositories.BaseRepository import BaseRepository
from splent_io.splent_feature_notes.models import Notes

class NotesRepository(BaseRepository):
    def __init__(self):
        super().__init__(Notes)

    def get_published(self):
        return self.model.query.filter_by(published=True).all()
```

---

## `routes.py`

Flask routes. They handle HTTP and delegate logic to services, resolved with `service_proxy`.

```python
from splent_io.splent_feature_notes import notes_bp
from splent_framework.services.service_locator import service_proxy

notes_service = service_proxy("NotesService")

@notes_bp.route("/notes/", methods=["GET"])
def index():
    ...
```

---

## `hooks.py`

Registers the HTML this feature puts into named slots. A callback under a name no template renders shows nowhere. See [Template hooks](/foundations/extensibility/template-hooks).

```python
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template


def notes_sidebar_item():
    return render_template("hooks/sidebar_notes.html")


register_template_hook("layout.sidebar.authenticated.items", notes_sidebar_item)
```

---

## `commands.py`

Commands run as `splent feature:<name> <command>`, here `splent feature:notes export-notes`. They run inside the selected product's app, so they reach its database directly.

```python
import click

from splent_io.splent_feature_notes.models import Notes


@click.command("export-notes")
def export_notes():
    """Print every note of the active product as JSON lines."""
    notes = Notes.query.order_by(Notes.id).all()
    ...


cli_commands = [export_notes, purge_drafts]
```

---

## `signals.py`

Listens to signals from features this one depends on, by name, without importing the producer. If the producer is not installed, the handler never fires. See [Signals](/foundations/feature-lifecycle/signals).

```python
# splent_feature_reports/signals.py
from splent_framework.signals.signal_utils import connect_signal


@connect_signal("note-created", "splent_feature_reports")
def on_note_created(sender, note, **kwargs):
    ...  # count the note in today's report
```

---

## `decorators.py`

Decorators that other features import. The import makes the dependency visible to `product:validate`.

```python
from functools import wraps

from flask import abort
from splent_framework.params import param


def public_index_only(view):
    """Answer 404 when the product keeps its notes index private."""
    @wraps(view)
    def wrapper(*args, **kwargs):
        if not param("notes", "NOTES_PUBLIC_INDEX"):
            abort(404)
        return view(*args, **kwargs)
    return wrapper

# Other features: from splent_io.splent_feature_notes.decorators import public_index_only
```

---

## `seeders.py`

Seeds development and test data. See [Seeders](/framework/architecture-layers/seeders).

```python
from splent_framework.seeders.BaseSeeder import BaseSeeder
from splent_io.splent_feature_notes.models import Notes

class NotesSeeder(BaseSeeder):
    def run(self):
        self.seed([Notes(title="Welcome", content="Your first note.", published=True)])
```

---

## `migrations/`

Alembic migrations of this feature only, tracked in its own `alembic_<feature>` version table. `splent db:migrate` generates them and `splent db:upgrade` applies them.
