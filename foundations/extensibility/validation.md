---
layout: default
title: Validation
parent: Extensibility
grand_parent: Foundations
permalink: /foundations/extensibility/validation
nav_order: 5
---

# Validation guardrails
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Introduction

The framework checks refinement declarations, and the collisions between refiners, every time your app starts. The CLI runs the same rules earlier, so an invalid or colliding refinement never reaches a running product.

```bash
splent product:validate --only refinement
```

```
  4. Refinement  (refiners, splent product:validate --only refinement)
     ✅ No collisions between the refiners of this product (1 refiner)
```

---

## Where the rules run
{: #one-set-of-rules-three-places }

<figure class="splent-figure">
<svg viewBox="0 0 760 206" role="img" aria-labelledby="val-fig-title">
  <title id="val-fig-title">The same refinement rules run in the wizard, in product:validate and at boot</title>
  <defs>
    <marker id="val-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="230" y="16" width="300" height="62" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="380" y="42" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">splent_framework.refinement.conflicts</text>
  <text x="380" y="63" text-anchor="middle" font-size="12" fill="var(--fg-muted)">find_conflicts, the collision rules</text>

  <path d="M 380 80 V 98 H 133 V 118" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#val-arrow)"/>
  <line x1="380" y1="80" x2="380" y2="118" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#val-arrow)"/>
  <path d="M 380 80 V 98 H 627 V 118" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#val-arrow)"/>

  <rect x="20" y="122" width="226" height="68" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="133" y="146" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">feature:refine</text>
  <text x="133" y="166" text-anchor="middle" font-size="11" fill="var(--fg-muted)">while you configure a refiner,</text>
  <text x="133" y="181" text-anchor="middle" font-size="11" fill="var(--fg-muted)">taken targets cannot be chosen</text>

  <rect x="267" y="122" width="226" height="68" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="380" y="146" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">product:validate</text>
  <text x="380" y="166" text-anchor="middle" font-size="11" fill="var(--fg-muted)">phase 4, before boot,</text>
  <text x="380" y="181" text-anchor="middle" font-size="11" fill="var(--fg-muted)">reads the source, imports nothing</text>

  <rect x="514" y="122" width="226" height="68" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="627" y="146" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">The boot</text>
  <text x="627" y="166" text-anchor="middle" font-size="11" fill="var(--fg-muted)">FeatureError before any</text>
  <text x="627" y="181" text-anchor="middle" font-size="11" fill="var(--fg-muted)">mixin is applied</text>
</svg>
<figcaption>The boot reads the live classes, <code>product:validate</code> the same facts statically, so both reach the same verdict.</figcaption>
</figure>

| Where | When | On a collision |
|-------|------|----------------|
| [`feature:refine`](/cli/feature/refine) | While you configure a refiner | A taken target is shown as taken, and a refiner is not offered as a base |
| [`product:validate`](/cli/product/validate) | Before boot, and before `product:derive` and `product:build` | Phase 4 fails the product |
| The boot | When the product starts | One `FeatureError` lists every collision, and the app does not start |

---

## What a declaration must respect
{: #startup-validation }

Each refiner may only touch what its base declares extensible in `[tool.splent.contract.extensible]`. If a rule fails, the app stops with `Refinement validation failed:` and every error.

| Rule | Error |
|------|-------|
| The base is in the product | `<refiner>: refines 'shop' but it is not declared in the product.` |
| An overridden service, template or hook is extensible | `<refiner>: overrides service 'X' from shop, but shop does not declare it as extensible.` |
| An extended model is extensible | `<refiner>: extends model 'X' from shop, but shop does not declare it as extensible.` |
| Added routes target a base with `routes = true` | `<refiner>: adds routes to blueprint 'x_bp' from shop, but shop does not declare routes as extensible.` |

---

## Collisions between refiners
{: #collisions-between-refiners }

Once the declarations are valid, and before any feature loads, the framework compares what every refiner declares and brings.

```
The refiners of this product collide, so it cannot start.
  - splent_feature_collections and splent_feature_sales both add collection_id to the model Item of splent_feature_shop. Rename it in one of the mixins, or declare them incompatible in the UVL with !(collections & sales).
```

| Code | Collision | Fix |
|------|-----------|-----|
| `chain` | A refiner refines another refiner | Refine the original base |
| `duplicate-override` | Two refiners override the same template or service, or the same slot of one base | Keep it in one, or `!(a & b)` in the UVL |
| `attribute-twice` | Two refiners add the same attribute, or the same table column, to one model | Rename it in one mixin, or `!(a & b)` |
| `shadows-base` | A refiner adds an attribute its base model defines | Rename it, or mark a method with `@typing.override` |
| `undeclared-template` | A refiner ships a template its base ships, without declaring it | Declare it, or rename the file |
| `missing-template` | A refiner declares a template override it does not ship | Add the file, or drop the declaration |
| `duplicate-route` | An added route repeats a URL for the same method | Give the route another URL |

The same checks run again as each piece is applied, so an undeclared `refine_service` or `replace_template_hook` call stops startup with the same wording.

---

## Checking before boot
{: #cli-validation }

Phase 4 of [`product:validate`](/cli/product/validate#phase-4-refinement) runs every rule without importing any feature. It reads declarations from each `pyproject.toml`, mixin attributes from the source, and templates from `templates/`. It also checks the whole SPL, and warns about each pair of colliding refiners the UVL allows together.

```
     ⚠️  The UVL model allows collections and sales in one product, and they collide. Add !(collections & sales) to its constraints.
```

[`feature:xray --validate`](/cli/feature/xray) runs the declaration rules without Flask, but not the collision rules.

{: .note }
> Reading the source assumes every branch of an `if` in a class body runs, and that an unknown decorator keeps the `@typing.override` mark. The boot still checks the live classes.

---

## Seeing who refines what
{: #visualising-refinements }

```bash
splent feature:xray
```

```
  splent_feature_notes (refined by splent_feature_notes_tags)
       service: NotesService  ← overridden by splent_feature_notes_tags
         model: Notes  ← extended by splent_feature_notes_tags
          hook: notes.create.form_extra  ← splent_feature_notes_tags
```

`--full` shows every extensible point, not only the ones in use.

---

## See also

- [Extension points](/foundations/extensibility/extension-points), declaring what can be overridden
- [Refinement](/foundations/extensibility/refinement), the override mechanism
- [`product:validate`](/cli/product/validate), the full product validation
