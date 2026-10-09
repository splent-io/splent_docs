---
layout: default
title: feature:list
parent:  Feature Discovery
grand_parent: SPLENT CLI
permalink: /cli/feature/list
nav_order: 1
---

# feature:list
{: .no_toc }

List all features declared in the active product, grouped by environment.

---

## Usage

```
splent feature:list
```

---

## Example output

```
  All environments — [tool.splent.features] (5):
    - splent-io/splent_feature_auth@v1.2.7
    - splent-io/splent_feature_public@v1.2.7
    - splent-io/splent_feature_redis@v1.2.7
    - splent-io/splent_feature_mail@v1.2.7
    - splent-io/splent_feature_profile@v1.2.7

  Dev only — [tool.splent.features_dev] (1):
    - splent-io/splent_feature_debug@v1.0.0

  Prod only — [tool.splent.features_prod] (1):
    - splent-io/splent_feature_monitoring@v1.0.0

  Total: 7 features
```

---

## Description

Reads the active product's `pyproject.toml` and displays features from three groups.

| Group | pyproject.toml key | When loaded |
|-------|-------------------|-------------|
| **All environments** | `[tool.splent].features` | Always |
| **Dev only** | `[tool.splent].features_dev` | Only when the product runs in dev (`SPLENT_ENV=dev`, or `--dev` on `product:up`) |
| **Prod only** | `[tool.splent].features_prod` | Only when the product runs in prod (`SPLENT_ENV=prod`, or `--prod` on `product:up`) |

Empty groups are hidden from the output. When no group has any feature, the command prints `ℹ️  No features declared in pyproject.toml.` instead.

A malformed `pyproject.toml` stops the command with a clean error and exit 1, for example `Error: Invalid TOML in <path>: <detail>` or `Error: [tool.splent.features_dev] in <path> must be a list, got str`.

---

## Requirements

- A product must be selected (`SPLENT_APP` set).

## See also

- [feature:status](/cli/feature/status). Show lifecycle state of each feature
- [feature:order](/cli/feature/order). Show UVL-based load order
- [pyproject.toml reference](/foundations/sources-of-truth/pyproject). Feature group format
