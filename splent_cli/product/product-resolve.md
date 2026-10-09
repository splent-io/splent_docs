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
splent product:resolve --dev
splent product:resolve --prod
```

Stop with exit code 1 when any feature could not be synced.

```
splent product:resolve --strict
```

Force re-download of features.

```
splent product:resolve --force
```

---

## Description

This command does the following.

- Reads the feature list from the product `pyproject.toml`. That is the base list plus `features_dev` with `--dev` or `features_prod` with `--prod`. Without a flag it uses the list of the current `SPLENT_ENV`, and `dev` when `SPLENT_ENV` is unset.
- Removes symlinks under `<product>/features/` that no declared feature matches (for example an older `@version`).
- **Editable features** (no `@version`): links `<product>/features/<namespace>/<feature>` to the feature at the workspace root, or marks it `not found` if the directory is missing.
- **Pinned features** (`feature@version`): ensures each one exists in `.splent_cache/features/<namespace>/<feature>@<version>/`, clones missing versions with [`feature:clone`](/cli/feature/clone), and links it under `<product>/features/<namespace>/`.
- Drops manifest entries of features no longer declared, and records newly declared features in the `declared` state.

The output has two sections. Under **Editable features**, each feature shows `workspace root` when it was linked, or `not found` when its directory is missing. Under **Pinned features**, each feature shows its version followed by `cached` (already in the cache), `cloned` (cloned during this run) or `clone failed`. A linked feature also gets a `dev` or `prod` tag when it comes from an environment-specific list.

A feature that is `not found` or whose clone failed counts as a failure. The command still links every other feature and lists every failure. It then prints `Synced N features.` when everything was linked, or `X of N features synced, K failed.` otherwise. With `--strict`, which `product:derive` passes, it then exits 1. Without it the exit code is 0.

```
  product:resolve  my_first_app

  Editable features (1)
    ✓  notes  workspace root  dev

  Pinned features (2)
    ✓  auth   v1.2.7  cached
    ✓  redis  v1.2.7  cloned

  Synced 3 features.
```

---

## Options

| Option | Description |
|--------|-------------|
| `--force` | Delete the cached version of each pinned feature before cloning it again (asks for confirmation per folder). Useful if the cache is corrupted or outdated. |
| `-y`, `--yes` | Skip the confirmation prompts of `--force`. |
| `--dev` | Resolve the base list plus `features_dev`. |
| `--prod` | Resolve the base list plus `features_prod`. |
| `--strict` | Exit with code 1 when any feature could not be synced. |

---

## Requirements

- A product must be selected (`splent product:select`).
- The product must contain a valid `pyproject.toml`.