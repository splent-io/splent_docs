---
layout: default
title: "7. Frontend refinement"
parent: Tutorials
nav_order: 7
permalink: /tutorials/frontend-refinement
---

# Frontend refinement
{: .no_toc }

Use inter-feature template hooks to add tag UI to the notes feature. The base feature only gains generic extension points; everything about tags lives in the refinement.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Prerequisites

You have completed [Tutorial 6, Extend with refinement](/tutorials/refinement). You are inside the CLI container with `my_first_app` selected and `splent_feature_notes_tags` added as an editable feature.

```
(my_first_app) /workspace$
```

Steps 1 and 2 edit `splent_feature_notes` itself, so it must be the editable copy at `/workspace/splent_feature_notes`, which it is unless you published it for real in Tutorial 5.

{: .important }
> If you published `splent_feature_notes` in Tutorial 5 and still have `v1.0.0` attached, the product uses a read-only snapshot in `.splent_cache/`. Switch back to your editable copy first.
> ```bash
> splent feature:detach splent-io/splent_feature_notes v1.0.0
> splent feature:add splent-io/splent_feature_notes
> ```

---

## How inter-feature hooks work

In Tutorial 3, you used product-level hooks (`layout.sidebar.authenticated.items`) to inject content into the product layout. But hooks are not limited to the product. **Any feature can declare hook slots in its templates**, and any other feature can fill them.

The pattern works like this.

1. **Base feature** adds `get_template_hooks("notes.create.form_extra")` in its template, an empty slot by default.
2. **Refinement feature** calls `register_template_hook("notes.create.form_extra", my_func)` in its `hooks.py`.
3. At render time, Flask calls the registered function and injects the HTML into the slot.

The base feature is completely aseptic. It has no knowledge of tags, badges, or filters. It just offers extension points. The refinement feature fills them.

---

## Step 1. Make notes routes refinement-aware

Before adding hooks, we need to update the notes routes so they work with the service locator. This ensures that when `notes_tags` overrides `NotesService`, the routes use the refined version.

Edit `splent_feature_notes/src/splent_io/splent_feature_notes/routes.py`.

