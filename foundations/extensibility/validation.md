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

The framework validates refinement declarations and the collisions between refiners at startup, and the CLI runs the same rules before the product starts, so an invalid or colliding refinement never reaches a running product.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Startup validation

At startup, `FeatureManager` reads `[tool.splent.contract.extensible]` from every base feature and `[tool.splent.refinement]` from every refiner, and `validate_refinements()` (`refinement/validator.py`) checks them. Each error is prefixed with the refiner's name.

| Rule | Error message |
|------|---------------|
| Base feature exists in product | `"<refiner>: refines 'auth' but it is not declared in the product."` |
| Override targets an extensible point (service, template, hook) | `"<refiner>: overrides service 'X' from auth, but auth does not declare it as extensible."` |
| Extended model is declared extensible | `"<refiner>: extends model 'X' from auth, but auth does not declare it as extensible."` |
| Added routes target a base with `routes = true` | `"<refiner>: adds routes to blueprint 'x_bp' from auth, but auth does not declare routes as extensible."` |

Model extensions are **additive**, unlike overrides. Several refiners may each add their own columns to the same extensible model, as long as the names do not collide (see below).

If any rule fails, the app refuses to start with a `FeatureError` that begins `Refinement validation failed:` and lists every error. These declaration errors are reported before the collisions.

---

## Collisions between refiners

Once the declarations are valid and before any feature loads, `FeatureManager` collects what each refiner declares and brings (the imported mixin classes, the base model classes, the `templates/` folders found through each package) and calls `find_conflicts` from `splent_framework.refinement.conflicts`. The CLI calls the same function on the same facts read statically, so the boot and [`product:validate`](/cli/product/validate) agree.

| Code | Collision | Fix the message suggests |
|------|-----------|--------------------------|
| `chain` | A refiner refines a feature that is itself a refiner | Refine the original base directly |
| `duplicate-override` | Two refiners override the same template path or service name anywhere in the product, or the same hook slot among the refiners of one base | Keep the override in one of them, or `!(a & b)` in the UVL |
| `attribute-twice` | Two refiners of one base add an attribute with the same name to the same model, or two columns that map to the same table column | Rename it in one mixin, or `!(a & b)` in the UVL |
| `shadows-base` | A refiner adds an attribute its base model already defines. Only a method, property, classmethod or staticmethod marked with `@typing.override` may, and never over a column or relationship | Rename it, or mark the method with `@typing.override` |
| `undeclared-template` | A refiner ships a template its base also ships, without declaring it in `overrides.templates` | Declare it, or rename or remove the file |
| `missing-template` | A refiner declares a template override it does not ship | Add the file, or remove the declaration |
| `duplicate-route` | A route added through `extends.routes` repeats a URL of the base blueprint or of another refiner for an overlapping HTTP method (found when the blueprint is registered) | Give the route another URL |

Any collision stops startup with one `FeatureError`, in strict and non-strict mode alike.

```
The refiners of this product collide, so it cannot start.
  - splent_feature_editions and splent_feature_seasons both add edition_id to the model Event of splent_feature_events. Rename it in one of the mixins, or declare them incompatible in the UVL with !(editions & seasons).
```

The same checks run again as each piece is applied, as a last defence for what the declarations do not show. A collision found while applying a mixin (for example from a feature that calls `refine_model` without declaring it, which also logs a WARNING asking to declare it), two different definitions of one attribute in one refiner, and a `refine_service` or `replace_template_hook` call without its declaration all stop startup with the same wording. See [Refinement](/foundations/extensibility/refinement) for each mechanism.

---

## CLI validation

```bash
splent product:validate --only refinement
```

Phase 4 of [`product:validate`](/cli/product/validate) runs the declaration rules and every collision rule on the product's features without importing any of them. Declarations come from each feature's `pyproject.toml` (the editable clone, or the snapshot of the pinned version), mixin and model attributes from a reading of the source, and template files from a walk of `templates/`. Any error fails the product. It also checks the whole SPL. Each pair of refiners that collide and that the UVL model allows in one product gets a warning with the constraint to add.

```
  4. Refinement  (refiners, splent product:validate --only refinement)
     ✅ No collisions between the refiners of this product (1 refiner)
     ⚠️  The UVL model allows editions and seasons in one product, and they collide. Add !(editions & seasons) to its constraints.
         splent_feature_editions and splent_feature_seasons both add edition_id to the model Event of splent_feature_events. Rename it in one of the mixins, or declare them incompatible in the UVL with !(editions & seasons).
```

`product:derive` and `product:build` run the product part in their pre-flight, so colliding refiners stop a derivation before anything is built.

The source is read, not run, so the check makes two assumptions. A class body is read as if every branch of an `if` in it ran, so an attribute a mixin adds only under a runtime condition can be reported as a collision the boot would not see. A decorator it does not know is taken to keep the `@typing.override` mark, as `functools.wraps` does. The boot still checks the live classes.

```bash
splent feature:xray --validate
```

Runs the declaration rules without starting Flask. It does not check collisions between refiners. [`product:validate --only refinement`](/cli/product/validate#phase-4-refinement) does.

### Visualizing refinements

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

Use `--full` to see all extensible points, not just active connections.

---

## See also

- [Extension points](/foundations/extensibility/extension-points). Declaring what can be overridden
- [Refinement](/foundations/extensibility/refinement). The override mechanism
- [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose). Choosing the lightest mechanism
- [`feature:xray`](/cli/feature/xray). Visualize refinements
- [`product:validate`](/cli/product/validate). Full product validation
