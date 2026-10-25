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

Lists the cache entries that no product references, the ones [`cache:prune`](/cli/cache/prune) would delete. It only reads.

---

## Example

```
splent cache:orphans
```

```
🗑  Orphaned cache entries (3):
  - splent_io/splent_feature_notes@v1.0.0
  - splent_io/splent_feature_cache@v1.0.0
  - splent_io/splent_feature_reports@v1.0.0
```

---

## What it does

It reads `features`, `features_dev` and `features_prod` from the `pyproject.toml` of every product in the workspace, skipping one that cannot be parsed, and lists every entry of `.splent_cache/features/` that none of them references. A versioned entry matches a pinned reference, and an entry without a version matches an editable one.

An entry counts as referenced only when its namespace, name and version all match. A reference without a namespace belongs to `splent_io`, and `splent-io` and `splent_io` are the same namespace. So `alice/splent_feature_notes@v1.2.7` is an orphan when products only pin `splent-io/splent_feature_notes@v1.2.7`.
