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

Turns a feature into a refiner of another one, through an interactive wizard. You choose the base and its extension points (models, services, templates, hooks, routes), and the wizard declares the refinement, scaffolds the code and adds the refiner to the active product. Before writing a refiner, check whether filling the base's hook slots is enough. See [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose).

<figure class="splent-figure">
<svg viewBox="0 0 760 344" role="img" aria-labelledby="fref-fig-title">
  <title id="fref-fig-title">What feature:refine reads and what it writes</title>
  <defs>
    <marker id="fref-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">READS</text>
  <rect x="20" y="40" width="190" height="86" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="115" y="76" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Contracts</text>
  <text x="115" y="98" text-anchor="middle" font-size="12" fill="var(--fg-muted)">extension points</text>
  <rect x="20" y="142" width="190" height="86" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="115" y="178" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Other refiners</text>
  <text x="115" y="200" text-anchor="middle" font-size="12" fill="var(--fg-muted)">what they already claim</text>
  <rect x="20" y="244" width="190" height="86" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="115" y="280" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">The product</text>
  <text x="115" y="302" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the features it declares</text>

  <line x1="212" y1="83" x2="246" y2="83" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fref-arrow)"/>
  <line x1="212" y1="185" x2="246" y2="185" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fref-arrow)"/>
  <line x1="212" y1="287" x2="246" y2="287" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fref-arrow)"/>

  <rect x="250" y="40" width="236" height="290" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="368" y="68" text-anchor="middle" font-size="14" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">feature:refine</text>
  <circle cx="280" cy="108" r="11" fill="var(--brand)"/>
  <text x="280" y="112" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">1</text>
  <text x="300" y="104" font-size="14" font-weight="600" fill="var(--fg-strong)">Choose the base</text>
  <text x="300" y="122" font-size="12" fill="var(--fg-muted)">by number or by name</text>
  <circle cx="280" cy="170" r="11" fill="var(--brand)"/>
  <text x="280" y="174" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">2</text>
  <text x="300" y="166" font-size="14" font-weight="600" fill="var(--fg-strong)">Choose the points</text>
  <text x="300" y="184" font-size="12" fill="var(--fg-muted)">taken ones are refused</text>
  <circle cx="280" cy="232" r="11" fill="var(--brand)"/>
  <text x="280" y="236" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">3</text>
  <text x="300" y="228" font-size="14" font-weight="600" fill="var(--fg-strong)">Write and scaffold</text>
  <text x="300" y="246" font-size="12" fill="var(--fg-muted)">asks before overwriting</text>
  <circle cx="280" cy="294" r="11" fill="var(--brand)"/>
  <text x="280" y="298" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">4</text>
  <text x="300" y="290" font-size="14" font-weight="600" fill="var(--fg-strong)">Add to the product</text>
  <text x="300" y="308" font-size="12" fill="var(--fg-muted)">with feature:add</text>

  <line x1="488" y1="82" x2="526" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fref-arrow)"/>
  <line x1="488" y1="195" x2="526" y2="195" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fref-arrow)"/>
  <line x1="488" y1="298" x2="526" y2="298" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fref-arrow)"/>

  <text x="530" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">WRITES</text>
  <rect x="530" y="40" width="210" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="546" y="62" font-size="13" font-weight="600" fill="var(--fg-strong)">pyproject.toml</text>
  <g font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">
    <text x="546" y="84">[tool.splent.refinement]</text>
    <text x="546" y="102">[tool.splent.contract]</text>
  </g>
  <rect x="530" y="136" width="210" height="118" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="546" y="158" font-size="13" font-weight="600" fill="var(--fg-strong)">Skeleton code</text>
  <g font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">
    <text x="546" y="180">models.py, services.py</text>
    <text x="546" y="198">__init__.py, hooks.py</text>
    <text x="546" y="216">routes_&lt;refiner&gt;.py</text>
    <text x="546" y="234">templates/hooks/*.html</text>
  </g>
  <rect x="530" y="266" width="210" height="64" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="546" y="290" font-size="13" font-weight="600" fill="var(--fg-strong)">The active product</text>
  <text x="546" y="310" font-size="12" fill="var(--fg-muted)">declares the refiner</text>
</svg>
<figcaption>It refreshes the contracts of the editable features first, then writes into the refiner and declares it in the product.</figcaption>
</figure>

---

## Example

```bash
splent feature:refine splent_feature_notes_tags
```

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

## Options

| Argument | Description |
|----------|-------------|
| `<refiner_name>` | The feature that becomes the refiner, such as `splent_feature_notes_tags`. |

---

## What it does

1. **Updates the contracts** of every editable feature in the product, so the extension points are current.
2. **Lists the features** with extension points. Answer with a number or a name (see [Choosing the base](#choosing-the-base)).
3. **Shows the other refiners** of that base and what each one claims (see [Other refiners of the base](#other-refiners-of-the-base)).
4. **Asks for the extension points**, one numbered list per category. Type the numbers separated by spaces, or `0` for none. A target another refiner already overrides is marked `(taken by <refiner>)` and cannot be chosen.
   - Models, extended with a mixin
   - Services, overridden by a replacement class
   - Templates, overridden
   - Hook slots the base offers, filled with `register_template_hook`
   - Hooks the base registers, overridden with `replace_template_hook`
   - Routes, added to the base's blueprint (yes or no)
5. **Writes `[tool.splent.refinement]`** in the refiner's `pyproject.toml`. The previous file is backed up, and the result must parse as TOML before it is written.
6. **Scaffolds the code** (see [What it generates](#what-it-generates)).
7. **Updates the refiner's contract.**
8. **Adds the refiner to the active product** with [`feature:add`](/cli/feature/add), which does nothing when it is already there.

### Choosing the base

`Select` takes the number of a listed feature or its name (`notes` or `splent_feature_notes`). A refiner is not offered, since chains of refiners are not supported. Each one with extension points gets a line such as `  editions refines events, so it is not offered. Refine events instead.`, and naming one explains why and asks again.

```
  Select: editions
  editions refines events, and a refiner cannot be refined. Chains of refiners are not supported, so refine events instead.
  Select:
```

Anything else gets `  Type a number from 1 to N, or the name of a feature above.` and the question again.

### Other refiners of the base

When other features of the product already refine the base, the wizard lists them right after `Refining:`, with everything each one declares.

```
  Refining: events

  Other refiners of events
    editions
      extends model Event, adding edition_id
    edition_staff
      extends model Event, adding created_by
```

Each claim is one line, `overrides template <path>`, `overrides service <name>`, `overrides hook <slot>`, `extends model <Model>, adding <attributes>`, `adds routes to <blueprint>`, or `declares no overrides or extensions`. The attributes a mixin adds are read from the refiner's source, as `product:validate` reads them.

| Target | Taken when |
|--------|------------|
| A template path or a service name | Any refiner of the product overrides it |
| A hook slot | Another refiner of the same base overrides it |
| A model | Never. It is marked with who else extends it |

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

Two refiners of one model must still add attributes with different names, which `product:validate` and the boot check. The wizard reads each feature from its copy at the workspace root when there is one, while `product:validate` reads the pinned version, so the two can disagree on what is taken.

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

### The code

| File | What the wizard writes |
|------|------------------------|
| `models.py` | The mixin classes, in place of the scaffold's default `db.Model` |
| `services.py` | The replacement service classes, in place of the scaffold's default service and repository |
| `__init__.py` | The `refine_model()` and `refine_service()` calls |
| `hooks.py` | One stub per filled slot with `register_template_hook(...)`, one per hook override with `replace_template_hook(...)` |
| `templates/hooks/<slot>.html` | One per stub, with the dots of the slot name turned into underscores. It holds a comment naming the slot, so pages that open the slot do not fail with `TemplateNotFound`. Put the slot's markup there |
| `<module>.py`, such as `routes_notes_tags.py` | When you add routes, a module that imports only the base blueprint (`from <ns>.<base> import <base>_bp`) and holds one sample `@<base>_bp.route` view. The framework imports it right before the base registers its blueprint. An existing module is kept |
| `config.py`, `signals.py` | Replaced by a one-line comment while they are still what `feature:create` generated (`cleaned:    <file>`). With your code they are kept (`kept:       <file> (has your code)`) |
| `migrations/env.py` | Never edited. With `FEATURE_TABLES = set()` the framework already migrates the refiner's own tables and the columns its mixins inject. The line reads `kept:       migrations/env.py (the framework migrates the columns the mixin injects)`, or `skipped:    migrations/env.py (not found)` |

```python
# __init__.py
from splent_framework.blueprints.base_blueprint import create_blueprint
from splent_framework.refinement import refine_model, refine_service

from .models import NotesTagsMixin
from .services import NotesServiceWithTags

notes_tags_bp = create_blueprint(__name__)


def init_feature(app):
    refine_model("Notes", NotesTagsMixin)
    refine_service(app, "NotesService", NotesServiceWithTags)
```

A slot passes its context (a per-note slot passes the note), so every hook stub takes `*args, **kwargs`. A hook override uses `replace_template_hook`, which takes the base's callbacks out of the slot and leaves those of other features.

```python
# hooks.py
from splent_framework.hooks.template_hooks import register_template_hook, replace_template_hook
from flask import render_template


def notes_index_before_list(*args, **kwargs):
    """Fill the notes.index.before_list slot."""
    return render_template("hooks/notes_index_before_list.html")


def layout_navbar_authenticated(*args, **kwargs):
    """Replace what the base feature puts in the layout.navbar.authenticated slot."""
    return render_template("hooks/layout_navbar_authenticated.html")


register_template_hook("notes.index.before_list", notes_index_before_list)
replace_template_hook("layout.navbar.authenticated", layout_navbar_authenticated)
```

The output line says what was scaffolded, such as `scaffolded: hooks.py <- 1 hook override(s), with empty templates/hooks/*.html`, or `<n> hook slot(s) and <m> hook override(s)` when there are both.

### Class names

The wizard joins the model or service name with the refiner's suffix. When the refiner's name starts with the base's (`notes_tags` and `notes`), only the rest is used (`Tags`).

| Refiner | Base | Mixin | Service |
|---------|------|-------|---------|
| `notes_tags` refining `notes` | `Notes` | `NotesTagsMixin` | `NotesServiceWithTags` |
| `auth_2fa` refining `auth` | `User` | `User2faMixin` | `AuthenticationServiceWith2fa` |

### Files it will not silently overwrite

Before writing `models.py`, `services.py`, `repositories.py`, `__init__.py` or `hooks.py`, the wizard checks for code you wrote. It overwrites without asking a file that is absent, holds only comments, `pass` or a docstring, has a line that is one of the scaffold comments (`# This is the entry point`, `# Define your models here` and the like), or is exactly what `feature:create` generated for any feature type. So running it right after `feature:create` asks nothing. Anything else gets an `Overwrite it?` prompt that defaults to No, and a kept file is reported as `skipped:    <file> (kept)`.

A `hooks.py` that already has a top-level `register_template_hook(` or `replace_template_hook(` call is left alone (`kept:       hooks.py (already registers hooks)`). Add the `replace_template_hook("<slot>", ...)` call of a new hook override yourself, or startup logs a WARNING that the declared override is never applied.

---

## Special cases

- **A refiner named after a product** (`auth_uvlhub`). Refused before any question, as [`feature:create`](/cli/feature/create#naming) refuses the name: what only one product wants goes in the product, and what several want is a slot or a setting the base should open.
- **The refiner already has `[tool.splent.refinement]`.** The wizard asks `Overwrite?` before doing anything.
- **The refiner is itself refined.** A feature that other features of the product refine cannot become a refiner. The wizard stops with exit code 1.
  ```
    notes_tags refines notes, so notes cannot refine another feature. Chains of refiners are not supported.
  ```

## Requirements

- A selected product (`SPLENT_APP`).
- An editable refiner. The wizard looks for it at the workspace root, then through the product's `features/<namespace>/` links. A link to a pinned snapshot resolves to the read-only copy in `.splent_cache`, so run [`feature:unlock`](/cli/feature/unlock) first.
- A base with at least one extension point in `[tool.splent.contract.extensible]`.

## See also

- [`feature:contract`](/cli/feature/contract). Infer and update feature contracts
- [`feature:xray`](/cli/feature/xray). The composition and refinement map
- [`product:validate`](/cli/product/validate#phase-4-refinement). Check that refiners do not collide
- [Tutorial 6, Extend with refinement](/tutorials/refinement). Step by step
