---
layout: default
title: SPLENT Cache
has_children: true
permalink: /cache
nav_order: 8
---

# SPLENT Cache

The local feature cache stores **pinned (versioned) features** as read-only snapshots. Editable features live at the **workspace root**, not in the cache.

---

## What is the cache

The cache is a directory at `.splent_cache/features/` inside the workspace. It holds **only versioned snapshots**, shallow clones of specific git tags. The cache is **read-only** (filesystem-enforced) and developers should never edit files there directly. Older workspaces may still hold entries with no version suffix. Those are legacy, nothing writes them any more, and `cache:status` reports them as `editable (cache)`.

```
.splent_cache/features/
└── splent_io/
    ├── splent_feature_notes@v1.0.0/   ← versioned snapshot (read-only)
    ├── splent_feature_notes@v1.2.7/   ← versioned snapshot (read-only)
    └── splent_feature_cache@v1.2.7/   ← versioned snapshot (read-only)
```

Editable features live at the workspace root, alongside `splent_framework/` and `splent_cli/`.

```
splent_workspace/
├── splent_feature_notes/              ← editable (read-write, workspace root)
├── splent_feature_reports/            ← editable (read-write, workspace root)
├── splent_framework/
├── splent_cli/
├── sample_splent_app/
└── .splent_cache/                     ← pinned only, read-only
```

Namespaces map to organisations on the forge (`splent-io` on [git.splent.io](https://git.splent.io/splent-io) for the official features), with `-` and `.` replaced by `_` on the filesystem.

### Other things under `.splent_cache/`

`features/` is not the only subdirectory. Two more hold derived data that the
CLI can always rebuild.

```
.splent_cache/
├── features/                              ← pinned feature snapshots (above)
├── spls/
│   └── sample_splent_spl@v4/              ← an SPL model fetched from UVLHub
│       ├── metadata.toml
│       └── sample_splent_spl.uvl
└── marketplace/
    └── index.json                         ← written by marketplace:index
```

- **`spls/<name>@<version>/`** (or `<name>@<DOI slug>/` when the pin records
  no version, for example `sample_splent_spl@10.5281_zenodo.20837624`) holds a
  UVL model downloaded by DOI with [`spl:fetch`](/cli/spl/fetch), or on demand
  when a product that pins it is derived. It is consulted after the working
  copy `splent_spl_<name>/` and before UVLHub. Deleting it costs one download.
  See [SPL commands](/cli/spl) for the resolution order.
- **`marketplace/index.json`** is the local marketplace index, written by
  [`marketplace:index`](/cli/marketplace/index) and read first by
  `feature:search` and `feature:info`.

The `cache:*` commands below manage `features/` only. They never touch
`spls/` or `marketplace/`.

---

## Two kinds of features

**Editable** features have no version suffix in `pyproject.toml` (e.g. `splent-io/splent_feature_notes`). They live at the workspace root as full git clones on the `main` branch. You edit code, commit, and push directly. Changes are reflected immediately without re-installing.

**Pinned** features have a version (e.g. `splent-io/splent_feature_notes@v1.2.7`). They are read-only shallow clones (`--depth 1`) of a specific git tag, stored in `.splent_cache/`. Their files lose their write bits after clone. The CLI keeps away from operations that would modify them. For example, `db:migrate` skips pinned features and tells you to run `feature:unlock`.

There are two transitions between modes.
- **Pinned → editable**. `splent feature:unlock <name>` (copies to workspace root, unlocks, updates symlink, triggers Flask reload)
- **Editable → pinned**. `splent feature:release` + `splent feature:attach` (publishes, clones snapshot, locks)

[Editable and pinned features](/foundations/editable-and-pinned) covers the two kinds in full, including every command that moves between them and the rules for production builds.

---

## Symlinks

Products reference features through relative symlinks in `{product}/features/{org}/`.

```
# Pinned → cache
features/splent_io/splent_feature_notes@v1.2.7 → ../../../.splent_cache/features/splent_io/splent_feature_notes@v1.2.7

# Editable → workspace root
features/splent_io/splent_feature_notes → ../../../splent_feature_notes
```

`product:resolve` creates and updates these symlinks automatically. If a cache entry or workspace root directory is deleted without going through the CLI, the symlink becomes broken. Cache cleanup commands handle this automatically.

---

## What problems it solves

**Reproducibility.** A product that declares `splent_feature_notes@v1.2.7` will behave identically on every machine that has that snapshot, with no dependency on network availability or upstream changes.

**Speed.** Features are cloned once and reused. Running `product:resolve` on a machine that already has the cache is near-instant.

**Multiple versions coexisting.** You can have `@v1.0.0` and `@v1.2.7` of the same feature cached at the same time. Different products can reference different versions without conflict.

**Decoupled development.** You can develop a feature in editable mode (workspace root) while another product in the same workspace uses a pinned release (cache) of the same feature.

**Safety.** Developers cannot accidentally modify pinned features. The files of a pinned snapshot have their write bits removed (exec bits are kept, so scripts stay executable), and the CLI guards block mutation commands. Symlinks inside a feature are never followed when the CLI locks, unlocks or deletes it.

---

## Managing the cache

The CLI provides a dedicated set of commands for inspecting and maintaining the cache. See the [Cache CLI reference](/cli/cache) for the full list.

| Command | Description |
|---------|-------------|
| `cache:status` | Overview of all entries (pinned in cache + editable at workspace root) |
| `cache:size` | Disk usage per namespace and entry |
| `cache:versions` | All cached versions of a specific feature |
| `cache:usage` | Which products reference each feature |
| `cache:orphans` | Cache entries not referenced by any product |
| `cache:outdated` | Products using an older version than what is cached |
| `cache:prune` | Delete orphaned entries and clean broken symlinks |
| `cache:clear` | Full or partial cache wipe (by namespace, by feature) |

{: .note }
`cache:prune` is the safe option. It removes only what no product uses. `cache:clear` is the nuclear option.
