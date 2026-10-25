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

A blueprint groups a feature's routes, templates and static assets into one unit that Flask registers at startup. Every feature creates exactly one, with `create_blueprint`, which adds template resolution and asset routes on top of Flask's.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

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

`create_blueprint(__name__)` takes the short name from the module path, `notes` for `splent_io.splent_feature_notes` and `notes_tags` for `splent_io.splent_feature_notes_tags`. Every `url_for("notes.index")` relies on it.

---

## Defining routes

Routes go in `routes.py` and handle HTTP only (parsing requests, rendering templates, flash messages, redirects). The logic lives in services.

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

## Forms and CSRF

The framework protects the whole product against CSRF (`CSRFManager`, step 20 of [application initialization](/framework/application-initialization#csrf-protection)). Every `POST`, `PUT`, `PATCH` and `DELETE` must carry a token, or it is rejected with **400 Bad Request** before the view runs. The route needs no change, the token goes in the template.

A plain HTML form sends it as a hidden field, with the Jinja global `csrf_token()`.

{% raw %}
```html
<form method="post" action="{{ url_for('notes.create') }}">
    <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
    ...
</form>
```
{% endraw %}

A Flask-WTF form renders the same field with `{% raw %}{{ form.hidden_tag() }}{% endraw %}`.

A `fetch` or other JavaScript request sends the token in the `X-CSRFToken` header. `splent_feature_courses` reads it from the hidden field of the page's form.

```javascript
fetch(url, {
    method: "POST",
    headers: { "X-CSRFToken": csrfField ? csrfField.value : "" },
    body: data,
});
```

An endpoint authenticated by something other than the session cookie, such as an API that takes a bearer token, can leave the check with `exempt` from `splent_framework.managers.csrf_manager`, called from `init_feature` or used as a decorator on the view. Never exempt a view a logged-in browser can reach.

```python
from splent_framework.managers.csrf_manager import exempt


def init_feature(app):
    exempt(api_bp, app)
```

`WTF_CSRF_ENABLED = False` turns the check off. The testing configuration does this, and `csrf_token()` then returns an empty string so templates still render.

---

## What the blueprint adds

### Template resolution

Without a `template_folder`, the blueprint uses `<package_dir>/templates/`. It finds its package directory through Python's module system, so it works for an editable feature and a pinned snapshot alike.

### Asset routes

If the package has an `assets/` directory, the blueprint registers one route with endpoint `assets`, so a template links a file with `url_for("notes.assets", subfolder="css", filename="notes.css")`.

| Route | Serves from |
|-------|-------------|
| `/<name>/<subfolder>/<path:filename>` | `assets/<subfolder>/`, where `subfolder` is `js`, `css`, `dist` or `vendor`, and `filename` may be a nested path such as `vendor/leaflet/images/marker.png` |

- Any other subfolder answers 404.
- Files are served as they are on disk, with the content type guessed from the extension (`application/octet-stream` when unknown), so a vendored font, image or SVG arrives intact.
- Path traversal protection covers nested paths, so the resolved file must stay inside `assets/<subfolder>/`.
- A file missing next to the imported package is also looked up in the working copy at the workspace root (`<WORKING_DIR>/<feature>/src/<org>/<feature>/assets/<subfolder>/`), with a debug line each time. That only matters for a pinned snapshot of a tag whose commit has no bundle, from before [`feature:release` committed it](/cli/feature/release#the-bundle): in development it serves the bundle compiled in the working copy. The forge CI and a production image have no working copy, so such a tag needs a patch release.
- Every URL `url_for` builds for the route carries `?v=<mtime>`, and a response whose version matches the file is cached for a year (see [Versioned assets](/framework/configuration#versioned-assets)).

Files that exist only to build the assets answer 404, as if they were not there, in development too.

| Never served | Examples |
|--------------|----------|
| Source maps | `*.map` |
| Bundler and tool configs | `webpack.config.*`, `rollup.config.*`, `vite.config.*`, `babel.config.*`, `postcss.config.*`, `tailwind.config.*`, `tsconfig*.json` |
| Package manifests and lock files | `package.json`, `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml` |
| Dotfiles and dependencies | any dotfile, anything under `node_modules/` |

A source map hands out the unminified source and the paths of the machine that built it, and a manifest says how the feature is put together. The answer is 404 rather than 403, so the route does not confirm what a feature keeps beside its assets. The files still travel in the package (the `MANIFEST.in` below ships `*.map` and `*.json`).

---

## MANIFEST.in

The served files must travel inside the built package, or a production image has none of them. `feature:create` scaffolds a `MANIFEST.in` that ships the whole `assets/` tree (not only `dist/`), the templates, the translations and the migrations. Keep it.

```
recursive-include src/<org>/<feature>/assets *.css *.js *.map *.json
recursive-include src/<org>/<feature>/assets *.svg *.png *.jpg *.jpeg *.gif *.webp *.ico
recursive-include src/<org>/<feature>/assets *.woff *.woff2 *.ttf *.eot
recursive-include src/<org>/<feature>/assets/dist *.LICENSE.txt
prune src/<org>/<feature>/assets/node_modules
recursive-include src/<org>/<feature>/templates *.html
recursive-include src/<org>/<feature>/translations *.mo *.po *.pot
recursive-include src/<org>/<feature>/migrations *.py *.ini *.mako
```

Shipping `assets/dist` alone leaves out every stylesheet in `assets/css` and every library in `assets/vendor`. Development still looks fine, since it reads the files off disk, but the production image comes up unstyled. The `*.LICENSE.txt` beside a production bundle holds the licenses webpack took out of it, and the bundle's first line points to it. [`feature:sync-template`](/cli/feature/sync-template) brings that line to a feature scaffolded before it.

---

## See also

- [Services](/framework/architecture-layers/services). The layer routes delegate to
- [Feature anatomy](/foundations/feature-anatomy). File structure of a feature
