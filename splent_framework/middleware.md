---
layout: default
title: Middleware and groups
parent: SPLENT Framework
permalink: /framework/middleware
nav_order: 4
---

# Middleware and groups
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Guarding several screens at once
{: #groups }

A group gives its screens a common path and puts them all behind the same decorators.

```python
from splent_framework.decorators.decorators import role_required
from splent_framework.roles import PANEL_ROLES

admin = notes_bp.group("/admin/notes", role_required(*PANEL_ROLES))


@admin.get("")
def admin_index():
    ...


@admin.route("/new", methods=["GET", "POST"])
def admin_new():
    ...


@admin.post("/<int:note_id>/delete")
def admin_delete(note_id):
    ...
```

A screen added to the group later is guarded too. The endpoints keep their names, so `url_for("notes.admin_index")` gives `/admin/notes`.

A group takes any decorator of a view, as many as you need. They run in the order you write them, before the ones on the screen itself.

---

## Writing a middleware
{: #write-one }

A middleware is a decorator that runs code around a screen.

```python
from splent_framework.middleware import middleware


@middleware
def not_indexed(call_next):
    response = call_next()
    response.headers["X-Robots-Tag"] = "noindex"
    return response
```

`call_next()` runs the screen and returns its response. Put the middleware on one screen, under the route, or give it to a group.

```python
@notes_bp.route("/notes/draft/<int:note_id>")
@not_indexed
def draft(note_id):
    ...


drafts = notes_bp.group("/notes/drafts", not_indexed)
```

To stop a request, answer without calling `call_next()`. The screen does not run.

```python
from flask import abort


@middleware
def while_open(call_next):
    if not notes_service.is_open():
        abort(503)
    return call_next()
```

`request`, `g` and `current_user` work as in a view.

---

## Reference

| Case | What happens |
|------|--------------|
| The screen aborts or fails | `call_next()` returns the error page, so the middleware acts on it too |
| Something refuses the request before the screen, such as the CSRF check or a `before_request` | The middleware does not run |
| A group gets `role_required` without its parentheses | The product does not start, and the error names the group |
| A screen has two routes in the same group | The decorators run once |
| `group.get(rule)`, `group.post(rule)` | A route for that method only |
| `group.route(rule, ...)` | Takes the options of a blueprint's `route` |
