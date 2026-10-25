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

Links every feature the active product declares into `<product>/features/`, cloning the pinned versions the cache does not have yet. The first resolve needs the network and can take a while. Cached versions resolve at once.

---

## Example

```bash
splent product:resolve --dev
```

```
  product:resolve  my_first_app

  Editable features (1)
    ✓  notes  workspace root  dev

  Pinned features (2)
    ✓  shop   v1.2.7  cached
    ✓  cache  v1.2.7  cloned

  Synced 3 features.
```

An editable feature shows `workspace root`, or `not found`. A pinned one shows its version and `cached`, `cloned` or `clone failed`. `dev` or `prod` marks a feature from an environment list.

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Resolve the base list plus `features_dev`. |
| `--prod` | Resolve the base list plus `features_prod`. |
| `--strict` | Exit 1 when a feature could not be linked. [`product:derive`](/cli/product/derive) passes it. |
| `--force` | Delete the cached version of each pinned feature and clone it again, asking for each folder. For a corrupted cache. |
| `-y`, `--yes` | Do not ask with `--force`. |

Without `--dev` or `--prod` it uses `SPLENT_ENV`, and `dev` when that is unset.

---

## What it does

1. Reads the feature list from `pyproject.toml`.
2. Removes links in `<product>/features/` that no declared feature matches, such as another `@version`.
3. Links each **editable** feature (no `@version`) as `<product>/features/<namespace>/<feature>`, pointing at the workspace root, or marks it `not found`.
4. Makes sure each **pinned** feature (`feature@version`) is in `.splent_cache/features/<namespace>/<feature>@<version>/`, cloning it from the forge with [`feature:clone`](/cli/feature/clone) when missing, and links it.
   A snapshot already in the cache is compared with its tag. Tracked files that differ, in content or in mode (a script that lost its exec bit), are restored from git, made read-only again and listed as `restored N file(s) to the release`. Untracked files, such as the `docker/.env` a product generates, are left alone.
5. Drops the manifest entries of features that are not declared, and records new ones as `declared`.

A feature `not found` or whose clone failed is a failure. Every other feature is still linked, and the command lists every failure, then prints `X of N features synced, K failed.` instead of `Synced N features.` The exit code is 0 unless `--strict` is passed.

## Requirements

- A selected product (`SPLENT_APP`) with a valid `pyproject.toml`.
