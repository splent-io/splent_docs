---
layout: default
title: product:validate
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/validate
nav_order: 3
---

# product:validate
{: .no_toc }

Validate the product's UVL selection, contracts, imports and refiners.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent product:validate [--only config|compat|deps|refinement] [--pyproject PATH] [--print-config] [--features "feat1,feat2,..."]
```

---

## Description

Runs four validation phases and gives a single verdict.

| Phase | What it checks | Fails when |
|-------|---------------|------------|
| **1. Configuration (UVL)** | Is the feature selection satisfiable? | Mandatory features missing, mutual exclusions violated, cross-tree constraints broken |
| **2. Compatibility (contracts)** | Route, blueprint, model, or service collisions between features | Two features register the same route or blueprint name |
| **3. Dependencies (imports)** | Do Python imports in feature code respect UVL constraints? | A feature imports another without a UVL dependency declaration |
| **4. Refinement (refiners)** | Do the product's refiners collide with each other or with their bases? | A refinement declaration the boot would reject, or any collision between refiners (see [below](#phase-4-refinement)) |

All four phases must pass for the product to be valid.

The configuration phase checks the base `[tool.splent].features` list plus the `features_dev` or `features_prod` list of the current `SPLENT_ENV` (`dev` when it is unset).

The compatibility phase reads the contract of every declared feature. Pinned entries are checked against the contract of the pinned version (the product's feature symlink or the exact cache snapshot), not against an editable checkout of the same feature at the workspace root.

### Phase 4. Refinement

The refinement phase applies to the product the rules the framework applies at boot (see [Collisions between refiners](/foundations/extensibility/validation#collisions-between-refiners)), without importing any feature. It reads each feature the product loads (`features` plus the list of the current `SPLENT_ENV`, `dev` by default) from the same copy the boot would use, the editable clone or the snapshot of the pinned version.

- Declarations come from the feature's `pyproject.toml`.
- What each mixin adds and what each base model defines are read from the source, following imports between modules of the feature.
- Template files come from a walk of `templates/`.

Besides the shared rules, it reports two collisions the framework only finds while applying a mixin. Two columns that map to the same table column under different attribute names, and a method marked `@typing.override` over a column or relationship of the base. Any conflict, and any declaration error the boot would raise, fails the product.

The outputs below are illustrative. `seasons` and `festival` are hypothetical refiners of `events`, and `editions` overrides no template of `events`.

```
  4. Refinement  (refiners, splent product:validate --only refinement)
     ❌ [duplicate-override] splent_feature_festival and splent_feature_seasons both override the template events/list.html of splent_feature_events. Only one refiner may override it. Keep the override in one of them, or declare them incompatible in the UVL with !(festival & seasons).
     ❌ [attribute-twice] splent_feature_editions and splent_feature_seasons both add edition_id to the model Event of splent_feature_events. Rename it in one of the mixins, or declare them incompatible in the UVL with !(editions & seasons).
     ✅ No other pair of refiners the UVL model allows together collides (3 refiners)

  ❌ Product validation failed.
```

A feature with no local copy cannot be read, so it is listed as `⚠️  <names> was not checked, there is no local copy of it`.

Then the phase checks the **whole SPL**. Every pair of refiners of the SPL that has a local copy is run through the rules. For each pair that collides, the same SAT machinery as phase 1 asks the UVL model whether a product may select both. If it may, the phase prints a warning with the constraint that would rule the pair out. A warning never fails the product, which may not select the pair at all.

```
  4. Refinement  (refiners, splent product:validate --only refinement)
     ✅ No collisions between the refiners of this product (1 refiner)
     ⚠️  The UVL model allows festival and seasons in one product, and they collide. Add !(festival & seasons) to its constraints.
         splent_feature_festival and splent_feature_seasons both override the template events/list.html of splent_feature_events. Only one refiner may override it. Keep the override in one of them, or declare them incompatible in the UVL with !(festival & seasons).
```

Pairs already in the product are reported once, as errors of the product part. The SPL part compares refiner with refiner (`duplicate-override` and `attribute-twice`). A problem of a single refiner the product does not select (a chain, a shadowed base attribute, a template rule) shows when a product that selects it is validated. Other lines it may print are `✅ The SPL has one refiner, so no pair of refiners can collide`, `✅ The SPL has no refiners`, `ℹ️  <names> were not checked across the SPL, there is no local copy of them`, `⚠️  <a> and <b> collide, and whether the UVL model allows them in one product could not be checked (<reason>). If it does, add !(a & b) to its constraints.` when the SAT check cannot decide and, without a UVL model, `ℹ️  The SPL was not checked, its UVL model is not available`.

The source is read, not run. A class body is read as if every branch of an `if` in it ran, so an attribute a mixin adds only under a runtime condition can be reported as a collision the boot would not raise. A decorator the check does not know is taken to keep the `@typing.override` mark.

---

## Example output

```
  Validating my_first_app...

  1. Configuration  (UVL — splent product:validate --only config)
     ✅ Feature selection is satisfiable (9 features)

  2. Compatibility  (contracts — splent product:validate --only compat)
     ✅ No collisions detected
     ℹ️  3 informational note(s)

  3. Dependencies  (imports — splent product:validate --only deps)
     ✅ All imports respect UVL constraints (12 checks)

  4. Refinement  (refiners, splent product:validate --only refinement)
     ✅ No refiners in this product
     ✅ The SPL has no refiners

  ✅ Product is valid.
```

---

## Options

| Option | Description |
|--------|-------------|
| `--only` | Run a single phase, `config` (UVL SAT), `compat` (contracts), `deps` (imports) or `refinement` (refiners). |
| `--pyproject` | Override the `pyproject.toml` path. |
| `--print-config` | Print the resolved feature configuration (0/1 assignment). |
| `--features` | Validate a comma-separated list of features instead of reading from `pyproject.toml`. |

### Running a single phase

```bash
splent product:validate --only config   # Only UVL satisfiability
splent product:validate --only compat   # Only contract compatibility
splent product:validate --only deps     # Only import constraints
splent product:validate --only refinement   # Only collisions between refiners
```

---

## When to use

- After adding or removing features from a product
- Before running `product:derive` or `product:build` (both run the configuration and compatibility phases, and the product part of the refinement phase, as pre-flight). When the contracts have warnings but no errors, the pre-flight goes on and prints `contract no conflicts, N warning(s), run 'splent product:validate' to review`
- In CI/CD pipelines to catch configuration issues early. The command exits with code 2 when any phase fails, the refinement phase included (`Product validation failed.`), and with 0 when the product is valid, so a pipeline can gate on it. SPL warnings of the refinement phase do not change the exit code

---

## See also

- [`feature:compat`](/cli/feature/compat). Compare two specific features
- [`feature:xray`](/cli/feature/xray). Visualize refinements and hook usage
- [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose). Why refiners are kept few and shallow
- [`product:derive`](/cli/product/derive). Full derivation pipeline (runs validate as pre-flight)
- [`product:missing`](/cli/product/missing). List features required but not declared
