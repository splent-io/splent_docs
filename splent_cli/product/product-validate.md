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

Validate the product's configuration, compatibility, and dependencies.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent product:validate [--only config|compat|deps] [--pyproject PATH] [--print-config] [--features "feat1,feat2,..."]
```

---

## Description

Runs three validation phases and gives a single verdict.

| Phase | What it checks | Fails when |
|-------|---------------|------------|
| **1. Configuration (UVL)** | Is the feature selection satisfiable? | Mandatory features missing, mutual exclusions violated, cross-tree constraints broken |
| **2. Compatibility (contracts)** | Route, blueprint, model, or service collisions between features | Two features register the same route or blueprint name |
| **3. Dependencies (imports)** | Do Python imports in feature code respect UVL constraints? | A feature imports another without a UVL dependency declaration |

All three phases must pass for the product to be valid.

The configuration phase checks the base `[tool.splent].features` list plus the `features_dev` or `features_prod` list of the current `SPLENT_ENV` (`dev` when it is unset).

The compatibility phase reads the contract of every declared feature. Pinned entries are checked against the contract of the pinned version (the product's feature symlink or the exact cache snapshot), not against an editable checkout of the same feature at the workspace root.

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

  ✅ Product is valid.
```

---

## Options

| Option | Description |
|--------|-------------|
| `--only` | Run a single phase, `config` (UVL SAT), `compat` (contracts), or `deps` (imports). |
| `--pyproject` | Override the `pyproject.toml` path. |
| `--print-config` | Print the resolved feature configuration (0/1 assignment). |
| `--features` | Validate a comma-separated list of features instead of reading from `pyproject.toml`. |

### Running a single phase

```bash
splent product:validate --only config   # Only UVL satisfiability
splent product:validate --only compat   # Only contract compatibility
splent product:validate --only deps     # Only import constraints
```

---

## When to use

- After adding or removing features from a product
- Before running `product:derive` or `product:build` (both run the configuration and compatibility phases as pre-flight). When the contracts have warnings but no errors, the pre-flight goes on and prints `contract no conflicts, N warning(s), run 'splent product:validate' to review`
- In CI/CD pipelines to catch configuration issues early. The command exits with code 2 when any phase fails (`Product validation failed.`) and with 0 when the product is valid, so a pipeline can gate on it

---

## See also

- [`feature:compat`](/cli/feature/compat). Compare two specific features
- [`feature:xray`](/cli/feature/xray). Visualize refinements and hook usage
- [`product:derive`](/cli/product/derive). Full derivation pipeline (runs validate as pre-flight)
- [`product:missing`](/cli/product/missing). List features required but not declared