```python
from flask import render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from splent_framework.services.service_locator import service_proxy
from splent_io.splent_feature_notes import notes_bp

notes_service = service_proxy("NotesService")

# Fields the route handles itself. csrf_token is the form's CSRF field.
FORM_BASE_FIELDS = {"title", "content", "csrf_token"}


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

        # Collect extra fields injected by hook-based form extensions
        extra = {k: v for k, v in request.form.items() if k not in FORM_BASE_FIELDS}

        notes_service.create(
            user_id=current_user.id,
            title=title,
            content=content,
            **extra,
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

There are two changes from the original.

1. **Service proxy**. `service_proxy("NotesService")` replaces the direct `NotesService()` import. It looks and works the same way (`notes_service.get_by_user(...)`) but resolves the service at request time instead of at module load. This means when `notes_tags` overrides the service with `NotesServiceWithTags`, the routes automatically use the refined version.

2. **Extra form fields**. The `create` route collects any form field not in `FORM_BASE_FIELDS` and passes it as `**extra` to the service. `csrf_token` belongs in that set. It is in every form, and passed on to the model it would fail with `TypeError: 'csrf_token' is an invalid keyword argument for Notes`. This way, when a hook injects a `tags` input into the form, the value flows through to `NotesServiceWithTags.create()` (which knows how to normalize it) without the base route having to know about tags.

{: .note }
> Why not import `NotesService` directly? Because Python creates the instance when the module loads, before `notes_tags` has registered its override. The proxy delays resolution until request time, when all features are loaded. Same pattern Flask uses with `current_app`.

---

## Step 2. Add hook slots to notes templates

The base `splent_feature_notes` needs to declare where other features can inject content. Edit `splent_feature_notes/src/splent_io/splent_feature_notes/templates/notes/index.html` and add hook slots.

- **`notes.index.before_list`**. Above the notes list (for filter bars, search, etc.)
- **`notes.index.note_extra`**. Inside each note card (for badges, metadata, etc.)

```html
{% raw %}{% for hook in get_template_hooks("notes.index.before_list") %}
    {{ hook() | safe }}
{% endfor %}{% endraw %}
```
{: .e2e-snippet data-e2e="t7-slot-before-list"}

Put it right above `{% raw %}{% if notes %}{% endraw %}`. Then add this inside the note loop, right after the `<p>` that shows `note.content`.

```html
{% raw %}{% for hook in get_template_hooks("notes.index.note_extra") %}
    {{ hook(note) | safe }}
{% endfor %}{% endraw %}
```
{: .e2e-snippet data-e2e="t7-slot-note-extra"}

{: .note }
> The `note_extra` hook passes `note` as an argument to the callback. This lets refiners access the note object to render context-specific content (like tag badges for that note).

Similarly, edit `notes/create.html` and add a hook slot for extra form fields.

- **`notes.create.form_extra`**. Before the buttons (for additional inputs)

```html
{% raw %}{% for hook in get_template_hooks("notes.create.form_extra") %}
    {{ hook() | safe }}
{% endfor %}{% endraw %}
```
{: .e2e-snippet data-e2e="t7-slot-form-extra"}

Put it inside the `<form>`, right above the **Cancel** link.

The base feature's templates are still completely generic. They have no idea what will be injected. If no feature registers for these hooks, the slots render nothing.

---

## Step 3. Register hooks in notes_tags

Before Step 2, the notes feature's hook slots were not yet in its contract. Now that the templates declare them, update the contract so the wizard can see them.

```bash
splent feature:contract splent_feature_notes --write
```
{: .e2e-cli data-e2e="t7-contract"}

```
  Changes detected:
      + extensible.hooks: notes.create.form_extra
      + extensible.hooks: notes.index.before_list
      + extensible.hooks: notes.index.note_extra

  ✅ Contract written to pyproject.toml.
```
{: .e2e-expect}

### Option A. Use the refinement wizard

Run the wizard again. It detects the new hook slots.

```bash
splent feature:refine splent_feature_notes_tags
```
{: .e2e-cli data-e2e="t7-refine"}

Since Tutorial 6 already configured the refinement, it first asks `Refinement already configured (refines: splent_feature_notes)  Overwrite? [y/N]`. Answer **y**. It rewrites the `[tool.splent.refinement]` section, and keeps the code you wrote. Then give the same answers as in Tutorial 6 (`6` for notes, `1` for the `Notes` model, `1` for `NotesService`, **Enter** for templates) until it reaches the new question, the hook slots.

```
  Hook slots (fill with register_template_hook)

  Available hook slots to fill:
    1. notes.create.form_extra
    2. notes.index.before_list
    3. notes.index.note_extra
    0. (none)

  Select hook slots to fill (space-separated numbers, or 0 for none) [0]: 1 2 3
    fill: notes.create.form_extra
    fill: notes.index.before_list
    fill: notes.index.note_extra
