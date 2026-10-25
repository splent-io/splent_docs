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

Deletes the cache entries no product references, then the broken feature links in every product. Run it to reclaim disk space from old versions without touching anything in use.

---

## Example

```
splent cache:prune
```

```
Orphaned entries to remove (2):
  - splent_io/splent_feature_notes@v1.0.0
  - splent_io/splent_feature_cache@v1.0.0

Remove all of the above? [y/N]:
```

## Options

| Option | Description |
|--------|-------------|
| `--yes` | Do not ask for confirmation. |

---

## What it does

1. Finds the orphans exactly as [`cache:orphans`](/cli/cache/orphans) does. An entry counts as referenced only when its namespace, name and version all match a product reference.
2. Lists them and asks for confirmation, unless `--yes`.
3. Deletes them one at a time. An entry it cannot delete, such as a root-owned file a container wrote, prints `Could not delete <namespace>/<entry>: <error>` and the others go on.
4. Removes every broken link in the products' `features/` directories.
5. Exits 1 when an entry was left, with the same summary as [`cache:clear`](/cli/cache/clear).

## Special cases

- **A `pyproject.toml` that cannot be parsed.** `cache:orphans`, `cache:usage` and `cache:outdated` skip that product, but `cache:prune` deletes nothing and exits 1, since every entry that product pins would look orphaned. There is one `  - <dir>/pyproject.toml (<error>)` line per directory.
  ```
  cache:prune stopped because these pyproject.toml files could not be read.
    - <dir>/pyproject.toml (<error>)
     Every entry they pin would look orphaned. Fix them and run cache:prune again. Nothing was deleted.
  ```
- **A fork under another namespace.** `alice/splent_feature_notes@v1.2.7` is pruned when products only pin `splent-io/splent_feature_notes@v1.2.7`. A reference without a namespace belongs to `splent_io`.

{: .warning }
A deleted entry cannot be recovered locally. [`feature:clone`](/cli/feature/clone), or [`product:resolve`](/cli/product/resolve) for everything a product declares, downloads it again from the forge.
