---
layout: default
title: feature:attach
parent: Working with features
grand_parent: SPLENT CLI
permalink: /cli/feature/attach
nav_order: 5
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
splent feature:attach splent-io/splent_feature_auth v1.2.0
```

---

## Description

This command:

1. Verifies that the specified GitHub tag exists.
2. Clones the feature version into `.splent_cache` (if not already cached).
3. Adds `<feature_name>@<version>` to `[project.optional-dependencies].features` in the product's `pyproject.toml`.
4. Creates a versioned symlink at `<product>/features/<namespace>/<feature_name>@<version>`.
5. Records the feature in `splent.manifest.json` with state **`declared`**.

The feature is now part of the product but not yet installed. Run `splent product:sync` to pip-install it.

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
- [`product:sync`](/cli/product/sync) — install all declared features
