---
layout: default
title: feature:refine
parent: Feature Contracts & Hooks
grand_parent: SPLENT CLI
permalink: /cli/feature/refine
nav_order: 4
---

# feature:refine
{: .no_toc }

Interactive wizard to configure refinement for a feature. Extend models, override services, templates, and hooks from a base feature.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent feature:refine <refiner_name>
```

### Example

```
splent feature:refine splent_feature_notes_tags
```

---

## Description

This command launches an interactive wizard that does the following.

1. **Updates contracts** of all editable features in the product (so extensible points are current).
2. **Lists features** with extensible points (models, services, templates, hooks, routes). A feature that is itself a refiner is not listed, because chains of refiners are not supported, and each one that has extension points gets a line such as `  editions refines events, so it is not offered. Refine events instead.` Answer with a number or with a feature's name.
3. **Shows the other refiners** of the chosen base in the product and what each one claims, so you see what is already taken (see [Other refiners of the base](#other-refiners-of-the-base)).
4. **Presents extensible points** by category. Each category is a numbered list. Type the numbers separated by spaces, or `0` for none. A target another refiner already overrides is marked `(taken by <refiner>)` and cannot be chosen.
   - Models, extended with a mixin
   - Services, overridden by a replacement class
   - Templates, overridden
   - Hook slots the base offers, filled with `register_template_hook`
   - Hooks the base registers, overridden with `replace_template_hook`
   - Routes, added to the base feature's blueprint (yes/no)
5. **Generates** the `[tool.splent.refinement]` section in `pyproject.toml` (the previous file is backed up, and the result must parse as TOML before it is written).
6. **Scaffolds** skeleton code.
   - `models.py`. Mixin classes (replaces the scaffold's default `db.Model`)
   - `services.py`. Replacement service classes (replaces the scaffold's default service/repository)
   - `__init__.py`. `refine_model()` and `refine_service()` calls wired up
   - `hooks.py`. One stub per filled hook slot with its `register_template_hook(...)` call, and one stub per hook override with its `replace_template_hook(...)` call
   - `<module>.py` (for example `routes_notes_tags.py`). When you add routes to the base blueprint, the wizard writes a module that imports only the base blueprint (`from <ns>.<base> import <base>_bp`) and holds one sample `@<base>_bp.route` view. The framework imports it right before the base registers its blueprint. An existing module is kept.
   - `config.py` and `signals.py`. Each is replaced by a one-line comment only while it is still what `feature:create` generated, and reported as `cleaned:    <file>`. A file with your code is kept and reported as `kept:       <file> (has your code)`.
   - `migrations/env.py`. Never edited. The framework already migrates the columns the mixin injects
7. **Updates the contract** of the refiner feature.
8. **Adds the refiner to the active product** with [`feature:add`](/cli/feature/add) (a no-op if it is already there).

If the refiner already has a `[tool.splent.refinement]` section, the wizard asks `Overwrite?` before doing anything.

A feature that other features of the product already refine cannot become a refiner. The wizard stops with exit code 1 and says why.

```
  notes_tags refines notes, so notes cannot refine another feature. Chains of refiners are not supported.
```

Before writing a refiner at all, check whether filling the base's hook slots is enough. See [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose).

### Files it will not silently overwrite

Before writing `models.py`, `services.py`, `repositories.py`, `__init__.py` or `hooks.py`, the wizard checks whether the file already holds code you wrote. It overwrites without asking when the file is absent, holds only comments, `pass` or a docstring, starts a line with one of the legacy scaffold comments (`# This is the entry point`, `# Define your models here` and so on), or is **exactly what `feature:create` generated** (for any feature type). A phrase such as "auto-generated" elsewhere in the file does not count. So running `feature:refine` right after `feature:create` asks nothing. Any other content triggers an `Overwrite it?` prompt that defaults to **No**, and a kept file is reported as `skipped:    <file> (kept)`.

`config.py` and `signals.py` are protected too. They are replaced only while they are still scaffold, and a file with your code is kept without a prompt.

A `hooks.py` that already contains a top-level `register_template_hook(` or `replace_template_hook(` call is left alone and reported as `kept:       hooks.py (already registers hooks)`. Add the `replace_template_hook("<slot>", ...)` call of a newly declared hook override to it yourself, otherwise startup logs a WARNING that the declared override is never applied.

---

## Wizard flow

```
  Updating editable feature contracts...

  feature:refine
  ────────────────────────────────────────────────────────

  Step 1: Which feature do you want to refine?

    1. auth
       1 service(s), 1 model(s), 2 template(s), 4 hook(s), routes
    2. notes
       1 service(s), 1 model(s), 3 template(s), 1 hook(s), routes

  Select: 2

  Refining: notes

  Step 2: What do you want to do?

  Models (extend with mixins)

  Available models to extend:
    1. Notes
    0. (none)

  Select models to extend (space-separated numbers, or 0 for none) [0]: 1
    mixin: Notes <- NotesTagsMixin
  Services (override with replacement)

  Available services to override:
    1. NotesService
    0. (none)

  Select services to override (space-separated numbers, or 0 for none) [0]: 1
    override: NotesService -> NotesServiceWithTags
  ...

  Step 3: Review
  ────────────────────────────────────────────────────────
  [tool.splent.refinement]
  refines = "splent_feature_notes"
  ...

  Write to pyproject.toml and scaffold code? [Y/n]: y
  pyproject.toml updated.
  scaffolded: models.py <- NotesTagsMixin
  scaffolded: services.py <- NotesServiceWithTags
  scaffolded: __init__.py
  cleaned:    signals.py
  cleaned:    config.py
  kept:       migrations/env.py (the framework migrates the columns the mixin injects)
  contract updated.
  ...

  done.
```

### Choosing the base

