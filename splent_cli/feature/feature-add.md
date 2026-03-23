---
layout: default
title: feature:add
parent: Working with features
grand_parent: SPLENT CLI
permalink: /cli/feature/add
nav_order: 2
---

# feature:add
{: .no_toc }

Add a local (non-versioned) editable feature from the cache to the active product.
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
2. Checks that the feature exists in `.splent_cache`.
3. Adds the feature to `[project.optional-dependencies].features` in the product's `pyproject.toml`.
4. Creates a symlink at `<product>/features/<namespace>/<feature_name>` pointing to the cache entry.
5. Records the feature in `splent.manifest.json` with state **`declared`**.

The feature is now part of the product but not yet installed. Run `splent product:sync` to pip-install it.

---

## Requirements

- A product must be selected (`splent product:select`).
- The feature must already exist in the local cache. Use `splent feature:create` or `splent feature:clone` first if needed.
- `SPLENT_APP` must be set.

---

## Result

```
<product>/features/<namespace>/<feature_name>/  →  .splent_cache/features/<namespace>/<feature_name>/
```

State in `splent.manifest.json`: `declared`

---

## See also

- [`feature:attach`](/cli/feature/attach) — add a versioned (pinned) release instead
- [`feature:remove`](/cli/feature/remove) — undo this operation
- [`feature:status`](/cli/feature/status) — verify the feature state
- [`product:sync`](/cli/product/sync) — install all declared features
