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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`cache:clear` deletes feature entries from the cache, in use or not, and then the broken feature links of every product. To delete only what no product uses, run [`cache:prune`](/cli/cache/prune).

```bash
splent cache:clear --feature splent_feature_notes@v1.0.0
```

```
⚠️  In use:
  - splent_io/splent_feature_notes@v1.0.0 by my_first_app
   Get them back with: splent product:resolve

⚠️  This will permanently delete the 1 entry/entries for feature 'splent_feature_notes@v1.0.0'. Continue? [y/N]: y
🧹 Cleared: 1 entry/entries for feature 'splent_feature_notes@v1.0.0'.
✅ No broken symlinks found.
```

{: .warning }
The deletion cannot be undone. The products listed under `In use` stop working until [`product:resolve`](/cli/product/resolve) downloads the entry again.

---

## Choosing what to delete

| Options | Deleted |
|---------|---------|
| (none) | The whole `.splent_cache/features/` |
| `--namespace splent_io` | Everything under `splent_io/` |
| `--feature splent_feature_notes` | `splent_feature_notes` and every `splent_feature_notes@<version>`, in every namespace |
| `--feature splent_feature_notes@v1.2.0` | `splent_feature_notes@v1.2.0` only, in every namespace |
| `--feature splent-io/splent_feature_notes` | `splent_feature_notes` and every version, under `splent_io/` only |
| `--namespace splent_io --feature splent_feature_notes` | The same, under `splent_io/` only |

`--yes` skips the confirmation. `splent-io` and `splent_io` name the same namespace.

---

## Getting an entry back

[`product:resolve`](/cli/product/resolve) or [`product:derive`](/cli/product/derive) downloads and links again what a product declares. [`feature:clone`](/cli/feature/clone) downloads one feature.

Links broken for another reason, such as an editable checkout that moved, are removed too. The same commands restore them.

---

## Errors

| Situation | Result |
|-----------|--------|
| An empty value, or a path such as `..`, in `--namespace` or `--feature` | Usage error, exit 2 |
| `--feature` names a namespace other than `--namespace` | Usage error, exit 2 |
| Nothing matches, or the namespace is not in the cache | A warning, exit 0 |
| An entry cannot be deleted, such as a root-owned file a container wrote | `Could not delete <namespace>/<entry>: <error>`, the others go on, exit 1 at the end |

It never follows a symlink. A symlinked namespace named with `--namespace` is refused, `--feature` skips it, and clearing the whole cache only unlinks it. `.splent_cache/spls/` is never touched.
