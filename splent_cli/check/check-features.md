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

Checks every feature the active product declares, where it lives, its link in `features/`, whether it is installed and, for an editable one, its git state. [`splent doctor`](/cli/doctor) runs it in its Product section.

---

## Example

```
splent check:features
```

```
  splent_io/splent_feature_notes@v1.2.7
  [✔] Found in cache
  [✔] Symlink OK (relative)
  [✔] Installed in the product container (active)

  splent_io/splent_feature_reports
  [✔] Found in workspace root
  [✔] Symlink OK (relative)
  [⚠] Not installed yet (product:derive installs it)
  [⚠] Uncommitted changes

  All features OK (5 checks passed).
```

Warnings do not fail it. A failed check (`[✖]`) ends the run with `N check(s) failed.` and exit 1.

---

## What it checks

It reads `[tool.splent].features` plus the list of the current environment, `features_<env>` for the normalised `SPLENT_ENV`. `prod` or `production` reads `features_prod`, `test` or `testing` reads `features_test`, and an unset `SPLENT_ENV` reads `features_dev`.

| Check | Pinned feature | Editable feature |
|-------|----------------|------------------|
| Location | In `.splent_cache/`, with `src/` | At the workspace root, with `src/` |
| Symlink | Relative link in `features/` to the cache | Relative link in `features/` to the workspace root |
| Install | Installed or further in the product manifest, which the dev container's install script updates, or package metadata in the CLI's own Python | The same |
| Git state | Not checked | A clean working tree, or a warning |

## Requirements

- A selected product. Without one it prints `❌ SPLENT_APP not set.` and exits 1.

## See also

- [feature:status](/cli/feature/status). Lifecycle state and mode of each feature
- [product:resolve](/cli/product/resolve). Fixes missing cache entries and links
