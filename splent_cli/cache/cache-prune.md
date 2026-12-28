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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`cache:prune` deletes the cache entries no product declares, then the broken feature links of every product.

```bash
splent cache:prune
```

```
Orphaned entries to remove (2):
  - splent_io/splent_feature_notes@v1.0.0
  - splent_io/splent_feature_cache@v1.0.0

Remove all of the above? [y/N]: y
🧹 Pruned 2 orphaned cache entry/entries.
✅ No broken symlinks found.
```

---

## Options
{: #dry-run }

| Option | Description |
|--------|-------------|
| `--dry-run` | List the orphans and delete nothing |
| `--yes` | Do not ask for confirmation |

A deleted entry has to be downloaded again, with [`product:resolve`](/cli/product/resolve) for everything a product declares or [`feature:clone`](/cli/feature/clone) for one feature.

---

## What counts as an orphan
{: #orphans }

An entry that no product of the workspace declares in `features`, `features_dev` or `features_prod` of its `pyproject.toml`. The namespace, the name and the version all have to match. An entry without a version matches an editable declaration.

A declaration without a namespace belongs to `splent_io`, and `splent-io` and `splent_io` are the same namespace. A fork such as `alice/splent_feature_notes@v1.2.7` is an orphan when products pin `splent-io/...`.

---

## Errors

| Situation | Result |
|-----------|--------|
| A product's `pyproject.toml` cannot be parsed | Nothing is deleted, exit 1. Fix the file and run it again |
| An entry cannot be deleted, such as a root-owned file a container wrote | `Could not delete <entry>: <error>`, the others go on, exit 1 at the end |

```
cache:prune stopped because these pyproject.toml files could not be read.
  - <dir>/pyproject.toml (<error>)
   Every entry they pin would look orphaned. Fix them and run cache:prune again. Nothing was deleted.
```
