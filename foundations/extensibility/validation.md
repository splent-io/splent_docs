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

The framework checks refinement declarations, and the collisions between refiners, every time the app starts. The CLI runs the same rules before that, so an invalid or colliding refinement never reaches a running product.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## One set of rules, three places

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

| Where | When | What happens on a collision |
|-------|------|-----------------------------|
| [`feature:refine`](/cli/feature/refine) | While you configure a refiner | Refiners are not offered as a base, and a target another refiner overrides is shown as taken |
| [`product:validate`](/cli/product/validate) | Before boot, and in the pre-flight of `product:derive` and `product:build` | Phase 4 fails the product. Two refiners the UVL allows together that collide get a warning with the `!(a & b)` constraint to add |
| The boot | When the product starts | One `FeatureError` listing every collision, in strict and non-strict mode alike |

---

## Startup validation

At startup, `FeatureManager` reads `[tool.splent.contract.extensible]` from every base feature and `[tool.splent.refinement]` from every refiner, and `validate_refinements()` (`refinement/validator.py`) checks them. Each error starts with the refiner's name.

| Rule | Error message |
|------|---------------|
| The base feature is in the product | `"<refiner>: refines 'shop' but it is not declared in the product."` |
| An override targets an extensible service, template or hook | `"<refiner>: overrides service 'X' from shop, but shop does not declare it as extensible."` |
| An extended model is declared extensible | `"<refiner>: extends model 'X' from shop, but shop does not declare it as extensible."` |
| Added routes target a base with `routes = true` | `"<refiner>: adds routes to blueprint 'x_bp' from shop, but shop does not declare routes as extensible."` |

If any rule fails, the app does not start. The `FeatureError` begins `Refinement validation failed:` and lists every error, before any collision is reported. Model extensions are **additive**, unlike overrides, so several refiners may add their own columns to one extensible model as long as the names do not collide.

---

## Collisions between refiners

Once the declarations are valid, and before any feature loads, `FeatureManager` collects what each refiner declares and brings (the imported mixin classes, the base model classes, the `templates/` folders found through each package) and calls `find_conflicts`.

| Code | Collision | Fix the message suggests |
|------|-----------|--------------------------|
| `chain` | A refiner refines a feature that is itself a refiner | Refine the original base directly |
| `duplicate-override` | Two refiners override the same template path or service name anywhere in the product, or the same hook slot among the refiners of one base | Keep the override in one of them, or `!(a & b)` in the UVL |
| `attribute-twice` | Two refiners of one base add an attribute with the same name to the same model, or two columns that map to the same table column | Rename it in one mixin, or `!(a & b)` in the UVL |
| `shadows-base` | A refiner adds an attribute its base model defines. Only a method, property, classmethod or staticmethod marked with `@typing.override` may, and never over a column or relationship | Rename it, or mark the method with `@typing.override` |
| `undeclared-template` | A refiner ships a template its base also ships, without declaring it in `overrides.templates` | Declare it, or rename or remove the file |
| `missing-template` | A refiner declares a template override it does not ship | Add the file, or remove the declaration |
| `duplicate-route` | A route added through `extends.routes` repeats a URL of the base blueprint or of another refiner for an overlapping HTTP method, found when the blueprint is registered | Give the route another URL |

```
The refiners of this product collide, so it cannot start.
  - splent_feature_collections and splent_feature_sales both add collection_id to the model Item of splent_feature_shop. Rename it in one of the mixins, or declare them incompatible in the UVL with !(collections & sales).
```

The same checks run again as each piece is applied, for what the declarations do not show. A collision found while applying a mixin (from a `refine_model` call nobody declared, which also logs a WARNING asking to declare it), two different definitions of one attribute in one refiner, and a `refine_service` or `replace_template_hook` call without its declaration all stop startup with the same wording. See [Refinement](/foundations/extensibility/refinement).

---

## CLI validation

```bash
splent product:validate --only refinement
```

Phase 4 of [`product:validate`](/cli/product/validate) runs the declaration rules and every collision rule on the product's features without importing any of them. Declarations come from each feature's `pyproject.toml` (the working copy, or the snapshot of the pinned version), mixin and model attributes from reading the source, and template files from walking `templates/`. Any error fails the product. It also checks the whole SPL, and warns about each pair of refiners that collide and that the UVL model allows in one product.

```
  4. Refinement  (refiners, splent product:validate --only refinement)
     ✅ No collisions between the refiners of this product (1 refiner)
     ⚠️  The UVL model allows collections and sales in one product, and they collide. Add !(collections & sales) to its constraints.
         splent_feature_collections and splent_feature_sales both add collection_id to the model Item of splent_feature_shop. Rename it in one of the mixins, or declare them incompatible in the UVL with !(collections & sales).
```

`product:derive` and `product:build` run the product part in their pre-flight, so colliding refiners stop a derivation before anything is built.

Reading the source makes two assumptions. A class body is read as if every branch of an `if` in it ran, so an attribute a mixin adds only under a runtime condition can be reported as a collision the boot would not see. A decorator it does not know is taken to keep the `@typing.override` mark, as `functools.wraps` does. The boot still checks the live classes.

```bash
splent feature:xray --validate
```

Runs the declaration rules without starting Flask. It does not check collisions, which is what [`product:validate --only refinement`](/cli/product/validate#phase-4-refinement) is for.

### Visualising refinements

```bash
splent feature:xray
```

```
  splent_feature_notes (refined by splent_feature_notes_tags)
       service: NotesService  ← overridden by splent_feature_notes_tags
         model: Notes  ← extended by splent_feature_notes_tags
          hook: notes.create.form_extra  ← splent_feature_notes_tags
          hook: notes.index.before_list  ← splent_feature_notes_tags
          hook: notes.index.note_extra  ← splent_feature_notes_tags
```

`--full` shows every extensible point, not just the active connections.

---

## See also

- [Extension points](/foundations/extensibility/extension-points). Declaring what can be overridden
- [Refinement](/foundations/extensibility/refinement). The override mechanism
- [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose). Choosing the lightest mechanism
- [`feature:xray`](/cli/feature/xray). Visualise refinements
- [`product:validate`](/cli/product/validate). Full product validation
