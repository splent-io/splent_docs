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
splent feature:attach <namespace>/<feature_name> <version>
```

---

## Example

```
splent feature:attach splent-io/splent_feature_auth v1.2.7
```

---

## Description

This command:

1. Verifies that the feature version exists in the local cache.
2. Adds `<feature_name>@<version>` to `[tool.splent].features` in the product's `pyproject.toml`.
3. Creates a versioned symlink at `<product>/features/<namespace>/<feature_name>@<version>`.
4. Records the feature in `splent.manifest.json` with state **`declared`**.
5. Reinstalls the feature via `pip install -e` in the web container and triggers Flask reload.

The running application picks up the new feature automatically — no restart or `product:derive` needed.

If the feature is not in the cache yet, clone it first with `splent feature:clone`.

---

## Requirements

- A product must be selected (`splent product:select`).
- `SPLENT_APP` must be set.
- The feature must be published on GitHub at the specified tag.

---

## Result

Cached snapshot:

```
<workspace>/.splent_cache/features/<namespace>/<feature_name>@<version>/
```

Symlink in product:

```
<product>/features/<namespace>/<feature_name>@<version>/  →  .splent_cache/features/...
```

State in `splent.manifest.json`: `declared`

---

## See also

- [`feature:add`](/cli/feature/add) — add a non-versioned (editable) feature instead
- [`feature:detach`](/cli/feature/detach) — undo this operation
- [`feature:status`](/cli/feature/status) — verify the feature state
- [`product:resolve`](/cli/product/resolve) — install all declared features
