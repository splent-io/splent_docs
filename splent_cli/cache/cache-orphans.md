---
layout: default
title: cache:orphans
parent: Cache
grand_parent: SPLENT CLI
permalink: /cli/cache/orphans
nav_order: 2
---

# cache:orphans
{: .no_toc }

List cache entries that no product references in its `pyproject.toml`.

---

## Usage

```
splent cache:orphans
```

### Example output

```
🗑  Orphaned cache entries (3):
  - splent_io/splent_feature_auth@v1.0.0
  - splent_io/splent_feature_redis@v1.0.0
  - splent_io/splent_feature_profile@v1.0.0
```

---

## Description

Scans every product directory in the workspace for `pyproject.toml` files and collects all feature references declared under `[tool.splent].features`, `features_dev` and `features_prod`. It then compares them against every entry in `.splent_cache/features/`.

A cache entry is considered orphaned if no product references it, either as a versioned snapshot (`feature@version`) or as an editable entry (no version suffix).

This command is read-only. To remove orphaned entries, run `cache:prune`.

{: .note }
A reference without a namespace (`splent_feature_auth@v1.2.7`) belongs to the default namespace `splent_io`, and `splent-io` and `splent_io` are the same namespace. A cached entry counts as referenced only when its namespace, name and version all match, so `alice/splent_feature_auth@v1.2.7` is an orphan when products only pin `splent-io/splent_feature_auth@v1.2.7`.
