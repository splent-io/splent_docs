---
layout: default
title: "6. Extend with refinement"
parent: Tutorials
nav_order: 6
permalink: /tutorials/refinement
---

# Extend with refinement
{: .no_toc }

Create `splent_feature_notes_tags` -- a refinement feature that adds tags to notes without forking the original feature.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Prerequisites

You have completed [Tutorial 5 -- Release and deploy](/tutorials/release-deploy). You are inside the CLI container with `my_first_app` selected and `splent_feature_notes` in the product.

```
(my_first_app) /workspace$
```

{: .important }
> If you removed `splent_feature_notes` during Tutorial 5 (to skip the release or to deploy without it), add it back before continuing:
> ```bash
> splent feature:add splent-io/splent_feature_notes
> ```

---

## The problem

You want to add tags to notes: a `tags` column on the `Notes` model, a service method to filter by tag, and a route to display tagged notes. But you do not want to fork `splent_feature_notes` -- other products use it as-is and your changes are specific to `my_first_app`.

SPLENT's refinement system solves this. A refinement feature declares what it overrides and extends in a base feature. The framework applies these changes at startup -- the base feature's source code is never modified.

---

## Step 1 -- Scaffold the refinement feature

Deselect the product first (scaffolding happens at workspace level), then create the feature:

```bash
splent product:deselect
splent feature:create splent-io/splent_feature_notes_tags
```

This creates the standard feature skeleton at `/workspace/splent_feature_notes_tags/`.

---

## Step 2 -- Declare the refinement in pyproject.toml

Open `splent_feature_notes_tags/pyproject.toml` and add the refinement section. This tells the framework what you intend to override and extend:

```toml
[tool.splent.refinement]
refines = "splent_feature_notes"

[tool.splent.refinement.extends]
models = [{ target = "Notes", mixin = "NoteTagsMixin" }]

[tool.splent.refinement.overrides]
services = [{ target = "NotesService", replacement = "NotesServiceWithTags" }]
```

Three things happen at startup when the framework reads this:

1. **Model extension**: The `NoteTagsMixin` class is applied to the existing `Notes` model, adding new columns without altering the base feature's `models.py`.
2. **Service override**: `NotesServiceWithTags` replaces `NotesService` in the service locator, so every route that looks up `NotesService` gets your enhanced version.
3. **Validation**: The framework checks that `Notes` and `NotesService` actually exist in the base feature's contract.

---

## Step 3 -- Write the model mixin

Create `splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/models.py`:

```python
from splent_framework.db import db


class NoteTagsMixin:
    """Mixin applied to the Notes model at startup.

    Adds a comma-separated tags column. The base Notes model is not modified --
    this mixin is injected by the refinement system via apply_model_mixin().
    """

    tags = db.Column(db.String(500), nullable=True, default="")

    def get_tags_list(self):
        """Return tags as a Python list."""
        if not self.tags:
            return []
        return [t.strip() for t in self.tags.split(",") if t.strip()]

    def has_tag(self, tag):
        return tag.lower() in [t.lower() for t in self.get_tags_list()]
```

The `tags` column and the two methods will be injected into the `Notes` class. Existing code that queries `Notes` continues to work -- tags is nullable and defaults to empty.

---

## Step 4 -- Write the service override

Create `splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/services.py`:

```python
from sqlalchemy import select

from splent_framework.db import db
from splent_framework.services.service_locator import get_service_class


class NotesServiceWithTags:
    """Extends NotesService with tag-based queries.

    Inherits from the base NotesService at runtime (resolved from the service
    locator) so it picks up all existing methods.
    """

    def __init__(self, repository):
        super().__init__(repository)

    def get_by_tag(self, user_id, tag):
        """Return all notes for a user that contain the given tag."""
        Notes = self.repository.model
        stmt = (
            select(Notes)
            .where(Notes.user_id == user_id)
            .where(Notes.tags.ilike(f"%{tag}%"))
        )
        return list(db.session.scalars(stmt).all())

    def get_all_tags(self, user_id):
        """Return a sorted list of unique tags across all notes for a user."""
        Notes = self.repository.model
        stmt = select(Notes.tags).where(Notes.user_id == user_id).where(Notes.tags != "")
        rows = db.session.scalars(stmt).all()
        tags = set()
        for row in rows:
            for tag in row.split(","):
                tag = tag.strip()
                if tag:
                    tags.add(tag)
        return sorted(tags)

    def create(self, **kwargs):
        """Normalize tags before creating."""
        if "tags" in kwargs and kwargs["tags"]:
            kwargs["tags"] = ", ".join(
                t.strip() for t in kwargs["tags"].split(",") if t.strip()
            )
        return super().create(**kwargs)
```

Now register both the mixin and the service in `__init__.py`. Edit `splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/__init__.py`:

```python
from splent_framework.blueprints.base_blueprint import BaseBlueprint
from splent_framework.refinement.model_extender import apply_model_mixin
from splent_framework.services.service_locator import get_service_class, register_service

from .models import NoteTagsMixin
from .services import NotesServiceWithTags

notes_tags_bp = BaseBlueprint(
    "notes_tags",
    __name__,
    url_prefix="/notes",
)


def init_feature(app):
    # 1. Extend the Notes model with the tags mixin
    apply_model_mixin("Notes", NoteTagsMixin)

    # 2. Make NotesServiceWithTags inherit from the base NotesService at runtime
    BaseNotesService = get_service_class(app, "NotesService")
    NotesServiceWithTags.__bases__ = (BaseNotesService,)

    # 3. Override the service in the locator -- all consumers now get our version
    register_service(app, "NotesService", NotesServiceWithTags)
```

