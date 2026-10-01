---
layout: default
title: product:resolve
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/resolve
nav_order: 5
---

# product:resolve
{: .no_toc }

Synchronize all versioned features declared in the active product.

{: .note }
> **Network step.** Pinned features that are not yet cached are cloned from the forge (git.splent.io by default) into `.splent_cache/` on the first resolve, so it can take a little while and requires network access. Already-cached versions resolve instantly.

---

## Usage

```
splent product:resolve
```

Force re-download of features.

```
splent product:resolve --force
```

---

## Description

This command does the following.

- Reads the feature list from the product `pyproject.toml` (base list plus the `features_dev` / `features_prod` list of the current `SPLENT_ENV`).
- Removes symlinks under `<product>/features/` that no declared feature matches (for example an older `@version`).
- **Editable features** (no `@version`): links `<product>/features/<namespace>/<feature>` to the feature at the workspace root, or marks it `not found` if the directory is missing.
- **Pinned features** (`feature@version`): ensures each one exists in `.splent_cache/features/<namespace>/<feature>@<version>/`, clones missing versions with [`feature:clone`](/cli/feature/clone), and links it under `<product>/features/<namespace>/`.
- Drops manifest entries of features no longer declared, and records newly declared features in the `declared` state.

Each feature is printed with `cached` or `cloned`, and a `dev` / `prod` tag when it comes from an environment-specific list.

---

## Options

| Option | Description |
|--------|-------------|
| `--force` | Delete the cached version of each pinned feature before cloning it again (asks for confirmation per folder). Useful if the cache is corrupted or outdated. |
| `-y`, `--yes` | Skip the confirmation prompts of `--force`. |

---

## Requirements

- A product must be selected (`splent product:select`).
- The product must contain a valid `pyproject.toml`.