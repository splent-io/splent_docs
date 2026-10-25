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

Lists the features the active product declares in its `pyproject.toml`, grouped by the environment that loads them.

---

## Example

```bash
splent feature:list
```

```
  All environments — [tool.splent.features] (5):
    - splent-io/splent_feature_notes@v1.2.7
    - splent-io/splent_feature_landing@v1.2.7
    - splent-io/splent_feature_cache@v1.2.7
    - splent-io/splent_feature_mailer@v1.2.7
    - splent-io/splent_feature_reports@v1.2.7

  Dev only — [tool.splent.features_dev] (1):
    - splent-io/splent_feature_debug@v1.0.0

  Prod only — [tool.splent.features_prod] (1):
    - splent-io/splent_feature_monitoring@v1.0.0

  Total: 7 features
```

| Group | Key | Loaded |
|-------|-----|--------|
| **All environments** | `[tool.splent].features` | Always |
| **Dev only** | `[tool.splent].features_dev` | When the product runs in dev (`SPLENT_ENV=dev`, or `product:up --dev`) |
| **Prod only** | `[tool.splent].features_prod` | When the product runs in prod (`SPLENT_ENV=prod`, or `product:up --prod`) |

Empty groups are hidden. With no feature at all, it prints `ℹ️  No features declared in pyproject.toml.` A malformed `pyproject.toml` exits 1 with a clean error, such as `Error: Invalid TOML in <path>: <detail>` or `Error: [tool.splent.features_dev] in <path> must be a list, got str`.

The command needs a selected product (`SPLENT_APP`).

## See also

- [`feature:status`](/cli/feature/status). The lifecycle state of each feature
- [`feature:order`](/cli/feature/order). The load order
- [pyproject.toml](/foundations/sources-of-truth/pyproject). The format of the feature lists
