---
layout: default
title: cache:clear
parent: Cache
grand_parent: SPLENT CLI
permalink: /cli/cache/clear
nav_order: 8
---

# cache:clear
{: .no_toc }

Deletes feature entries from the cache, all of them or those of one namespace or one feature, then removes the broken feature links in every product. Use [`cache:prune`](/cli/cache/prune) instead to delete only what no product uses.

---

## Example

```
splent cache:clear --feature splent_feature_notes@v1.0.0
```

## Options

| Option | Description |
|--------|-------------|
| `--namespace NAMESPACE` | Only this namespace, such as `splent_io`. `splent-io` and `splent_io` are the same namespace. |
| `--feature FEATURE` | Only this feature. A bare name (`splent_feature_notes`) takes the editable entry and every version, `name@version` takes that version, and `namespace/name[@version]` limits it to one namespace. |
| `--yes` | Do not ask for confirmation. |

An empty value or a path such as `..` in either option is a usage error (exit 2).

---

## What gets deleted

| Options | Deleted |
|---|---|
| (none) | The whole `.splent_cache/features/` |
| `--namespace splent_io` | Everything under `splent_io/` |
| `--feature splent_feature_notes` | `splent_feature_notes` and every `splent_feature_notes@<version>`, in every namespace |
| `--feature splent_feature_notes@v1.2.0` | `splent_feature_notes@v1.2.0` only, in every namespace |
| `--feature splent-io/splent_feature_notes` | `splent_feature_notes` and every version, under `splent_io/` only |
| `--namespace splent_io --feature splent_feature_notes` | The same, under `splent_io/` only |

A `--feature` that names a namespace other than `--namespace` is a usage error.

## What it does

1. Asks for confirmation, unless `--yes`.
2. Deletes the entries one at a time. An entry it cannot delete, such as a root-owned file a container wrote, prints `Could not delete <namespace>/<entry>: <error>` and the others go on.
3. Removes every broken feature link in every product's `features/`, including links broken for another reason, such as an editable checkout that moved. [`product:resolve`](/cli/product/resolve) or [`product:derive`](/cli/product/derive) recreates the ones you still need.
4. Exits 1 when an entry was left, after `<n> cache entry/entries could not be deleted. Check the filesystem permissions (files written by a container may belong to root) and remove them by hand.`

It never touches `.splent_cache/spls/` and never follows a symlink. A symlinked namespace named with `--namespace` is refused, `--feature` skips it, and clearing the whole cache only unlinks it.

{: .warning }
The deletion cannot be undone. Check what goes with [`cache:status`](/cli/cache/status) or [`cache:usage`](/cli/cache/usage) first. [`feature:clone`](/cli/feature/clone), or `product:resolve` for everything a product declares, downloads an entry again.
