---
layout: default
title: feature:add
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/add
nav_order: 4
---

# feature:add
{: .no_toc }

Add a local (non-versioned) editable feature from the workspace root to the active product.
{: .fs-4 .fw-300 }

---

## Usage

```
splent feature:add <namespace>/<feature_name> [--dev | --prod]
```

| Option | Description |
|--------|-------------|
| `--dev` | Add to `features_dev` (development only). |
| `--prod` | Add to `features_prod` (production only). |

If neither `--dev` nor `--prod` is given, the command auto-detects the scope from the feature's contract. When `[tool.splent.contract].env` is set in the feature's `pyproject.toml` (e.g. `env = "dev"`), the feature is automatically added to the corresponding `features_dev` or `features_prod` list. If no contract env is declared, a feature already declared in the product (pinned, for example) keeps the list or lists it is in. A feature declared for the first time is added to `features` (all environments).

---

## Examples

Add a feature to all environments.

```
splent feature:add splent-io/splent_feature_admin
```

Explicitly add to dev only.

```
splent feature:add drorganvidez/fake_users --dev
```

Auto-detection from contract (feature declares `env = "dev"`).

```
$ splent feature:add drorganvidez/fake_users
  scope    contract declares env=dev → features_dev
  fake_users added to features_dev (dev only)
  done.
```

---

## Description

This command does the following.

1. Validates the `<namespace>/<feature_name>` format.
2. Checks that the feature exists at the **workspace root** (`/workspace/<feature_name>/`).
3. Auto-detects the environment scope from `[tool.splent.contract].env` in the feature's `pyproject.toml` (unless `--dev` or `--prod` is explicitly passed).
4. Adds the feature to the appropriate list (`features`, `features_dev`, or `features_prod`) in the product's `pyproject.toml`.
5. Creates a symlink at `<product>/features/<namespace>/<feature_name>` pointing to the workspace root.
6. Records the feature in `splent.manifest.json` with state **`declared`** and mode **`editable`**.
7. Reinstalls the feature via `pip install -e` in the web container and triggers Flask reload.

The running application picks up the new feature automatically. No restart or `product:derive` needed.

Only the entries this command changes are edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended. When the edit cannot be made exactly, the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1, before any symlink or manifest entry changes.

---

## Requirements

- A product must be selected (`splent product:select`).
- The feature must already exist at the workspace root. Use `splent feature:create` first if needed.
- `SPLENT_APP` must be set.

---

## Result

```
<product>/features/<namespace>/<feature_name> → ../../../<feature_name>  (workspace root)
```

State in `splent.manifest.json` is `declared`, with mode `editable`

---

## See also

- [`feature:attach`](/cli/feature/attach). Add a versioned (pinned) release instead
- [`feature:remove`](/cli/feature/remove). Undo this operation
- [`feature:status`](/cli/feature/status). Verify the feature state
- [`product:resolve`](/cli/product/resolve). Re-sync all symlinks
