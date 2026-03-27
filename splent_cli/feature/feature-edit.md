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

Convert one or all versioned (pinned) features to editable at the workspace root.

---

## Usage

```
splent feature:edit [<feature_name>] [--all] [--force]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | Feature to convert (`splent_feature_auth` or `auth`). |
| `--all` | Convert every versioned feature declared in `pyproject.toml`. |
| `--force` | Bypass lifecycle state checks (e.g. if feature is active). |

---

## Examples

Convert a single feature:

```
splent feature:edit auth --force
```

Convert all versioned features at once:

```
splent feature:edit --all --force
```

### Example output

```
  🧩 splent-io/splent_feature_auth@v1.2.7
     📦 Creating editable copy → /workspace/splent_feature_auth
     🔄 Reinstalling splent_feature_auth in web container...
     ✔  ready for editing.
```

---

## Description

For each versioned feature, this command:

1. Copies the versioned snapshot from `.splent_cache/` to the **workspace root** (`/workspace/<feature_name>/`).
2. Unlocks files (restores write permissions — cached features are read-only).
3. Switches the Git working copy to the `main` branch.
4. Fixes the Git remote origin (SSH or HTTPS depending on env).
5. Removes the `@version` from `pyproject.toml`.
6. Replaces the versioned symlink (`→ cache`) with an editable symlink (`→ workspace root`).
7. Runs `pip install -e` in the web container so the running Flask process picks up the new path.
8. Touches `__init__.py` to trigger `watchmedo auto-restart` — **no manual restart needed**.

Features that are already editable (no `@version`) are skipped silently.

---

## Result

Before:

```
features/splent_io/splent_feature_auth@v1.2.7 → .splent_cache/features/splent_io/splent_feature_auth@v1.2.7
```

After:

```
features/splent_io/splent_feature_auth → ../../../splent_feature_auth  (workspace root)
```

The feature is now at the workspace root, fully writable, on the `main` branch, and the running Flask app has already reloaded.

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- The feature must be declared in the product's `pyproject.toml`.
- A versioned snapshot must exist in `.splent_cache`.

---

## See also

- [`feature:release`](/cli/feature/release) — reverse: publish and pin back to a versioned release
- [`feature:attach`](/cli/feature/attach) — attach a specific versioned release
- [SPLENT Cache](/cache) — how pinned vs editable features work
