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

## Forms and CSRF

The framework turns on CSRF protection for the whole product (`CSRFManager`, step 17 of [application initialization](/framework/application-initialization#csrf-protection)). Every `POST`, `PUT`, `PATCH` and `DELETE` must carry a token. A request without one is rejected with **400 Bad Request** before the view runs, so the route above needs no change. The token goes in the template.

A plain HTML form sends it as a hidden field. `csrf_token()` is a Jinja global.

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

An endpoint that is authenticated by something other than the session cookie, such as an API that takes a bearer token, can be taken out of the check with `exempt` from `splent_framework.managers.csrf_manager`. Call it from `init_feature`, or use it as a decorator on the view. Never exempt a view a logged-in browser can reach.

```python
from splent_framework.managers.csrf_manager import exempt


def init_feature(app):
    exempt(api_bp, app)
```

`WTF_CSRF_ENABLED = False` turns the check off. The testing configuration does this, and `csrf_token()` then returns an empty string so templates still render.

---

## Automatic features

### Template resolution

If you don't specify `template_folder`, the blueprint resolves it to `<package_dir>/templates/` automatically.

### Asset routes

If the package has an `assets/` directory, one route is registered automatically, with endpoint `assets`, so a template links a file with `url_for("notes.assets", subfolder="css", filename="notes.css")`.

| Route | Serves from |
|-------|-------------|
| `/<name>/<subfolder>/<path:filename>` | `assets/<subfolder>/`, where `subfolder` is `js`, `css`, `dist` or `vendor`, and `filename` may be a nested path such as `vendor/leaflet/images/marker.png` |

Any other subfolder answers 404. Assets are served with path traversal protection. Files are served as they are on disk, with the content type guessed from the extension (`application/octet-stream` when it is unknown), so a vendored font, image or SVG arrives intact. Path traversal protection applies to nested paths too, so the resolved file must stay inside `assets/<subfolder>/`. A file missing next to the imported package is also looked up in the working copy at the workspace root (`<WORKING_DIR>/<feature>/src/<org>/<feature>/assets/<subfolder>/`). For an editable feature that is the same place, so this only matters for a pinned snapshot. Its compiled `dist/` is gitignored and never built, so in development the snapshot serves the bundle compiled in the working copy. Each time this happens a debug line is logged.

Files that exist only to build the assets are never served. The route answers 404, as if they were not there, for a source map (`*.map`), a bundler or tool config (`webpack.config.*`, `rollup.config.*`, `vite.config.*`, `babel.config.*`, `postcss.config.*`, `tailwind.config.*`, `tsconfig*.json`), a package manifest or lock file (`package.json`, `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`), any dotfile, and anything under a `node_modules/` directory. A source map hands out the unminified source and the paths of the machine that built it, and a manifest says how the feature is put together. The answer is 404 rather than 403, so the route does not confirm what a feature keeps beside its assets. The rule holds in development too, and bundles and every other asset are served as before. The files still travel in the package (the `MANIFEST.in` below ships `*.map` and `*.json`), so a feature needs no change.

Every URL that `url_for` builds for this route carries `?v=<mtime>`, the modification time of the file, and a response whose version matches the file is cached by the browser for a year (see [Versioned assets](/framework/configuration#versioned-assets)). A template links an asset with plain `url_for` and gets both.

### Package resolution

The blueprint resolves its physical directory via Python's module system, so it works whether the feature is installed as editable or as a pinned snapshot.

---

## MANIFEST.in

The served files must travel inside the built package, or a production image has none of them. `feature:create` scaffolds a `MANIFEST.in` that ships the whole `assets/` tree (not only `dist/`), the templates, the translations and the migrations. Keep it. These are its include lines.

```
recursive-include src/<org>/<feature>/assets *.css *.js *.map *.json
recursive-include src/<org>/<feature>/assets *.svg *.png *.jpg *.jpeg *.gif *.webp *.ico
recursive-include src/<org>/<feature>/assets *.woff *.woff2 *.ttf *.eot
prune src/<org>/<feature>/assets/node_modules
recursive-include src/<org>/<feature>/templates *.html
recursive-include src/<org>/<feature>/translations *.mo *.po *.pot
recursive-include src/<org>/<feature>/migrations *.py *.ini *.mako
```

Shipping `assets/dist` alone leaves out every plain stylesheet in `assets/css` and every library in `assets/vendor`. Development still looks fine, because it reads the files off disk, but the production image comes up unstyled.

---

## See also

- [Services](/framework/architecture-layers/services). The layer routes delegate to
- [Feature anatomy](/foundations/feature-anatomy). File structure of a feature
