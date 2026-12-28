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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A blueprint groups a feature's routes, templates and assets. Every feature has exactly one, made with `create_blueprint` in its `__init__.py`.

```python
from splent_framework.blueprints.base_blueprint import create_blueprint

notes_bp = create_blueprint(__name__)
```

It is named after the feature, without the `splent_feature_` prefix, so `splent_io.splent_feature_notes` gives `notes` and its URLs are `url_for("notes.index")`. It finds its templates in the feature's `templates/` and serves its `assets/`. Extra arguments, such as `url_prefix`, go to Flask's `Blueprint`.

---

## Writing routes

```python
from flask import flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from splent_framework.services.service_locator import service_proxy
from splent_io.splent_feature_notes import notes_bp

notes_service = service_proxy("NotesService")


@notes_bp.route("/notes/")
@login_required
def index():
    notes = notes_service.get_by_user(current_user.id)
    return render_template("notes/index.html", notes=notes)


@notes_bp.route("/notes/create", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        notes_service.create(user_id=current_user.id, title=request.form["title"])
        flash("Note created.", "success")
        return redirect(url_for("notes.index"))
    return render_template("notes/create.html")
```

Routes live in `routes.py` and handle HTTP only. The logic lives in a [service](/framework/architecture-layers/services).

---

## Sending forms with a CSRF token
{: #forms-and-csrf }

Every `POST`, `PUT`, `PATCH` and `DELETE` must carry a CSRF token, or it gets 400 before the view runs. Put the token in the template.

{% raw %}
```html
<form method="post" action="{{ url_for('notes.create') }}">
    <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
    ...
</form>
```
{% endraw %}

A Flask-WTF form writes the same field with `{% raw %}{{ form.hidden_tag() }}{% endraw %}`. A `fetch` sends the token in the `X-CSRFToken` header.

```javascript
fetch(url, {
    method: "POST",
    headers: { "X-CSRFToken": form.csrf_token.value },
    body: new FormData(form),
});
```

With `WTF_CSRF_ENABLED = False`, as in the testing configuration, there is no check and `csrf_token()` returns an empty string.

To guard a public form against scripts, see [Rate limits and forms](/framework/rate-limits-and-forms).

### Exempting a token-authenticated API

An endpoint that authenticates with a bearer token may leave the check. `exempt` takes a blueprint or a view, from `init_feature` or as a decorator.

```python
from splent_framework.managers.csrf_manager import exempt


def init_feature(app):
    exempt(api_bp, app)
```

{: .warning }
> Never exempt a view a signed-in browser can reach.

---

## Serving a feature's assets
{: #asset-routes }

```html
<link rel="stylesheet" href="{% raw %}{{ url_for('notes.assets', subfolder='css', filename='notes.css') }}{% endraw %}">
```

When the feature has an `assets/` folder, its blueprint serves it at `/<name>/<subfolder>/<path:filename>`, with the endpoint `<name>.assets`. The subfolder is `js`, `css`, `dist` or `vendor`, and any other answers 404. `filename` may be a nested path such as `leaflet/images/marker.png`.

The URL carries `?v=<mtime>`, and a matching version is [cached for a year](/framework/configuration#versioned-assets). A file missing from the installed package is looked up in the feature's working copy at the workspace root, with a debug line.

Files that exist only to build the assets always answer 404, in development too.

| Never served | Examples |
|--------------|----------|
| Source maps | `*.map` |
| Build configs | `webpack.config.*`, `rollup.config.*`, `vite.config.*`, `babel.config.*`, `postcss.config.*`, `tailwind.config.*`, `tsconfig*.json` |
| Package manifests and lock files | `package.json`, `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml` |
| Dotfiles and dependencies | Any dotfile, anything under `node_modules/` |

---

## Shipping the assets in the package
{: #manifestin }

A production image only has the files the built package carries. `feature:create` writes a `MANIFEST.in` that ships the whole `assets/` tree, the templates, the translations and the migrations. Keep it, and bring it up to date with [`feature:sync-template`](/cli/feature/sync-template).

{: .warning }
> Shipping `assets/dist` alone leaves out `assets/css` and `assets/vendor`. Development still looks fine, because it reads the files off disk, and production comes up unstyled.
