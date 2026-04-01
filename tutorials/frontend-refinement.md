---
layout: default
title: "7. Frontend refinement"
parent: Tutorials
nav_order: 7
permalink: /tutorials/frontend-refinement
---

# Frontend refinement
{: .no_toc }

Override templates, replace hooks, and add custom JavaScript -- the frontend side of the refinement system.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Prerequisites

You have completed [Tutorial 6 -- Extend with refinement](/tutorials/refinement). You are inside the CLI container with `my_first_app` selected and `splent_feature_notes_tags` added as an editable feature.

```
(my_first_app) /workspace$
```

---

## How frontend refinement works

SPLENT provides three mechanisms for a refinement feature to customize the frontend of a base feature:

1. **Template override** -- Place a template with the same path in the refining feature. Flask searches blueprints in reverse registration order, so the refiner's template wins automatically.
2. **Hook replacement** -- Call `replace_template_hook()` to swap out a base feature's hook content entirely.
3. **Hook registration** -- Call `register_template_hook()` to add content to a hook slot (additive, does not remove existing content).

No patching, no monkey-patching, no build step. The framework handles resolution at request time.

---

## Step 1 -- Override the notes list template

The base `splent_feature_notes` renders its index at `templates/notes/index.html`. You want to show tag badges on each note in the list. Instead of modifying the base feature, create the same template path in `notes_tags`.

Create `splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/templates/notes/index.html`:

```html
{% raw %}{% extends "layout.html" %}

{% block content %}
<h1>My Notes</h1>

<a href="{{ url_for('notes.create') }}" class="btn btn-primary">New Note</a>

{% if all_tags is defined and all_tags %}
<div class="tag-filter mt-3 mb-3">
  <strong>Filter by tag:</strong>
  {% for tag in all_tags %}
    <a href="{{ url_for('notes_tags.by_tag', tag=tag) }}" class="badge badge-secondary">
      {{ tag }}
    </a>
  {% endfor %}
</div>
{% endif %}

<div class="notes-list mt-3">
  {% for note in notes %}
    <div class="note-card card mb-2 p-3">
      <h3>
        <a href="{{ url_for('notes.edit', id=note.id) }}">{{ note.title }}</a>
      </h3>
      <p>{{ note.body | truncate(200) }}</p>
      <div class="note-tags">
        {% for tag in note.get_tags_list() %}
          <span class="badge badge-info">{{ tag }}</span>
        {% endfor %}
      </div>
      <small class="text-muted">{{ note.created_at.strftime('%Y-%m-%d %H:%M') }}</small>
    </div>
  {% else %}
    <p>No notes yet. Create your first one.</p>
  {% endfor %}
</div>
{% endblock %}{% endraw %}
```

Because `notes_tags_bp` is registered after `notes_bp` (the framework loads refiners after their base features), Flask finds this template first. The base feature's `index.html` is shadowed -- not deleted, not patched.

{: .note }
> If you later remove `notes_tags` from the product, the base template takes over again automatically. No cleanup needed.

---

## Step 2 -- Replace a sidebar hook

The base `splent_feature_notes` registers a hook for the authenticated sidebar that shows a simple "Notes" link. You want to replace it with a tag cloud.

Edit `splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/hooks.py`:

```python
from flask import current_app
from flask_login import current_user
from markupsafe import Markup

from splent_framework.hooks.template_hooks import (
    register_template_hook,
    replace_template_hook,
)
from splent_framework.services.service_locator import get_service_class


def notes_sidebar_with_tags():
    """Sidebar widget showing a tag cloud instead of a plain Notes link."""
    try:
        svc_cls = get_service_class(current_app, "NotesService")
        svc = svc_cls(current_user)
        tags = svc.get_all_tags(current_user.id)
    except Exception:
        tags = []

    links = ['<li><a href="/notes/">All Notes</a></li>']
    for tag in tags:
        links.append(
            f'<li><a href="/notes/tag/{tag}">'
            f'<span class="badge badge-secondary">{tag}</span></a></li>'
        )

    return Markup(f'<ul class="nav flex-column">{"".join(links)}</ul>')


def register_hooks(app):
    """Called by init_feature() during app startup."""
    # replace_template_hook removes all existing callbacks for this slot
    # and installs ours as the only one.
    replace_template_hook("layout.authenticated_sidebar", notes_sidebar_with_tags)
```

Now wire it into `__init__.py`. Update the `init_feature` function:

```python
from splent_framework.blueprints.base_blueprint import BaseBlueprint
from splent_framework.refinement.model_extender import apply_model_mixin
from splent_framework.services.service_locator import get_service_class, register_service

from .models import NoteTagsMixin
from .services import NotesServiceWithTags
from .hooks import register_hooks

notes_tags_bp = BaseBlueprint(
    "notes_tags",
    __name__,
    url_prefix="/notes",
)


def init_feature(app):
    # 1. Extend the Notes model
    apply_model_mixin("Notes", NoteTagsMixin)

    # 2. Override the service
    BaseNotesService = get_service_class(app, "NotesService")
    NotesServiceWithTags.__bases__ = (BaseNotesService,)
    register_service(app, "NotesService", NotesServiceWithTags)

    # 3. Replace frontend hooks
    register_hooks(app)
```

The difference between `register_template_hook` and `replace_template_hook`:

