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
splent feature:add <namespace>/<feature_name>
```

---

## Example

```
splent feature:add splent-io/splent_feature_auth
```

---

## Description

This command:

1. Validates the `<namespace>/<feature_name>` format.
2. Checks that the feature exists at the **workspace root** (`/workspace/<feature_name>/`).
3. Adds the feature to `[tool.splent].features` in the product's `pyproject.toml`.
4. Creates a symlink at `<product>/features/<namespace>/<feature_name>` pointing to the workspace root.
5. Records the feature in `splent.manifest.json` with state **`declared`** and mode **`editable`**.
6. Reinstalls the feature via `pip install -e` in the web container and triggers Flask reload.

The running application picks up the new feature automatically — no restart or `product:derive` needed.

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

State in `splent.manifest.json`: `declared`, mode: `editable`

---

## See also

- [`feature:attach`](/cli/feature/attach) — add a versioned (pinned) release instead
- [`feature:remove`](/cli/feature/remove) — undo this operation
- [`feature:status`](/cli/feature/status) — verify the feature state
- [`product:resolve`](/cli/product/resolve) — re-sync all symlinks
