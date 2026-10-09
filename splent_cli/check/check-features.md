---
layout: default
title: check:features
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/features
nav_order: 6
---

# check:features
{: .no_toc }

Validate every declared feature (location, symlinks, pip install, and git state).

---

## Usage

```
splent check:features
```

A product must be selected (`splent product:select`). Without one the command prints `❌ SPLENT_APP not set.` and exits 1.

It checks the features in `[tool.splent].features` and, on top of them, the features of the current environment. That is `features_<env>` for the normalised `SPLENT_ENV`. So `prod` or `production` reads `features_prod`, `test` or `testing` reads `features_test`, and an unset `SPLENT_ENV` means `features_dev`.

## What it checks per feature

| Check | Pinned features | Editable features |
|-------|----------------|-------------------|
| Location | Exists in `.splent_cache/` with `src/` structure | Exists at workspace root with `src/` structure |
| Symlink | Relative symlink in `features/` → cache | Relative symlink in `features/` → workspace root |
| Install | Installed (or further) in the product manifest, which the dev container's install script updates, or package metadata found in the CLI's own Python | Same |
| Git state | not checked | Clean working tree or warns about uncommitted changes |

## Example output

```
  splent_io/splent_feature_auth@v1.2.7
  [✔] Found in cache
  [✔] Symlink OK (relative)
  [✔] Installed in the product container (active)

  splent_io/splent_feature_profile
  [✔] Found in workspace root
  [✔] Symlink OK (relative)
  [⚠] Not installed yet (product:derive installs it)
  [⚠] Uncommitted changes

  All features OK (5 checks passed).
```

Warnings do not fail the command. If any check fails (`[✖]`), it ends with `N check(s) failed.` and exits 1.

Also part of [`splent doctor`](/cli/doctor), in its Product section.

## See also

- [feature:status](/cli/feature/status). Lifecycle state (declared → active) and mode (pinned/editable)
- [product:resolve](/cli/product/resolve). Fix missing cache entries and symlinks