| Function | Behavior |
|----------|----------|
| `register_template_hook(name, func)` | **Additive** -- appends your callback to the slot. All existing callbacks still run. |
| `replace_template_hook(name, func)` | **Destructive** -- removes all existing callbacks and installs yours as the only one. |

Use `replace` when you want to fully swap out a base feature's hook content. Use `register` when you want to add alongside it.

---

## Step 3 -- Add custom JavaScript for tag autocompletion

Features can inject scripts into the page via the `layout.scripts` hook. Create a JS file and register it.

Create `splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/assets/js/tag_autocomplete.js`:

```javascript
document.addEventListener("DOMContentLoaded", function () {
  const tagInput = document.querySelector('input[name="tags"]');
  if (!tagInput) return;

  // Fetch known tags from the data attribute set by the template
  const knownTags = JSON.parse(tagInput.dataset.knownTags || "[]");

  tagInput.addEventListener("input", function () {
    const current = this.value.split(",").pop().trim().toLowerCase();
    if (current.length < 1) return;

    const matches = knownTags.filter(function (tag) {
      return tag.toLowerCase().startsWith(current);
    });

    // Build and show suggestion dropdown
    let dropdown = document.getElementById("tag-suggestions");
    if (!dropdown) {
      dropdown = document.createElement("div");
      dropdown.id = "tag-suggestions";
      dropdown.className = "tag-autocomplete-dropdown";
      tagInput.parentNode.appendChild(dropdown);
    }

    dropdown.innerHTML = matches
      .map(function (tag) {
        return '<div class="tag-suggestion" data-tag="' + tag + '">' + tag + "</div>";
      })
      .join("");

    dropdown.querySelectorAll(".tag-suggestion").forEach(function (el) {
      el.addEventListener("click", function () {
        var parts = tagInput.value.split(",");
        parts.pop();
        parts.push(" " + this.dataset.tag);
        tagInput.value = parts.join(",").replace(/^,\s*/, "");
        dropdown.innerHTML = "";
        tagInput.focus();
      });
    });
  });
});
```

Register the script hook in `hooks.py`. Add this function and update `register_hooks`:

```python
def tag_autocomplete_script():
    """Inject tag autocomplete JS into the page footer."""
    return Markup(
        '<script src="/notes_tags/js/tag_autocomplete.js"></script>'
    )


def register_hooks(app):
    replace_template_hook("layout.authenticated_sidebar", notes_sidebar_with_tags)
    register_template_hook("layout.scripts", tag_autocomplete_script)
```

Note that `layout.scripts` uses `register_template_hook` (additive) -- you want to add your script alongside any other scripts, not replace them all.

---

## Step 4 -- Inspect with xray

```bash
splent feature:xray
```

The xray output now shows both backend and frontend refinements:

```
  feature:xray -- my_first_app
  ────────────────────────────

  splent_feature_notes_tags
    refines: splent_feature_notes

    Model extensions:
      Notes <- NoteTagsMixin (tags, get_tags_list, has_tag)

    Service overrides:
      NotesService -> NotesServiceWithTags

    Template overrides:
      notes/index.html (notes_tags wins over notes)

    Hook replacements:
      layout.authenticated_sidebar: notes_sidebar_with_tags (replaces notes)

    Hook registrations:
      layout.scripts: tag_autocomplete_script (additive)
```

---

## Step 5 -- Validate

```bash
splent feature:xray --validate
```

```
  Refinement validation: PASS
    - Notes model found in base contract: YES
    - NotesService found in base contract: YES
    - Template notes/index.html exists in base: YES
    - Hook layout.authenticated_sidebar registered by base: YES
    - Hook layout.scripts slot exists: YES
```

All refinement targets are valid -- the refiner is not pointing at things that do not exist.

---

## Step 6 -- Check for invisible coupling

```bash
splent check:deps
```

This verifies that `notes_tags` only depends on `notes` through the declared refinement contract and the service locator -- not through direct imports of the base feature's internal modules. Direct imports would create invisible coupling that breaks when the base feature changes.

```
  check:deps -- my_first_app
  ──────────────────────────

  splent_feature_notes_tags:
    Declared dependency: splent_feature_notes (via refinement)
    Direct imports of splent_feature_notes internals: NONE

  No invisible coupling detected.
```

---

## What you learned

| Concept | What it means |
|---------|---------------|
| **Template override** | Same path in the refiner's `templates/` directory shadows the base -- Flask resolves by blueprint registration order |
| **Hook replacement** | `replace_template_hook()` swaps out all callbacks for a slot; `register_template_hook()` adds alongside existing ones |
| **Script injection** | Use the `layout.scripts` hook to add JS files without modifying the base layout |
| **xray visibility** | `feature:xray` shows every override, extension, and hook registration in one view |
| **Dependency hygiene** | `check:deps` catches invisible coupling -- always use the service locator, never import base internals directly |

---

## Wrapping up

Over seven tutorials you have gone from an empty workspace to a fully realized product:

1. **Created a product** from an SPL catalog with interactive feature selection.
2. **Explored the composition** with xray, doctor, and UVL queries.
3. **Built a feature from scratch** -- model, service, routes, hooks, and UVL integration.
4. **Tested it** at every level -- unit, integration, and functional.
5. **Released and deployed** -- published to PyPI, pinned a version, built a production image.
6. **Extended with refinement** -- added tags to notes via model mixin and service override.
7. **Customized the frontend** -- overrode templates, replaced hooks, and injected scripts.

Every change was modular, reversible, and formally validated. That is what SPLENT is for.
