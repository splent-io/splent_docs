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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`feature:refine` turns a feature into a refiner of another one, through an interactive wizard. You pick the base and its extension points, and the wizard declares the refinement, scaffolds the code and adds the refiner to your product. Before you write a refiner, check whether filling the base's hook slots is enough (see [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose)).

```bash
splent feature:refine splent_feature_notes_tags
```

```
  Updating editable feature contracts...

  feature:refine
  ────────────────────────────────────────────────────────

  Step 1: Which feature do you want to refine?

    1. notes
       1 service(s), 1 model(s), 3 template(s), 1 hook(s), routes

  Select: 1

  Refining: notes

  Step 2: What do you want to do?

  Models (extend with mixins)

  Available models to extend:
    1. Notes
    0. (none)

  Select models to extend (space-separated numbers, or 0 for none) [0]: 1
    mixin: Notes <- NotesTagsMixin
  ...

  Step 3: Review
  ...
  Write to pyproject.toml and scaffold code? [Y/n]: y
  pyproject.toml updated.
  scaffolded: models.py <- NotesTagsMixin
  scaffolded: __init__.py
  cleaned:    signals.py
  cleaned:    config.py
  kept:       migrations/env.py (the framework migrates the columns the mixin injects)
  contract updated.
  ...

  done.
```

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

## Choosing the base and its points
{: #choosing-the-base }

At `Select`, type the number of a listed feature or its name (`notes` or `splent_feature_notes`). The wizard refreshes the contracts of your editable features first, so the list is current.

Then it asks about each kind of point. Type the numbers separated by spaces, or `0` for none.

| Point | What the refiner does |
|-------|-----------------------|
| Models | Extends them with a mixin |
| Services | Overrides them with a replacement class |
| Templates | Overrides them |
| Hook slots the base offers | Fills them with `register_template_hook` |
| Hooks the base registers | Overrides them with `replace_template_hook` |
| Routes | Adds them to the base's blueprint (yes or no) |

A refiner is never offered as a base, since chains of refiners are not supported. Naming one tells you which base to refine instead.

---

## Sharing a base with other refiners
{: #other-refiners-of-the-base }

When other features of your product already refine the base, the wizard lists what each one claims.

```
  Refining: shop

  Other refiners of shop
    collections
      extends model Item, adding collection_id
    shop_staff
      extends model Item, adding created_by
```

A target another refiner holds is marked and cannot be chosen.

```
  Available templates to override:
    1. shop/list.html  (taken by sales)
    2. shop/detail.html
    0. (none)
```

| Target | Taken when |
|--------|------------|
| A template or a service | Any refiner of the product overrides it |
| A hook | Another refiner of the same base overrides it |
| A model | Never. It shows who else extends it |

Two refiners of one model must still add attributes with different names. [`product:validate`](/cli/product/validate#phase-4-refinement) checks that.

---

## What it writes
{: #what-it-generates }

The refinement goes into the refiner's `pyproject.toml`. The old file is backed up, and the new one must parse before it is written.

```toml
[tool.splent.refinement]
refines = "splent_feature_notes"

[tool.splent.refinement.extends]
models = [{ target = "Notes", mixin = "NotesTagsMixin" }]

[tool.splent.refinement.overrides]
services = [{ target = "NotesService", replacement = "NotesServiceWithTags" }]
```

And it scaffolds the code.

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


def inject_context_vars(app):
    return {}
```

| File | What you get |
|------|--------------|
| `models.py` | The mixin classes, instead of the scaffold's `db.Model` |
| `services.py` | The replacement classes. `repositories.py` becomes a comment, since a refiner uses the base's repository |
| `__init__.py` | The `refine_model()` and `refine_service()` calls |
| `hooks.py` | One stub per slot you fill (`register_template_hook`) or hook you override (`replace_template_hook`). Each stub takes `*args, **kwargs` |
| `templates/hooks/<slot>.html` | One per stub, the slot's dots turned into underscores. It holds a comment, so pages that open the slot render. Put the markup there |
| `routes_<refiner>.py` | When you add routes, one sample view on the base blueprint. It imports only that blueprint, because the framework imports the module right before the base registers it |
| `config.py`, `signals.py` | A one-line comment, while they are still the scaffold. Your code is kept |
| `migrations/env.py` | Untouched. The framework already migrates the columns the mixins inject |

Then the wizard updates the refiner's contract and adds it to your product with [`feature:add`](/cli/feature/add).

Class names join the target with the refiner's name, minus the base's prefix. `notes_tags` refining `notes` gets `NotesTagsMixin` and `NotesServiceWithTags`.

---

## Running it on code you already wrote

The wizard overwrites `models.py`, `services.py`, `repositories.py`, `__init__.py` and `hooks.py` without asking only when the file is absent, holds only comments, `pass` or a docstring, or is still what `feature:create` wrote. So right after `feature:create` it asks nothing.

Anything else gets `Overwrite it?`, which defaults to No. A kept file shows as `skipped:    <file> (kept)`.

{: .warning }
> A `hooks.py` that already calls `register_template_hook(` or `replace_template_hook(` at top level is kept as it is. Add the `replace_template_hook("<slot>", ...)` call of a new hook override yourself, or startup logs that the override is never applied.

---

## Reference

### Arguments

| Argument | Description |
|----------|-------------|
| `REFINER_NAME` | The feature that becomes the refiner, such as `splent_feature_notes_tags` |

### Errors

| Message | What to do |
|---------|------------|
| `<refiner> not found in workspace.` | Create it with `feature:create`, or check the name |
| `<x> refines <refiner>, so <refiner> cannot refine another feature.` | A refined feature cannot become a refiner. Exits 1 |
| `<refiner> is named after the product ...` | Rename it for what it does (see [Naming](/cli/feature/create#naming)). Exits 1 |
| `Refinement already configured (refines: ...)` | Answer `Overwrite?` with yes to start again |
| `No features with extensible points found in this product.` | Give the base a `[tool.splent.contract.extensible]` table. Exits 1 |
| `Nothing selected. Aborting.` | Choose at least one point |
| `Refusing to write pyproject.toml: the result is not valid TOML.` | Fix the refiner's `pyproject.toml` by hand. Exits 1 |

---

## Requirements

- A selected product (`SPLENT_APP`).
- An editable refiner. The wizard looks for it at the workspace root, then through the product's `features/` links. A pinned one resolves to its read-only snapshot, so run [`feature:unlock`](/cli/feature/unlock) first.
- A base with at least one extension point in `[tool.splent.contract.extensible]`.

---

## See also

- [`feature:contract`](/cli/feature/contract) infers and updates feature contracts.
- [`feature:xray`](/cli/feature/xray) maps composition and refinement.
- [`product:validate`](/cli/product/validate#phase-4-refinement) checks that refiners do not collide.
- [Tutorial 6, Extend with refinement](/tutorials/refinement) walks through it step by step.
