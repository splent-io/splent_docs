---
layout: default
title: Working with features
parent: SPLENT CLI
has_children: true
permalink: /cli/feature
nav_order: 1
---

# Working with features
{: .no_toc }

In SPLENT, a **feature** is a self-contained, independently versioned Python package that adds functionality to a product. Features own their own routes, models, migrations, templates, assets, seeders, and tests. A product is a composition of features.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Feature types

| Type | Description |
|------|-------------|
| **Editable** | Full git clone in `.splent_cache/features/<namespace>/<feature_name>/`. No version pin — changes take effect immediately. Used during development. |
| **Versioned snapshot** | Shallow clone at a specific tag in `.splent_cache/features/<namespace>/<feature_name>@<version>/`. Immutable. Used in stable and production products. |

---

## Feature reference format

Feature identifiers follow this format throughout the CLI:

```
[namespace/]feature_name[@version]
```

| Example | Meaning |
|---------|---------|
| `splent_feature_auth` | Editable, default namespace (`splent_io`) |
| `splent-io/splent_feature_auth` | Editable, explicit namespace |
| `splent_feature_auth@v1.2.4` | Versioned, default namespace |
| `splent-io/splent_feature_auth v1.2.4` | Versioned, two-argument form (used by `feature:attach`) |

Namespaces use `_` on the filesystem and `-` on GitHub. The CLI normalises this automatically.

---

## Lifecycle

```
feature:create / feature:clone / feature:fork
    ↓
  [cached]  — exists in .splent_cache, not linked to any product

feature:add / feature:attach
    ↓
  [declared]  — registered in pyproject.toml + symlinked + tracked in splent.manifest.json

product:sync / 00_install_features.sh
    ↓
  [installed]  — pip-installed, importable

db:upgrade / 04_handle_migrations.sh
    ↓
  [migrated]  — database tables created

Flask startup (FeatureManager.register_features)
    ↓
  [active]  — blueprints registered, routes live
```

Use `splent feature:status` to see the current state of every feature at a glance.
Use `splent feature:order` to verify the topological load order before syncing or seeding.

For the full state machine see [Feature lifecycle](/foundations/feature-lifecycle).

---

## Cache structure

```
.splent_cache/features/
└── splent_io/
    ├── splent_feature_auth/           ← editable clone
    ├── splent_feature_auth@v1.2.4/    ← versioned snapshot
    ├── splent_feature_auth@v1.2.4/    ← versioned snapshot
    └── splent_feature_redis@v1.2.4/   ← versioned snapshot
```

Products reference features via symlinks:

```
sample_splent_app/features/splent_io/splent_feature_auth@v1.2.4
  → .splent_cache/features/splent_io/splent_feature_auth@v1.2.4
```

---

## Command reference

### Discovery and inspection

| Command | Description |
|---------|-------------|
| [`feature:list`](/cli/feature/list) | List features declared in the active product's `pyproject.toml` |
| [`feature:status`](/cli/feature/status) | Show lifecycle state of all features (`declared` → `installed` → `migrated` → `active`) |
| [`feature:order`](/cli/feature/order) | Show the topological load order resolved by UVL constraints |
| [`feature:search`](/cli/feature/search) | Browse available features on GitHub |
| [`feature:versions`](/cli/feature/versions) | List all available versions of a feature on GitHub and PyPI |
| [`feature:diff`](/cli/feature/diff) | Compare two feature contracts (or all product features with `--all`) and report conflicts |
| [`feature:drift`](/cli/feature/drift) | Show which SPLENT-owned scaffold files have drifted from the current templates |
| [`feature:sync-template`](/cli/feature/sync-template) | Apply template updates to SPLENT-owned feature scaffold files |

### Template hooks

| Command | Description |
|---------|-------------|
| [`feature:hooks`](/cli/feature/hooks) | List all template hook registrations in a feature's `hooks.py` |
| [`feature:hook:add`](/cli/feature/hook-add) | Add a new hook registration to a feature |
| [`feature:hook:remove`](/cli/feature/hook-remove) | Remove a hook registration from a feature |

### Creating and acquiring

| Command | Description |
|---------|-------------|
| [`feature:create`](/cli/feature/create) | Scaffold a new feature locally |
| [`feature:clone`](/cli/feature/clone) | Clone a feature from GitHub into the cache |
| [`feature:fork`](/cli/feature/fork) | Fork a feature on GitHub and clone it locally |

### Linking to a product

| Command | Description |
|---------|-------------|
| [`feature:add`](/cli/feature/add) | Add an editable feature to the active product |
| [`feature:remove`](/cli/feature/remove) | Remove an editable feature from the active product |
| [`feature:attach`](/cli/feature/attach) | Pin a released version to the active product |
| [`feature:detach`](/cli/feature/detach) | Unpin a versioned feature from the active product |

### Development

| Command | Description |
|---------|-------------|
| [`feature:edit`](/cli/feature/edit) | Convert a versioned snapshot to an editable clone |
| [`feature:pull`](/cli/feature/pull) | `git pull` on one or all editable features |
| [`feature:git`](/cli/feature/git) | Run any git command inside a feature's directory |
| [`feature:rename`](/cli/feature/rename) | Rename a feature in the cache and update product references |
| [`feature:compile`](/cli/feature/compile) | Compile frontend assets (JS/CSS) |
| [`feature:test`](/cli/feature/test) | Run the test suite for one or all features |
| [`feature:env`](/cli/feature/env) | Manage `.env` files for a feature |

### Contract management

| Command | Description |
|---------|-------------|
| [`feature:contract`](/cli/feature/contract) | Infer and optionally update the feature contract from source code (no release required) |

### Releasing and publishing

| Command | Description |
|---------|-------------|
| [`feature:release`](/cli/feature/release) | Auto-infer contract, bump version, tag, publish to GitHub & PyPI |
| [`feature:upgrade`](/cli/feature/upgrade) | Upgrade declared features to the latest cached version |

### Cleanup

| Command | Description |
|---------|-------------|
| [`feature:delete`](/cli/feature/delete) | Delete a versioned snapshot from the cache |
| [`feature:discard`](/cli/feature/discard) | Discard an editable clone from the cache |
