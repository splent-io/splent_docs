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

If neither `--dev` nor `--prod` is given, the command auto-detects the scope from the feature's contract. When `[tool.splent.contract].env` is set in the feature's `pyproject.toml` (e.g. `env = "dev"`), the feature is automatically added to the corresponding `features_dev` or `features_prod` list. If no contract env is declared, the feature is added to `features` (all environments).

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
3. Adds `<namespace>/<feature_name>@<version>` to the appropriate list (`features`, `features_dev`, or `features_prod`) in the product's `pyproject.toml`, keeping whichever namespace spelling (`splent-io` or `splent_io`) the product already uses. Any previous declaration of the feature, in any list, version or spelling, is replaced together with its symlink.
4. Creates a versioned symlink at `<product>/features/<namespace>/<feature_name>@<version>`.
5. Records the feature in `splent.manifest.json` with state **`declared`**.
6. Reinstalls the feature via `pip install -e` in the web container and triggers Flask reload.

The running application picks up the new feature automatically. No restart or `product:derive` needed.

A version that is not cached yet is cloned from the forge automatically, so attaching right after a release on another machine just works.

---

## Requirements

- A product must be selected (`splent product:select`).
- `SPLENT_APP` must be set.
- The feature must be in the cache already, or tagged at the specified version on the forge so it can be cloned.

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
