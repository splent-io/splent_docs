---
layout: default
title: Working with features
parent: SPLENT CLI
has_children: true
permalink: /cli/feature
nav_order: 1
---

# Working with features

In SPLENT, a **feature** is a self-contained, independently versioned Python package that adds functionality to a product. Features own their own routes, models, migrations, templates, assets, and tests. A product is essentially a composition of features.

---

## Feature types

| Type | Description |
|------|-------------|
| **Editable** | Cloned from GitHub into `.splent_cache/features/namespace/name/`. No version pin — changes take effect immediately. Used during development. |
| **Versioned snapshot** | Cloned at a specific tag into `.splent_cache/features/namespace/name@version/`. Immutable. Used in production-ready products. |

---

## Feature lifecycle

```
feature:create   →  develop locally (editable)
feature:release  →  tag + publish to GitHub & PyPI
feature:attach   →  pin a version to a product
feature:detach   →  unpin a version from a product
feature:delete   →  remove a versioned snapshot from cache
feature:discard  →  remove the editable clone from cache
```

For a full walkthrough see the [Feature Lifecycle](/feature-lifecycle) guide.

---

## Cache structure

Features live in `.splent_cache/features/` inside the workspace:

```
.splent_cache/features/
└── splent_io/
    ├── splent_feature_auth/           ← editable clone
    ├── splent_feature_auth@v1.0.0/    ← versioned snapshot
    └── splent_feature_auth@v1.1.0/    ← versioned snapshot
```

Products reference features via symlinks inside their own `features/` directory:

```
sample_splent_app/features/splent_io/splent_feature_auth@v1.1.0
  → .splent_cache/features/splent_io/splent_feature_auth@v1.1.0
```

---

## Feature reference format

Feature identifiers follow this format throughout the CLI:

```
[namespace/]feature_name[@version]
```

| Example | Meaning |
|---------|---------|
| `splent_feature_auth` | Editable, default namespace (`splent_io`) |
| `splent_io/splent_feature_auth` | Editable, explicit namespace |
| `splent_feature_auth@v1.1.0` | Versioned, default namespace |
| `splent_io/splent_feature_auth@v1.1.0` | Versioned, explicit namespace |

Namespaces use `_` on the filesystem and `-` on GitHub. The CLI normalises this automatically.

---

## Command reference

| Command | Description |
|---------|-------------|
| `feature:list` | List features declared in the active product's pyproject.toml |
| `feature:create` | Scaffold a new feature locally |
| `feature:clone` | Clone a feature from GitHub into the cache |
| `feature:fork` | Fork a feature on GitHub and clone it locally |
| `feature:add` | Add an editable feature to the active product |
| `feature:remove` | Remove an editable feature from the active product |
| `feature:attach` | Pin a released version to the active product |
| `feature:detach` | Unpin a versioned feature from the active product |
| `feature:edit` | Convert a versioned snapshot into an editable clone |
| `feature:pull` | `git pull` on one or all editable features in cache |
| `feature:release` | Bump version, tag, publish to GitHub & PyPI |
| `feature:delete` | Delete a versioned snapshot from cache |
| `feature:discard` | Discard an editable clone from cache |
| `feature:rename` | Rename a feature |
| `feature:env` | Manage `.env` files for a feature |
| `feature:compile` | Compile frontend assets (JS/CSS) for one or all features |
