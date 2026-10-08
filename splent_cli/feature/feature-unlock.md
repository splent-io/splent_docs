---
layout: default
title: feature:unlock
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/unlock
nav_order: 8
---

# feature:unlock
{: .no_toc }

Convert one or all versioned (pinned) features to editable at the workspace root.

---

## Usage

```
splent feature:unlock [<feature_name>] [--all] [--force]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | Feature to convert, by its package name (`splent_feature_auth` or `splent-io/splent_feature_auth`). Looked up in `features`, `features_dev` and `features_prod`. |
| `--all` | Convert every versioned feature declared in `pyproject.toml`. When at least one is converted, runs `product:resolve` and `product:restart` afterwards. |
| `--force` | Accepted, but currently has no effect (see below). |

---

## Examples

Convert a single feature.

```
splent feature:unlock splent_feature_auth
```

Convert all versioned features at once.

```
splent feature:unlock --all
```

### Example output

```
  auth (v1.2.7) -> editable
    copying to workspace root...
    reinstalling in web container...
    compiling assets...
    ready.
```

---

## Description

For each versioned feature, this command does the following.

1. Copies the versioned snapshot from `.splent_cache/` to the **workspace root** (`/workspace/<feature_name>/`).
2. Unlocks files (restores write permissions, since cached features are read-only).
3. Points the Git remote `origin` at the configured forge (SSH when an SSH key can reach it, `ssh://git@git.splent.io:2223/...` by default; HTTPS otherwise), restores the normal branch fetch refspec, fetches, switches to `main` and pulls. This also repoints a checkout cloned from a previous forge.
4. Removes the `@version` from `pyproject.toml`.
5. Replaces the versioned symlink (`→ cache`) with an editable symlink (`→ workspace root`).
6. Runs `pip install -e` in the web container so the running Flask process picks up the new path. **No manual restart needed**.
7. Compiles the feature's webpack assets in the web container, when it has a `webpack.config.js`.
8. Checks, through the forge API and only when a token is set, whether you can push to the repository, and if not suggests [`feature:fork`](/cli/feature/fork).

If the Git step fails, a copy made by this run is removed again, so a feature is never left half converted.

Features that are already editable (no `@version`) are reported as `already editable` and skipped.

With `--all`, once at least one feature has been converted, the command also runs [`product:resolve`](/cli/product/resolve) and [`product:restart`](/cli/product/restart), so the product's symlinks are re-resolved and Flask restarts with the new paths. A single-feature run does neither; the `pip install -e` in step 6 is enough for it.

### `--force`

The lifecycle table lists `feature:unlock` as blocked for `migrated` and `active` features, but the command does not consult it yet. Unlock runs whatever the feature's state, and `--force` changes nothing.

---

## Result

Before the conversion.

```
features/splent_io/splent_feature_auth@v1.2.7 → .splent_cache/features/splent_io/splent_feature_auth@v1.2.7
```

After the conversion.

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

- [`feature:release`](/cli/feature/release). The reverse operation, publishing and pinning back to a versioned release
- [`feature:attach`](/cli/feature/attach). Attach a specific versioned release
- [SPLENT Cache](/cache). How pinned vs editable features work
