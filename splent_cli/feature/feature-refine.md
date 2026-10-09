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
2. **Lists features** with extensible points (models, services, templates, hooks, routes).
3. **Presents extensible points** by category. Each category is a numbered list; type the numbers separated by spaces, or `0` for none.
   - Models, extended with a mixin
   - Services, overridden by a replacement class
   - Templates, overridden
   - Hook slots the base offers, filled with `register_template_hook`
   - Hooks the base registers, overridden with `replace_template_hook`
   - Routes, added to the base feature's blueprint (yes/no)
4. **Generates** the `[tool.splent.refinement]` section in `pyproject.toml` (the previous file is backed up, and the result must parse as TOML before it is written).
5. **Scaffolds** skeleton code.
   - `models.py`. Mixin classes (replaces the scaffold's default `db.Model`)
   - `services.py`. Replacement service classes (replaces the scaffold's default service/repository)
   - `__init__.py`. `refine_model()` and `refine_service()` calls wired up
   - `hooks.py`. One stub per filled hook slot, plus its `register_template_hook(...)` call
   - `<module>.py` (for example `routes_notes_tags.py`). When you add routes to the base blueprint, the wizard writes a module that imports only the base blueprint (`from <ns>.<base> import <base>_bp`) and holds one sample `@<base>_bp.route` view. The framework imports it right before the base registers its blueprint. An existing module is kept.
   - `config.py` and `signals.py`. Each is replaced by a one-line comment only while it is still what `feature:create` generated, and reported as `cleaned:    <file>`. A file with your code is kept and reported as `kept:       <file> (has your code)`.
   - `migrations/env.py`. Migration scope updated to include base feature tables
6. **Updates the contract** of the refiner feature.
7. **Adds the refiner to the active product** with [`feature:add`](/cli/feature/add) (a no-op if it is already there).

If the refiner already has a `[tool.splent.refinement]` section, the wizard asks `Overwrite?` before doing anything.

### Files it will not silently overwrite

Before writing `models.py`, `services.py`, `repositories.py`, `__init__.py` or `hooks.py`, the wizard checks whether the file already holds code you wrote. It overwrites without asking when the file is absent, holds only comments, `pass` or a docstring, starts a line with one of the legacy scaffold comments (`# This is the entry point`, `# Define your models here` and so on), or is **exactly what `feature:create` generated** (for any feature type). A phrase such as "auto-generated" elsewhere in the file does not count. So running `feature:refine` right after `feature:create` asks nothing. Any other content triggers an `Overwrite it?` prompt that defaults to **No**, and a kept file is reported as `skipped:    <file> (kept)`.

`config.py` and `signals.py` are protected too. They are replaced only while they are still scaffold, and a file with your code is kept without a prompt.

A `hooks.py` that already contains a top-level `register_template_hook(` call is left alone.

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
  updated:    migrations/env.py
  contract updated.
  ...

  done.
```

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

Each stub renders `templates/hooks/<slot>.html`, with the dots of the slot name replaced by underscores, so the wizard also creates that file when it does not exist. It holds only a comment naming the slot. Without it, every page that opens the slot would fail with `TemplateNotFound`. Put the slot's markup there.

### migrations/env.py

The wizard updates `FEATURE_TABLES` to include the base feature's table, so `db:migrate` on the refiner generates the `add_column` (and its index and foreign key) for the columns its mixin injects. The base feature never generates them, because the framework tags injected columns with their refiner. Review the generated file. Listing the base table also makes the refiner pick up base columns that are not in the database yet.

Because an explicit set turns auto-detection off, the wizard also lists the refiner's own tables, read from the `db.Model` classes in its `models.py` (`__tablename__`, or the class name in snake_case). An existing one-line set is merged, not replaced. When `FEATURE_TABLES` spans several lines or is computed, the wizard leaves `env.py` alone and prints `kept:       migrations/env.py (add "notes", "tag_label" to FEATURE_TABLES by hand)`, listing the base tables and the refiner's own. When the refiner has no `migrations/env.py`, it prints `skipped:    migrations/env.py (not found)`. A table you add to `models.py` later must also be added to `FEATURE_TABLES` by hand.

For a refiner that also declares its own `TagLabel` model, the result looks like this.

```python
FEATURE_TABLES = {"notes", "tag_label"}  # base table plus the refiner's own
```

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
- [Tutorial 6 (Extend with refinement)](/tutorials/refinement). Step-by-step guide
