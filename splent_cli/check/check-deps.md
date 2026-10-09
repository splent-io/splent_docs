---
layout: default
title: check:deps
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/deps
nav_order: 7
---

# check:deps
{: .no_toc }

Validate that the features' code only depends on the features the UVL
model says it may depend on.

---

## Usage

```
splent check:deps
```

Needs an active product. The UVL is the product's SPL model
(`[tool.splent].spl`, resolved from the working copy or the cache, and
fetched from UVLHub when it is pinned but not on disk yet), or the legacy
`[tool.splent.uvl].file` under the product's `uvl/` directory.

## What it checks

A constraint `A => B` in the UVL means `A` depends on `B`, so `A` may use
`B`. For every feature of the model that is present under the product's
`features/` directory, the command scans the feature's source for uses of
other features of the model.

| Scanned | What counts as a use |
|---------|----------------------|
| `.py` files | `from splent_io.splent_feature_<x> ...` or `import splent_io.splent_feature_<x>` |
| `.html` templates | `url_for('<x>.endpoint', ...)`, where `<x>` is another feature's short name |

Each use is then classified.

| Result | Meaning |
|--------|---------|
| `[✔]` allowed | The UVL has `A => B` |
| `[✖]` INVERTED | The UVL says the opposite, `B => A` |
| `[✖]` UNDECLARED | No UVL constraint between the two |

A feature of the model that is not in the product's `features/` directory
is listed as `(not in cache, skipped)`.
A feature directory with no `src/` (for example after an interrupted
clone) is listed as `(no src/, skipped)`.

## Example output

```
  admin  (not in cache, skipped)
  [✔] auth — no cross-feature dependencies
  [✔] profile imports auth  (allowed: profile => auth)
  [✖] reset references (template) profile  UNDECLARED — no UVL constraint between reset and profile

  1 violation(s) found. Fix the code or update the UVL.
```

Exit code is `1` when there is any violation. With none it ends with

```
  ✅ All cross-feature imports are consistent with UVL (<n> checks passed).
```

## See also

- [check:contracts](/cli/check/contracts). Contracts and UVL constraints tell the same story
- [spl:add-constraints](/cli/spl/add-constraints). Add the missing constraints interactively
- [check:features](/cli/check/features). Validates cache, symlinks, and install state
- [feature:order](/cli/feature/order). Topological install order based on dependencies
