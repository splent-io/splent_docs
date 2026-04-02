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

---

## Description

Compares the contracts of two specific features and reports conflicts. Useful when you want to check a new feature against an existing one before adding it to a product.

For validating all features in a product at once, use [`product:validate`](/cli/product/validate) instead.

---

## Examples

```bash
splent feature:compat splent_feature_auth splent_feature_profile
splent feature:compat splent_feature_auth splent_feature_profile --min-severity error
```

---

## See also

- [`product:validate`](/cli/product/validate) — full product validation (SAT + contracts + dependencies)
- [`feature:xray`](/cli/feature/xray) — visualize the refinement and hook map
