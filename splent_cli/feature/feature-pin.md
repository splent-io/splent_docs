---
layout: default
title: feature:pin
parent: Feature Release
grand_parent: SPLENT CLI
permalink: /cli/feature/pin
nav_order: 3
---

# feature:pin
{: .no_toc }

Pin all editable features to their latest cached version.

---

## Usage

```
splent feature:pin [--dry-run]
```

| Option | Description |
|--------|-------------|
| `--dry-run` | Show what would change without modifying `pyproject.toml`. |

---

## Examples

Preview what would be pinned.

```
splent feature:pin --dry-run
```

Pin all editables.

```
splent feature:pin
```

### Example output

```
  feature:pin

  ✓  admin                → v1.0.1
  ✓  session_redis        → v1.0.1
  ✓  mail                 → v1.3.2

  ✅ Pinned 3 feature(s) in pyproject.toml.
  Run 'splent product:resolve' to update symlinks.
```

---

## Description

After running `feature:release` on editable features, this command updates the product's `pyproject.toml` to reference the latest version found in `.splent_cache/`, turning editable entries into pinned ones.

For each editable feature (no `@version`) declared in `pyproject.toml`, the command does the following.

1. Scans `.splent_cache/features/<org>/` for versioned directories matching the feature name.
2. Sorts by version and selects the highest. `v1.10.0` is above `v1.9.0`, and a final release is above its own pre-release (`v1.2.3` above `v1.2.3-rc1`). Folders whose suffix is not a version are ignored.
3. Updates the entry from `splent-io/splent_feature_name` to `splent-io/splent_feature_name@vX.Y.Z`.
4. Records the PyPI name of that version in `[tool.splent.distributions]` when it is not the feature's own, as [`feature:attach`](/cli/feature/attach) does. `--dry-run` writes nothing.

Features that have no cached version are skipped with a warning.

After pinning, run `splent product:resolve` to update symlinks.

Only the entries this command changes are edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended. When the edit cannot be made exactly, the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1.

---

## Notes

- Only looks at the local cache. It does not fetch from the forge. Run `feature:release` or `feature:clone` first.
- Works across all feature lists (`features`, `features_dev`, and `features_prod`).
- To pin a single feature to a specific version, use `feature:attach` instead.

---

## Requirements

- A product must be selected (`SPLENT_APP` set).

---

## Pairs well with

- `feature:release`. Release features before pinning.
- `feature:attach`. Pin a specific feature to a specific version.
- `product:resolve`. Update symlinks after pinning.
- `feature:outdated`. Check if pinned versions are up to date with the forge.
