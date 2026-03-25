---
layout: default
title: SPLENT Cache
has_children: true
permalink: /cache
nav_order: 7
---

# SPLENT Cache

The local feature cache is the central store that makes SPLENT work offline, fast, and reproducibly.

---

## What is the cache

The cache is a directory at `.splent_cache/features/` inside the workspace. Every feature you work with — whether you cloned it, released it, or attached it to a product — ends up here. Products never contain feature code directly; they hold symlinks into the cache.

```
.splent_cache/features/
└── splent_io/
    ├── splent_feature_auth/           ← editable clone (development)
    ├── splent_feature_auth@v1.0.0/    ← versioned snapshot
    ├── splent_feature_auth@v1.2.0/    ← versioned snapshot
    └── splent_feature_redis@v1.2.0/   ← versioned snapshot
```

Namespaces map to GitHub organisations, with `-` replaced by `_` on the filesystem.

---

## Two kinds of entries

**Editable** entries have no version suffix. They are full git clones — you can edit the code, commit, and push directly from the cache. When a product references an editable feature, changes are reflected immediately without re-installing anything.

**Versioned snapshots** are shallow clones (`--depth 1`) of a specific git tag. They are immutable by design: once cloned, they never change. A product pinned to `splent_feature_auth@v1.2.0` will always get exactly that code, regardless of what happens upstream.

---

## What problems it solves

**Reproducibility.** A product that declares `splent_feature_auth@v1.2.0` will behave identically on every machine that has that snapshot, with no dependency on network availability or upstream changes.

**Speed.** Features are cloned once and reused. Running `product:sync` on a machine that already has the cache is near-instant.

**Multiple versions coexisting.** You can have `@v1.0.0` and `@v1.2.0` of the same feature cached at the same time. Different products can reference different versions without conflict.

**Decoupled development.** You can develop a feature in editable mode while another product in the same workspace uses a pinned release of the same feature.

---

## Symlinks

Each versioned feature attached to a product gets a symlink inside the product's `features/` directory:

```
sample_splent_app/features/splent_io/splent_feature_auth@v1.2.0
  → .splent_cache/features/splent_io/splent_feature_auth@v1.2.0
```

If a cache entry is deleted without going through the CLI, the symlink becomes broken. All cache cleanup commands handle this automatically.

---

## Managing the cache

The CLI provides a dedicated set of commands for inspecting and maintaining the cache. See the [Cache CLI reference](/cli/cache) for the full list.

| Command | Description |
|---------|-------------|
| `cache:status` | Overview of all cached entries (editable vs versioned) |
| `cache:size` | Disk usage per namespace and entry |
| `cache:versions` | All cached versions of a specific feature |
| `cache:usage` | Which products reference each feature |
| `cache:orphans` | Entries not referenced by any product |
| `cache:outdated` | Products using an older version than what is cached |
| `cache:prune` | Delete orphaned entries and clean broken symlinks |
| `cache:clear` | Full or partial cache wipe (by namespace, by feature) |

{: .note }
`cache:prune` is the safe option — it removes only what no product uses. `cache:clear` is the nuclear option.
