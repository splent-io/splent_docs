---
layout: default
title: Features Overview
parent: SPLENT CLI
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
| **Editable** | A git working copy at the workspace root, `<workspace>/<feature_name>/`. No version pin. Changes take effect immediately. Used during development. |
| **Versioned snapshot** | Shallow clone at a specific tag in `.splent_cache/features/<namespace>/<feature_name>@<version>/`. Immutable. Used in stable and production products. |

How each kind is declared, how to move a feature from one to the other, and which one production accepts are explained in [Editable and pinned features](/foundations/editable-and-pinned).

---

## Feature reference format

Most commands accept feature identifiers in this format.

```
[namespace/]feature_name[@version]
```

| Example | Meaning |
|---------|---------|
| `splent_feature_auth` | Editable, default namespace (`splent_io`) |
| `splent-io/splent_feature_auth` | Editable, explicit namespace |
| `splent_feature_auth@v1.2.7` | Versioned, default namespace |
| `splent-io/splent_feature_auth v1.2.7` | Versioned, two-argument form (used by `feature:attach`) |

Namespaces use `_` on the filesystem and `-` on the git forge (`splent_io` ↔ `splent-io`). The CLI normalises this automatically.

The short form without a namespace works for commands that act on a feature you already have, such as `feature:test` or `feature:hook:add`. Three commands always need the namespace, because they create, declare or download a feature. They are `feature:create`, `feature:add` and `feature:clone`. Called with a bare name, they stop with `Invalid format`. For example, `splent feature:create splent_feature_notes` fails, while `splent feature:create splent-io/splent_feature_notes` works.

---

## Lifecycle

```
feature:clone / feature:fork
    ↓
  [cached]  — exists in .splent_cache, not linked to any product

feature:create
    ↓
  editable copy at the workspace root, not linked to any product

feature:add / feature:attach
    ↓
  [declared]  — registered in pyproject.toml + symlinked + tracked in splent.manifest.json

product:resolve / 00_install_features.sh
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
<workspace>/
├── splent_feature_notes/              ← editable clone (workspace root)
└── .splent_cache/features/
    └── splent_io/
        ├── splent_feature_auth@v1.2.6/    ← versioned snapshot (read-only)
        ├── splent_feature_auth@v1.2.7/    ← versioned snapshot (read-only)
        └── splent_feature_redis@v1.2.7/   ← versioned snapshot (read-only)
```

Products reference features via relative symlinks.

```
my_first_app/features/splent_io/splent_feature_auth@v1.2.7
  → ../../../.splent_cache/features/splent_io/splent_feature_auth@v1.2.7
my_first_app/features/splent_io/splent_feature_notes
  → ../../../splent_feature_notes
```

---

## Command sections

| Section | Description |
|---------|-------------|
| [Feature Discovery](/cli/feature/discovery) | Browse, list, and understand features |
| [Feature Lifecycle](/cli/feature/lifecycle) | Create, acquire, link, and remove features |
| [Feature Development](/cli/feature/development) | Day-to-day development commands |
| [Feature Contracts & Hooks](/cli/feature/contracts) | Extensibility contracts and template hooks |
| [Feature Release](/cli/feature/releasing) | Release and upgrade features |
