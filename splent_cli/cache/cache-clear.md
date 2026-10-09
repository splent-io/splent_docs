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

Delete feature cache entries (total or partial) and remove broken symlinks from products.

---

## Usage

```
splent cache:clear [--namespace NAMESPACE] [--feature FEATURE] [--yes]
```

### Examples

Clear the entire feature cache.

```
splent cache:clear
```

Clear only a specific namespace.

```
splent cache:clear --namespace splent_io
```

Clear all entries for a specific feature (all versions).

```
splent cache:clear --feature splent_feature_auth
```

Clear a specific feature within a namespace.

```
splent cache:clear --namespace splent_io --feature splent_feature_auth
```

---

## Options

| Option | Description |
|--------|-------------|
| `--namespace` | Restrict deletion to the specified namespace (e.g. `splent_io`). `splent-io` and `splent_io` name the same namespace. It must be a plain namespace name. An empty value or a path such as `..` is rejected with a usage error (exit 2). |
| `--feature` | Delete the cache entries of one feature. Accepted forms are a bare name (`splent_feature_auth`, editable plus every version), `name@version` (that version only) and `namespace/name[@version]` (only in that namespace). An empty value or a path is rejected with a usage error (exit 2). |
| `--yes` | Skip the confirmation prompt. |

---

## Scope resolution

When multiple options are combined, `--feature` takes priority and is applied within the `--namespace` if provided. When `--feature` includes a namespace that differs from `--namespace`, the command stops with a usage error. When no options are given, the entire cache is cleared.

| Options used | Scope deleted |
|---|---|
| (none) | Entire `.splent_cache/features/` |
| `--namespace splent_io` | All entries under `splent_io/` |
| `--feature splent_feature_auth` | `splent_feature_auth` and every `splent_feature_auth@<version>`, across all namespaces |
| `--feature splent_feature_auth@v1.2.0` | Only `splent_feature_auth@v1.2.0`, across all namespaces |
| `--feature splent-io/splent_feature_auth` | `splent_feature_auth` and every version, only under `splent_io/` |
| `--namespace splent_io --feature splent_feature_auth` | The same entries, only under `splent_io/` |

---

## Description

Asks for confirmation (unless `--yes`) and deletes the target cache entries. It then scans the `features/` directory of every product and removes every broken feature symlink it finds. That includes links broken for another reason, such as an editable link to a workspace folder that was moved. `product:resolve` or `product:derive` recreates any link you still need.

Only feature entries are touched. Cached SPL models under `.splent_cache/spls/` are left alone.

Entries are deleted one at a time. If one cannot be removed (for example a root-owned file written by a container), the command prints `Could not delete <namespace>/<entry>: <error>` and keeps going. It still removes broken symlinks. After the summary `<n> cache entry/entries could not be deleted. Check the filesystem permissions (files written by a container may belong to root) and remove them by hand.` it exits with status 1. A symlink is never followed. A symlinked namespace named with `--namespace` is refused, `--feature` skips it, and clearing the whole cache only unlinks it.

{: .warning }
This operation is irreversible. Run `cache:status` or `cache:usage` first to confirm what will be removed. Use `cache:prune` instead if you only want to remove entries that are no longer referenced by any product.