```
{: .e2e-expect}

Press **Enter** for the hooks to override and for the routes question, and **Y** to write.

```
  kept:       models.py (NotesTagsMixin already there)
  kept:       services.py (NotesServiceWithTags already there)
  unchanged:  __init__.py
  scaffolded: hooks.py <- 3 hook slot(s), with empty templates/hooks/*.html
  kept:       migrations/env.py (the framework migrates the columns the mixin injects)
  contract updated.

  notes_tags already in features.
```
{: .e2e-expect}

The wizard scaffolds `hooks.py` with stub functions, their `register_template_hook` calls and an empty template for each. You then fill in the actual implementation (see below).

### Option B. Write hooks.py manually

Edit `splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/hooks.py` directly.

```python
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template


def tags_filter_bar():
    """Inject a tag filter bar above the notes list."""
    from flask_login import current_user
    from flask import current_app
    from splent_framework.services.service_locator import get_service_class

    try:
        svc_cls = get_service_class(current_app, "NotesService")
        svc = svc_cls()
        all_tags = svc.get_all_tags(current_user.id)
    except Exception:
        all_tags = []

    if not all_tags:
        return ""

    return render_template("hooks/tag_filter_bar.html", all_tags=all_tags)


def note_tag_badges(note):
    """Inject tag badges after a note's content."""
    tags = []
    if hasattr(note, "get_tags_list"):
        tags = note.get_tags_list()
    if not tags:
        return ""
    return render_template("hooks/note_tag_badges.html", tags=tags)


def tags_form_field():
    """Inject a tags input field in the note creation form."""
    return render_template("hooks/tags_form_field.html")


register_template_hook("notes.index.before_list", tags_filter_bar)
register_template_hook("notes.index.note_extra", note_tag_badges)
register_template_hook("notes.create.form_extra", tags_form_field)
```
{: .e2e-file data-path="splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/hooks.py"}

### Either way

Whether you used the wizard or wrote it by hand, you end up with three hooks and three slots, all additive and all reversible. If you used the wizard, replace the whole `hooks.py` with the code shown in Option B. The empty stub templates it created (`hooks/notes_*.html`) are then unused, and you can delete them.

---

## Step 4. Create the hook templates

Create `splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/templates/hooks/tag_filter_bar.html`.

```html
{% raw %}<div class="mb-3">
    <strong>Filter by tag:</strong>
    {% for tag in all_tags %}
        <a href="{{ url_for('notes_tags.by_tag', tag=tag) }}"
           class="badge bg-secondary text-decoration-none">{{ tag }}</a>
    {% endfor %}
</div>{% endraw %}
```
{: .e2e-file data-path="splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/templates/hooks/tag_filter_bar.html"}

Create `splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/templates/hooks/note_tag_badges.html`.

```html
{% raw %}<div class="mt-1">
    {% for tag in tags %}
        <span class="badge bg-info text-dark">{{ tag }}</span>
    {% endfor %}
</div>{% endraw %}
```
{: .e2e-file data-path="splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/templates/hooks/note_tag_badges.html"}

Create `splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/templates/hooks/tags_form_field.html`.

```html
{% raw %}<div class="mb-3">
    <label for="tags" class="form-label">Tags</label>
    <input type="text" class="form-control" id="tags" name="tags"
           placeholder="e.g. work, important, personal">
    <small class="form-text text-muted">Separate tags with commas.</small>
</div>{% endraw %}
```
{: .e2e-file data-path="splent_feature_notes_tags/src/splent_io/splent_feature_notes_tags/templates/hooks/tags_form_field.html"}

---

## Step 5. Restart and verify

```bash
splent product:restart
```
{: .e2e-cli data-e2e="t7-restart"}

```
  restarting my_first_app (dev)
  done.
```
{: .e2e-expect}

Open [http://localhost:5591/login](http://localhost:5591/login) and log in with `user1@example.com` / `1234`.

- Navigate to `/notes/create` and you should see a **Tags** field in the form
- Create a note with tags `work, important`
- On the notes list, you should see tag **badges** on the note
- If you have notes with tags, a **filter bar** appears above the list

All of this was injected by `notes_tags`. The base feature only gained generic extension points (`service_proxy` in its routes and three hook slots in its templates) and knows nothing about tags.

---

## Step 6. Inspect the composition

```bash
splent feature:xray --validate
```
{: .e2e-cli data-e2e="t7-xray"}

You replaced `hooks.py` after the wizard last wrote the contract of `notes_tags`, so it first offers to refresh that contract (`notes` is already current, from Step 3). Press **Y**. The xray then shows the refinement (the service override and the model extension) and, under `splent_feature_notes`, the three slots you declared, each filled by `notes_tags`.

```
  splent_feature_notes (refined by splent_feature_notes_tags)
       service: NotesService  ← overridden by splent_feature_notes_tags
         model: Notes  ← extended by splent_feature_notes_tags
          hook: layout.sidebar.authenticated.items  ← splent_feature_profile
          hook: notes.create.form_extra  ← splent_feature_notes_tags
          hook: notes.index.before_list  ← splent_feature_notes_tags
          hook: notes.index.note_extra  ← splent_feature_notes_tags

  splent_feature_notes_tags (refines splent_feature_notes)
       service: NotesService → NotesServiceWithTags
         model: Notes + NotesTagsMixin

  splent_feature_public, splent_feature_redis, splent_feature_session_redis — no active refinements

  2 refinement(s) across 1 feature(s).

  ── Validation ──

  ✅ All 10 checks passed.  (4 shared hook(s), 1 unused layout hook(s))
```
{: .e2e-expect}

Use `--full` to see all extensible points, including those with no active connections.

---

## Step 7. Test reversibility

Remove the refinement feature. As in Tutorial 6, answer **No** (the default) when the rollback offers to delete the migration file.

```bash
splent db:rollback splent_feature_notes_tags
splent feature:remove splent_feature_notes_tags
splent product:restart
```
{: .e2e-cli data-e2e="t7-remove"}

Open the browser. The notes feature works exactly as before. No tags field, no badges, no filter bar. The hook slots in the templates render nothing because no feature is registered for them. The `**extra` in the create route passes nothing because there are no extra form fields.

Add it back.

```bash
splent feature:add splent-io/splent_feature_notes_tags
splent db:upgrade
splent product:restart
```
{: .e2e-cli data-e2e="t7-readd"}

The tags field, the filter bar and the badges are back. The code is fully reversible, the data is not. The rollback dropped the `tags` column, so the tags you typed before are gone. Create a note with tags again and they show up as before.

---

## Hook naming convention

Use dot-separated names that identify the feature, the view, and the insertion point.

| Hook name | Where it renders |
|-----------|-----------------|
| `notes.index.before_list` | Above the notes list |
| `notes.index.note_extra` | Inside each note card |
| `notes.create.form_extra` | Extra fields in the create form |
| `auth.login.form_footer` | Below the login form |
| `layout.sidebar.authenticated.items` | Product sidebar items |

Product-level hooks start with `layout.`. Feature-level hooks start with the feature's short name.

---

## What you learned

| Concept | What it means |
|---------|---------------|
| **Service locator in routes** | Routes use `service_proxy()` (module-level, resolved per request) so refiners can override behavior without modifying base routes |
| **Extra form fields** | Base routes pass `**extra` form data to the service, letting hook-injected inputs flow through automatically |
| **Inter-feature hooks** | Features declare hook slots in their templates; other features fill them via `register_template_hook()` |
| **Hook arguments** | Hooks can receive arguments (like `note`) for context-specific rendering |
| **Additive hooks** | `register_template_hook()` adds alongside existing content |
| **Aseptic templates** | Base features have no knowledge of what gets injected; they just offer extension points |
| **Full reversibility** | Remove the refiner and the base feature works unchanged |

---

## Wrapping up

Over these tutorials you have gone from an empty workspace to a fully realized product.

1. **Created a product** from an SPL catalog with interactive feature selection.
2. **Explored the composition** with xray, doctor, and UVL queries.
3. **Built a feature from scratch**, with model, service, routes, hooks, and UVL integration.
4. **Tested it** at every level (unit, integration, and functional).
5. **Rehearsed a release and deployed**. Ran the whole release pipeline without publishing, built a production image, deployed it and created its first user.
6. **Extended with refinement**. Added tags to notes via model mixin and service override.
7. **Customized the frontend**. Used inter-feature hooks to inject UI into the base feature's templates, which only declare generic slots.

[Tutorial 8](/tutorials/feature-with-claude-code) shows the same kind of feature built by describing it to Claude Code.

Every change was modular, reversible, and formally validated. That is what SPLENT is for.