The key technique here: `NotesServiceWithTags.__bases__` is set at runtime to inherit from whatever `NotesService` is currently registered. This means you do not need to import the base feature directly -- the service locator resolves it.

---

## Step 5 -- Add the tag filter route

Edit `splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/routes.py`:

```python
from flask import render_template
from flask_login import current_user, login_required

from splent_framework.services.service_locator import get_service_class

from . import notes_tags_bp


@notes_tags_bp.route("/tag/<string:tag>")
@login_required
def by_tag(tag):
    """Show all notes with a given tag."""
    svc_cls = get_service_class(notes_tags_bp, "NotesService")
    svc = svc_cls(current_user)
    notes = svc.get_by_tag(current_user.id, tag)
    all_tags = svc.get_all_tags(current_user.id)
    return render_template(
        "notes/by_tag.html",
        notes=notes,
        current_tag=tag,
        all_tags=all_tags,
    )
```

Create the template at `splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/templates/notes/by_tag.html`:

```html
{% raw %}{% extends "layout.html" %}

{% block content %}
<h1>Notes tagged "{{ current_tag }}"</h1>

<div class="tag-cloud">
  {% for tag in all_tags %}
    <a href="{{ url_for('notes_tags.by_tag', tag=tag) }}"
       class="badge {% if tag == current_tag %}badge-primary{% else %}badge-secondary{% endif %}">
      {{ tag }}
    </a>
  {% endfor %}
</div>

<div class="notes-list">
  {% for note in notes %}
    <div class="note-card">
      <h3>{{ note.title }}</h3>
      <p>{{ note.body | truncate(200) }}</p>
      {% for t in note.get_tags_list() %}
        <span class="badge badge-light">{{ t }}</span>
      {% endfor %}
    </div>
  {% empty %}
    <p>No notes with this tag.</p>
  {% endfor %}
</div>
{% endblock %}{% endraw %}
```

---

## Step 6 -- Write the migration

Refinement features that add columns need their own migration. Generate it:

```bash
splent product:select my_first_app
splent feature:add splent-io/splent_feature_notes_tags
splent db:migrate splent_feature_notes_tags -m "add tags column to note"
```

The generated migration will contain:

```python
def upgrade():
    op.add_column("note", sa.Column("tags", sa.String(500), nullable=True))


def downgrade():
    op.drop_column("note", "tags")
```

Apply it:

```bash
splent db:upgrade
```

---

## Step 7 -- Update the UVL model

The SPL's UVL file needs to know that `notes_tags` requires `notes`. Open your SPL's UVL file (in `splent_catalog/`) and add the constraint:

```
features
    ...
    notes_tags
        ...

constraints
    notes_tags => notes
```

Then validate:

```bash
splent product:validate
```

```
  UVL constraints:    PASS
  Feature contracts:  PASS
  Missing features:   0

  Product is valid.
```

---

## Step 8 -- Verify the refinement

```bash
splent feature:xray --validate
```

This shows the refinement registry -- which features refine which, what models are extended, and what services are overridden:

```
  feature:xray -- my_first_app (validate mode)
  ──────────────────────────────────────────────

  Refinements:
    splent_feature_notes_tags
      refines: splent_feature_notes
      extends:
        model Notes <- NoteTagsMixin (tags, get_tags_list, has_tag)
      overrides:
        service NotesService -> NotesServiceWithTags

  Validation: PASS
```

---

## Step 9 -- Test in the browser

```bash
splent product:run --dev
```

Open `http://localhost:5269/notes/create`. You should see a tags field in the note form. Create a note with tags `work, important`. Then visit `http://localhost:5269/notes/tag/work` -- you should see only notes tagged "work".

---

## Step 10 -- Test the uninstall cycle

Refinements are fully reversible. Roll back the migration, then remove the feature:

```bash
splent db:rollback splent_feature_notes_tags
```

This drops the `tags` column from the `note` table.

```bash
splent feature:remove splent_feature_notes_tags
```

This unlinks the feature from the product's `pyproject.toml` and removes the symlink.

Verify the cleanup is complete:

```bash
splent product:validate
```

The product is valid again without notes_tags. The `Notes` model has no `tags` column, and `NotesService` is back to its original implementation.

---

## What you learned

| Concept | What it means |
|---------|---------------|
| **Refinement** | A feature that extends another without modifying its source code |
| **Model mixin** | `apply_model_mixin()` injects columns and methods into existing SQLAlchemy models |
| **Service override** | `register_service()` replaces a service class in the locator -- all consumers get the new version |
| **Runtime inheritance** | Setting `__bases__` at startup lets the override inherit from the base without a static import |
| **UVL constraint** | `notes_tags => notes` ensures the dependency is formally declared and validated |
| **Reversible uninstall** | `db:rollback` + `feature:remove` cleanly undoes everything |

---

## Next

[Tutorial 7 -- Frontend refinement](/tutorials/frontend-refinement): override templates, replace hooks, and add custom JavaScript -- the frontend side of the refinement system.
