---
layout: default
title: feature:compat
parent: Feature Discovery
grand_parent: SPLENT CLI
permalink: /cli/feature/compat
nav_order: 7
---

# feature:compat
{: .no_toc }

Compare two features and report compatibility issues.
{: .fs-4 .fw-300 }

---

## Usage

```
splent feature:compat <feature_a> <feature_b> [--min-severity <level>] [--json]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_a>`, `<feature_b>` | `name`, `namespace/name` or `name@version`. Looked up at the workspace root first (editable), then in `.splent_cache/features/<namespace>/` (the given version, or the first cached one). |
| `--min-severity` | `error`, `warning` or `info` (default). Hide findings below this level. |
| `--json` | Print the findings as a JSON array. |

---

## Description

Compares the contracts of two specific features and reports conflicts. Useful when you want to check a new feature against an existing one before adding it to a product.

What is compared, from each feature's `[tool.splent.contract]`.

| Severity | Finding |
|----------|---------|
| error | The same route, or the same blueprint name, in both |
| warning | The same model class, or the same service class, in both |
| info | A hook slot both fill (both callbacks run), an env var both require, one feature declaring a dependency on the other |

With no findings at or above `--min-severity`, it prints `✅ Compatible.`

For validating all features in a product at once, use [`product:validate`](/cli/product/validate) instead.

---

## Examples

```bash
splent feature:compat splent_feature_auth splent_feature_profile
splent feature:compat splent_feature_auth splent_feature_profile --min-severity error
```

---

## Requirements

- A product must be selected (`SPLENT_APP` set).

---

## See also

- [`product:validate`](/cli/product/validate). Full product validation (SAT + contracts + dependencies)
- [`feature:xray`](/cli/feature/xray). Visualize the refinement and hook map
