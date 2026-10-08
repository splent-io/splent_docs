---
layout: default
title: Blueprints
parent: Architecture layers
grand_parent: SPLENT Framework
permalink: /framework/architecture-layers/blueprints
nav_order: 1
---

# Blueprints
{: .no_toc }

Blueprints define HTTP routes and serve frontend assets. Every feature creates exactly one.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## What they do

A blueprint groups all routes, templates, and static assets for a feature into one unit that Flask can register at startup. SPLENT's `create_blueprint` adds automatic template resolution and asset routing on top.

---

## Creating a blueprint

Create it in your feature's `__init__.py`.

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

`create_blueprint(__name__)` infers the short name from the module path.
- `splent_io.splent_feature_notes` → `notes`
- `splent_io.splent_feature_notes_tags` → `notes_tags`

---

## Defining routes

Routes go in `routes.py`. They handle HTTP only (parsing requests, rendering templates, flash messages, redirects). All logic is delegated to services.

```python
# splent_feature_notes/routes.py
from flask import render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from splent_io.splent_feature_notes import notes_bp
from splent_framework.services.service_locator import service_proxy

notes_service = service_proxy("NotesService")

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
        notes_service.create(user_id=current_user.id, title=title, content=content)
        flash("Note created.", "success")
        return redirect(url_for("notes.index"))
    return render_template("notes/create.html")
```

---

## Automatic features

### Template resolution

If you don't specify `template_folder`, the blueprint resolves it to `<package_dir>/templates/` automatically.

### Asset routes

If the package has an `assets/` directory, one route is registered automatically, with endpoint `assets`, so a template links a file with `url_for("notes.assets", subfolder="css", filename="notes.css")`.

| Route | Serves from |
|-------|-------------|
| `/<name>/<subfolder>/<filename>` | `assets/<subfolder>/`, where `subfolder` is `js`, `css`, `dist` or `vendor` |

Any other subfolder answers 404. Assets are served with path traversal protection. For an editable feature, a compiled file missing next to the imported package is also looked up in the feature's `assets/` at the workspace root.

### Package resolution

The blueprint resolves its physical directory via Python's module system, so it works whether the feature is installed as editable or as a pinned snapshot.

---

## MANIFEST.in

Use this rule to include compiled assets in the package distribution.

```
recursive-include src/<org>/<feature>/assets/dist *.js *.css *.map
```

---

## See also

- [Services](/framework/architecture-layers/services). The layer routes delegate to
- [Feature anatomy](/foundations/feature-anatomy). File structure of a feature
