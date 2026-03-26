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

Validate every declared feature: cache structure, symlinks, pip install, and git state.

---

## Usage

```
splent check:features
```

## What it checks per feature

| Check | Pass | Fail/Warn |
|-------|------|-----------|
| Cache directory | Exists with `src/` structure | Fail: missing |
| Symlink | Relative symlink in `features/` | Fail: broken or missing. Warn: absolute |
| pip install | Package metadata found | Warn: not installed |
| Git state (editable only) | Clean working tree | Warn: uncommitted changes |

## Example output

```
  splent_io/splent_feature_auth@v1.2.4
  [✔] Cache OK
  [✔] Symlink OK (relative)
  [✔] pip installed
```

Also part of [`splent doctor`](/cli/doctor) (phase 4).

## See also

- [feature:status](/cli/feature/status) — lifecycle state (declared → active)
- [product:sync](/cli/product/sync) — fix missing cache entries and symlinks
