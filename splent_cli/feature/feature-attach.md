---
layout: default
title: feature:attach
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/attach
nav_order: 6
---

# feature:attach
{: .no_toc }

Attach a released (versioned) feature to the active product.
{: .fs-4 .fw-300 }

---

## Usage

```
splent feature:attach <namespace>/<feature_name> <version> [--dev | --prod]
```

| Option | Description |
|--------|-------------|
| `--dev` | Add to `features_dev` (development only). |
| `--prod` | Add to `features_prod` (production only). |

If neither `--dev` nor `--prod` is given, the command auto-detects the scope from the feature's contract. When `[tool.splent.contract].env` is set in the feature's `pyproject.toml` (e.g. `env = "dev"`), the feature is automatically added to the corresponding `features_dev` or `features_prod` list. If no contract env is declared, a feature already declared in the product keeps the list or lists it is in, so a new version of a dev-only feature stays in `features_dev`. A feature declared for the first time is added to `features` (all environments).

---

## Examples

Attach a feature to all environments.

```
splent feature:attach splent-io/splent_feature_admin v1.2.0
```

Explicitly attach to dev only.

```
splent feature:attach drorganvidez/fake_users v0.3.1 --dev
```

Auto-detection from contract (feature declares `env = "dev"`).

```
$ splent feature:attach drorganvidez/fake_users v0.3.1
  scope    contract declares env=dev → features_dev
  fake_users@v0.3.1 attached (dev only)
  done.
```

---

## Description

This command does the following.

1. Checks that the feature version is in the local cache. If it is not, fetches it with [`feature:clone`](/cli/feature/clone) first (`<feature>@<version> is not in the cache yet, fetching it.`) and stops only if that fails.
2. Auto-detects the environment scope from `[tool.splent.contract].env` in the feature's `pyproject.toml` (unless `--dev` or `--prod` is explicitly passed).
3. Adds `<namespace>/<feature_name>@<version>` to the appropriate list (`features`, `features_dev`, or `features_prod`) in the product's `pyproject.toml`, keeping whichever namespace spelling (`splent-io` or `splent_io`) the product already uses. Any previous declaration of the feature is replaced together with its symlink. That covers another version or spelling, and another list when `--dev`, `--prod` or the contract env picks one. Without them the feature stays in the list it was declared in. `feature:release --attach` and `feature:install --pinned` do the same.
4. Records the PyPI name of the version when it is not the feature's own. A feature released under a [PyPI name of its own](/cli/feature/release#a-pypi-name-of-your-own) (its `[project].name`, for instance `splent-feature-notes-alice`) is written to the product's `[tool.splent.distributions]`, which is how the production image knows what to install from PyPI. Nothing is written for a feature published under its own name. [`feature:detach`](/cli/feature/detach) and [`feature:remove`](/cli/feature/remove) forget the entry.
   ```toml
   [tool.splent.distributions]
   splent_feature_notes = "splent-feature-notes-alice"
   ```
5. Creates a versioned symlink at `<product>/features/<namespace>/<feature_name>@<version>`.
6. Records the feature in `splent.manifest.json` with state **`declared`**.
7. Reinstalls the feature via `pip install -e` in the web container and triggers Flask reload.

The running application picks up the new feature automatically. No restart or `product:derive` needed.

A version that is not cached yet is cloned from the forge automatically, so attaching right after a release on another machine just works.

Only the entries this command changes are edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended. When the edit cannot be made exactly, the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1, before any symlink or manifest entry changes.

---

## Requirements

- A product must be selected (`splent product:select`).
- `SPLENT_APP` must be set.
- The feature must be in the cache already, or tagged at the specified version on the forge so it can be cloned. When the tag does not exist on the forge, the command refuses before writing anything and suggests `splent feature:versions <feature>` to see which versions exist.

---

## Result

Cached snapshot.

```
<workspace>/.splent_cache/features/<namespace>/<feature_name>@<version>/
```

Symlink in product.

```
<product>/features/<namespace>/<feature_name>@<version>/  →  .splent_cache/features/...
```

State in `splent.manifest.json` is `declared`

---

## See also

- [`feature:add`](/cli/feature/add). Add a non-versioned (editable) feature instead
- [`feature:detach`](/cli/feature/detach). Undo this operation
- [`feature:status`](/cli/feature/status). Verify the feature state
- [`product:resolve`](/cli/product/resolve). Install all declared features
