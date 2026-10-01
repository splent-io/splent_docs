---
layout: default
title: cache:prune
parent: Cache
grand_parent: SPLENT CLI
permalink: /cli/cache/prune
nav_order: 7
---

# cache:prune
{: .no_toc }

Remove orphaned cache entries not referenced by any product, then clean up broken symlinks.

---

## Usage

```
splent cache:prune [--yes]
```

### Example

```
splent cache:prune
```

Example output.

```
Orphaned entries to remove (2):
  - splent_io/splent_feature_auth@v1.0.0
  - splent_io/splent_feature_redis@v1.0.0

Remove all of the above? [y/N]:
```

---

## Options

| Option | Description |
|--------|-------------|
| `--yes` | Skip the confirmation prompt and remove immediately. |

---

## Description

Performs a targeted cleanup. It identifies orphaned cache entries (same logic as `cache:orphans`) and deletes only those, leaving all referenced entries intact. After deletion it removes any broken symlinks inside product `features/` directories.

Use `cache:prune` when you want to reclaim disk space from old versions or abandoned features without touching anything still in use.

{: .note }
`cache:prune` counts a feature as referenced only when a product lists it in
`[tool.splent].features`. A feature that a product declares **only** in
`features_dev` or `features_prod` is treated as an orphan and removed, unlike
[`cache:orphans`](/cli/cache/orphans), which counts all three lists. Check the
list it prints before confirming.

{: .warning }
Deleted cache entries cannot be recovered locally. Run [`feature:clone`](/cli/feature/clone) (or [`product:resolve`](/cli/product/resolve) for everything a product declares) to download them again from the forge.
