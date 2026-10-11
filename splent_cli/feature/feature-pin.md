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

Pins every editable feature of the active product to its newest version in `.splent_cache`. Run it after [`feature:release`](/cli/feature/release) to turn the product's editable entries into pinned ones.

---

## Example

```bash
splent feature:pin --dry-run
splent feature:pin
```

```
  feature:pin

  ✓  admin                → v1.0.1
  ✓  session_redis        → v1.0.1
  ✓  mail                 → v1.3.2

  ✅ Pinned 3 feature(s) in pyproject.toml.
  Run 'splent product:resolve' to update symlinks.
```

## Options

| Option | Description |
|--------|-------------|
| `--dry-run` | Show what would change and write nothing. |

---

## What it does

For each editable entry (no `@version`) in `features`, `features_dev` and `features_prod`, the command does four things.

1. **Finds the cached versions** in `.splent_cache/features/<org>/`, ignoring folders whose suffix is not a version.
2. **Takes the highest.** `v1.10.0` is above `v1.9.0`, and `v1.2.3` is above `v1.2.3-rc1`.
3. **Pins it**, rewriting `splent-io/splent_feature_name` as `splent-io/splent_feature_name@vX.Y.Z`.
4. **Records the PyPI name** of that version in `[tool.splent.distributions]` when it is not the feature's own, as [`feature:attach`](/cli/feature/attach) does.

A feature with no cached version is skipped with a warning. The command reads only the cache and never the forge, so run `feature:release` or `feature:clone` first. Afterwards run `splent product:resolve` to update the links.

Only the entries this command changes are edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended. When the edit cannot be made exactly, the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1.

---

## Requirements

- A selected product (`SPLENT_APP`).

## See also

- [`feature:attach`](/cli/feature/attach). Pin one feature to a specific version
- [`feature:outdated`](/cli/feature/outdated). Check pinned versions against the forge
- [`product:resolve`](/cli/product/resolve). Update the links after pinning
