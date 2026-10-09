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

An entry counts as referenced only when its namespace, name and version all match a product reference. A reference without a namespace belongs to `splent_io`, and `splent-io` and `splent_io` are the same namespace. So `alice/splent_feature_auth@v1.2.7` is pruned when products only pin `splent-io/splent_feature_auth@v1.2.7`.

If any workspace directory holds a `pyproject.toml` that cannot be parsed, `cache:prune` deletes nothing and exits with status 1. It prints the following.

```
cache:prune stopped because these pyproject.toml files could not be read.
  - <dir>/pyproject.toml (<error>)
   Every entry they pin would look orphaned. Fix them and run cache:prune again. Nothing was deleted.
```

There is one `  - <dir>/pyproject.toml (<error>)` line per directory.

Entries are deleted one at a time. If one cannot be removed (for example a root-owned file written by a container), the command prints `Could not delete <namespace>/<entry>: <error>` and keeps going. It still removes broken symlinks. After the summary `<n> cache entry/entries could not be deleted. Check the filesystem permissions (files written by a container may belong to root) and remove them by hand.` it exits with status 1, as [`cache:clear`](/cli/cache/clear) does.

Use `cache:prune` when you want to reclaim disk space from old versions or abandoned features without touching anything still in use.

{: .note }
`cache:prune`, [`cache:orphans`](/cli/cache/orphans), `cache:usage` and
`cache:outdated` read the product references the same way. They parse each
product's `pyproject.toml` with `tomllib` and count a feature as referenced
when any of `[tool.splent].features`, `features_dev` or `features_prod`
lists it. They differ only on a file that cannot be parsed. `cache:prune`
refuses to run, while the read only commands skip that directory. Check the
list it prints before confirming.

{: .warning }
Deleted cache entries cannot be recovered locally. Run [`feature:clone`](/cli/feature/clone) (or [`product:resolve`](/cli/product/resolve) for everything a product declares) to download them again from the forge.
