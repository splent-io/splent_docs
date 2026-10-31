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

`feature:refine` turns a feature into a refiner of another one, through an interactive wizard. You pick the base and its extension points, and the wizard declares the refinement, scaffolds the code and adds the refiner to your product. Check first whether filling the base's hook slots is enough (see [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose)).

```bash
splent feature:refine splent_feature_notes_tags
```

```
  Step 1: Which feature do you want to refine?

    1. notes
       1 service(s), 1 model(s), 3 template(s), 1 hook(s), routes

  Select: 1
  ...
  Select models to extend (space-separated numbers, or 0 for none) [0]: 1
    mixin: Notes <- NotesTagsMixin
  ...
  Write to pyproject.toml and scaffold code? [Y/n]: y
  pyproject.toml updated.
  scaffolded: models.py <- NotesTagsMixin
  scaffolded: __init__.py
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

Answer `Select` with a number or a name (`notes` or `splent_feature_notes`). Then answer each kind of point with numbers separated by spaces, or `0` for none. The contracts of your editable features are refreshed first.

| Point | What the refiner does |
|-------|-----------------------|
| Models | Extends them with a mixin |
| Services | Overrides them with a replacement class |
| Templates | Overrides them |
| Hook slots the base offers | Fills them with `register_template_hook` |
| Hooks the base registers | Overrides them with `replace_template_hook` |
| Routes | Adds them to the base's blueprint (yes or no) |

A refiner is never offered as a base, since chains of refiners are not supported.

---

## Sharing a base with other refiners
{: #other-refiners-of-the-base }

When other refiners of the base are in your product, the wizard lists what each one claims.

```
  Refining: shop

  Other refiners of shop
    collections
      extends model Item, adding collection_id
    shop_staff
      extends model Item, adding created_by
```

A taken target is marked `(taken by <refiner>)` and cannot be chosen.

| Target | Taken when |
|--------|------------|
| A template or a service | Any refiner of the product overrides it |
| A hook | Another refiner of the same base overrides it |
| A model | Never. It shows who else extends it |

Two refiners of one model must add attributes with different names, which [`product:validate`](/cli/product/validate#phase-4-refinement) checks.

---

## What it writes
{: #what-it-generates }

The refinement goes into the refiner's `pyproject.toml`, after a backup.

```toml
[tool.splent.refinement]
refines = "splent_feature_notes"

[tool.splent.refinement.extends]
models = [{ target = "Notes", mixin = "NotesTagsMixin" }]

[tool.splent.refinement.overrides]
services = [{ target = "NotesService", replacement = "NotesServiceWithTags" }]
```

Then it scaffolds the code.

| File | What you get |
|------|--------------|
| `models.py` | The mixin classes, instead of the scaffold's `db.Model` |
| `services.py` | The replacement classes. `repositories.py` becomes a comment |
| `__init__.py` | The blueprint, `refine_model()` and `refine_service()` in `init_feature`, and `inject_context_vars` |
| `hooks.py` | One `*args, **kwargs` stub per slot you fill (`register_template_hook`) or hook you override (`replace_template_hook`) |
| `templates/hooks/<slot>.html` | One per stub, dots turned into underscores. Put the markup there |
| `routes_<refiner>.py` | A sample view on the base blueprint. Import only that blueprint at module level |
| `config.py`, `signals.py` | A one-line comment, unless they hold your code |
| `migrations/env.py` | Untouched. The framework migrates the injected columns |

Class names join the target with the refiner's name minus the base's, so `notes_tags` gets `NotesTagsMixin` and `NotesServiceWithTags`. Last, the wizard updates the refiner's contract and runs [`feature:add`](/cli/feature/add).

---

## Running it on code you already wrote

The wizard overwrites a code file without asking only when it is absent, holds only comments, `pass` or a docstring, or is still what `feature:create` wrote. Anything else gets `Overwrite it?`, which defaults to No.

{: .warning }
> A `hooks.py` that already registers hooks is kept. Add the `replace_template_hook("<slot>", ...)` call of a new override yourself, or startup warns that it is never applied.

---

## Reference

### Arguments

| Argument | Description |
|----------|-------------|
| `REFINER_NAME` | The feature that becomes the refiner, such as `splent_feature_notes_tags` |

### Errors

| Message | What to do |
|---------|------------|
| `<refiner> not found in workspace.` | Check the name |
| `<x> refines <refiner>, so <refiner> cannot refine another feature.` | Pick another refiner |
| `<refiner> is named after the product ...` | Rename it (see [Naming](/cli/feature/create#naming)) |
| `Refinement already configured (refines: ...)` | Answer `Overwrite?` with yes |
| `No features with extensible points found in this product.` | Declare `[tool.splent.contract.extensible]` in the base |
| `Nothing selected. Aborting.` | Choose at least one point |
| `Refusing to write pyproject.toml: the result is not valid TOML.` | Fix it by hand |

All but `Refinement already configured` and `Nothing selected` exit 1.

---

## Requirements

- A selected product (`SPLENT_APP`).
- An editable refiner, at the workspace root or behind the product's `features/` link. Run [`feature:unlock`](/cli/feature/unlock) on a pinned one first.
- A base with at least one extension point in `[tool.splent.contract.extensible]`.

---

## See also

- [`feature:xray`](/cli/feature/xray) maps composition and refinement.
- [`product:validate`](/cli/product/validate#phase-4-refinement) checks that refiners do not collide.
- [Tutorial 6, Extend with refinement](/tutorials/refinement) walks through it step by step.
