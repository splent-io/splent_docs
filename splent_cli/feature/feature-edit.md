---
layout: default
title: feature:edit
parent: Working with features
grand_parent: SPLENT CLI
permalink: /cli/feature/edit
nav_order: 7
---

# feature:edit
{: .no_toc }

Convert one or all versioned features in the active product to local editable versions.

---

## Usage

```
splent feature:edit [<feature_name>] [--all]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | Feature to convert (`splent_feature_auth` or `splent_io/splent_feature_auth`). |
| `--all` | Convert every versioned feature declared in `pyproject.toml`. |

---

## Examples

Convert a single feature:

```
splent feature:edit splent_feature_auth
splent feature:edit splent_io/splent_feature_auth
```

Convert all versioned features at once:

```
splent feature:edit --all
```

### Example output (`--all`)

```
  ℹ️  2 feature(s) already editable — skipping.
  Converting 5 feature(s) to editable:

  🧩 splent-io/splent_feature_auth@v1.2.1
     📦 Creating editable copy → .splent_cache/features/splent_io/splent_feature_auth
     ✔  ready for editing.

  🧩 splent-io/splent_feature_mail@v1.2.1
     ✔  ready for editing.

  ...

  5/5 feature(s) converted.
```

---

## Description

For each versioned feature, this command:

1. Detects the `@version` pin in `pyproject.toml`.
2. Creates a local editable copy in `.splent_cache` from the versioned snapshot (if not already present).
3. Switches the Git working copy to the `main` branch.
4. Fixes the Git remote origin to use SSH.
5. Removes the `@version` from `pyproject.toml`.
6. Replaces the versioned symlink with an editable one.

Features that are already editable (no `@version`) are skipped silently.

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- The feature must be declared in the product's `pyproject.toml`.
- A versioned snapshot must exist in `.splent_cache`.

---

## Result

Before:

```
features/<namespace>/<feature>@v1.2.1  →  .splent_cache/features/<namespace>/<feature>@v1.2.1
```

After:

```
features/<namespace>/<feature>         →  .splent_cache/features/<namespace>/<feature>
```

The feature is now linked to an editable working copy on the `main` branch.