`Select` accepts the number of a listed feature or its name (`notes` or `splent_feature_notes`). Naming a refiner explains why it cannot be chosen and asks again.

```
  Select: editions
  editions refines events, and a refiner cannot be refined. Chains of refiners are not supported, so refine events instead.
  Select:
```

Anything else gets `  Type a number from 1 to N, or the name of a feature above.` and the question again.

### Other refiners of the base

When other features of the product already refine the chosen base, the wizard lists them right after `Refining:`, with everything each one declares.

```
  Refining: events

  Other refiners of events
    editions
      extends model Event, adding edition_id
    edition_staff
      extends model Event, adding created_by
```

Each claim is one line, `overrides template <path>`, `overrides service <name>`, `overrides hook <slot>`, `extends model <Model>, adding <attributes>`, `adds routes to <blueprint>`, or `declares no overrides or extensions`. The attributes a mixin adds are read from the refiner's source, as `product:validate` reads them.

In the lists of step 4, what another refiner already overrides is taken. A template path or a service name is taken by any refiner of the product, a hook slot only by another refiner of the same base. A model is never taken, since several refiners may extend one model, and it is marked with who else extends it.

```
  Available templates to override:
    1. events/list.html  (taken by seasons)
    2. events/detail.html
    0. (none)

  Select templates to override (space-separated numbers, or 0 for none) [0]: 1
    events/list.html is taken by seasons. Only one refiner may override it.
  Select templates to override (space-separated numbers, or 0 for none) [0]:
```

```
  Available models to extend:
    1. Event  (also extended by editions and edition_staff)
    0. (none)
```

Two refiners extending one model must still add attributes with different names. `product:validate` and the boot check that.

The wizard reads each feature through the copy at the workspace root when there is one, which may be newer than the version the product pins. `product:validate` reads the pinned version, so for a pinned refiner with a newer editable clone the two can disagree on what is taken.

---

## What it generates

### pyproject.toml

```toml
[tool.splent.refinement]
refines = "splent_feature_notes"

[tool.splent.refinement.extends]
models = [{ target = "Notes", mixin = "NotesTagsMixin" }]

[tool.splent.refinement.overrides]
services = [{ target = "NotesService", replacement = "NotesServiceWithTags" }]
```

### __init__.py

```python
from splent_framework.blueprints.base_blueprint import create_blueprint
from splent_framework.refinement import refine_model, refine_service

from .models import NotesTagsMixin
from .services import NotesServiceWithTags

notes_tags_bp = create_blueprint(__name__)


def init_feature(app):
    refine_model("Notes", NotesTagsMixin)
    refine_service(app, "NotesService", NotesServiceWithTags)
```

### hooks.py

For every hook slot you choose to fill, the wizard writes a stub that accepts whatever context the slot passes, and registers it.

```python
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template


def notes_index_before_list(*args, **kwargs):
    """Fill the notes.index.before_list slot."""
    return render_template("hooks/notes_index_before_list.html")


register_template_hook("notes.index.before_list", notes_index_before_list)
```

Slots pass their context (for example, a per-note slot passes the note), which is why the stub takes `*args, **kwargs`.

A hook you declared as an override gets `replace_template_hook` instead, which takes the base's callbacks out of the slot and leaves those of other features.

```python
from splent_framework.hooks.template_hooks import replace_template_hook
from flask import render_template


def layout_navbar_authenticated(*args, **kwargs):
    """Replace what the base feature puts in the layout.navbar.authenticated slot."""
    return render_template("hooks/layout_navbar_authenticated.html")


replace_template_hook("layout.navbar.authenticated", layout_navbar_authenticated)
```

The output line says what was scaffolded, `scaffolded: hooks.py <- 1 hook override(s), with empty templates/hooks/*.html`, or `<n> hook slot(s) and <m> hook override(s)` when there are both.

Each stub renders `templates/hooks/<slot>.html`, with the dots of the slot name replaced by underscores, so the wizard also creates that file when it does not exist. It holds only a comment naming the slot. Without it, every page that opens the slot would fail with `TemplateNotFound`. Put the slot's markup there.

### migrations/env.py

The wizard never edits `migrations/env.py`. When you extend a model, it prints `kept:       migrations/env.py (the framework migrates the columns the mixin injects)`. With `FEATURE_TABLES = set()` the framework already includes the refiner's own tables, including ones you add to `models.py` later, and the columns its mixins inject into the base table. When the refiner has no `migrations/env.py`, it prints `skipped:    migrations/env.py (not found)`.

---

## Name generation

The wizard generates class names by combining the model/service name with the refiner's suffix.

| Refiner | Base | Generated mixin | Generated service |
|---------|------|-----------------|-------------------|
| `notes_tags` refining `notes` | `Notes` | `NotesTagsMixin` | `NotesServiceWithTags` |
| `auth_2fa` refining `auth` | `User` | `User2faMixin` | `AuthenticationServiceWith2fa` |

If the refiner name starts with the base feature name (e.g. `notes_tags` starts with `notes`), only the suffix is used (`Tags`) to avoid repetition.

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- The refiner feature is looked up at the workspace root first, then through the product's `features/<namespace>/` symlinks. A symlink that points at a versioned snapshot resolves to the read-only copy in `.splent_cache`, and the wizard would write into it, so refine an editable copy (run `feature:unlock` first).
- The base feature must have `[tool.splent.contract.extensible]` with at least one extension point.

---

## See also

- [feature:contract](/cli/feature/contract). Infer and update feature contracts
- [feature:xray](/cli/feature/xray). View the full composition and refinement map
- [product:validate](/cli/product/validate#phase-4-refinement). Check that refiners do not collide
- [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose). Whether you need a refiner at all
- [Tutorial 6 (Extend with refinement)](/tutorials/refinement). Step-by-step guide
