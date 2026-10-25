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

Checks that each feature's code only uses the features the UVL model says it may depend on. A constraint `A => B` lets `A` use `B`.

---

## Example

```
splent check:deps
```

```
  dashboard  (not in cache, skipped)
  [✔] notes — no cross-feature dependencies
  [✔] reports imports notes  (allowed: reports => notes)
  [✖] digest references (template) reports  UNDECLARED — no UVL constraint between digest and reports

  1 violation(s) found. Fix the code or update the UVL.
```

With no violation it ends with `✅ All cross-feature imports are consistent with UVL (<n> checks passed).` Any violation exits 1.

---

## What it checks

For every feature of the model under the product's `features/`, it scans the source for uses of the other features of the model.

| Scanned | What counts as a use |
|---------|----------------------|
| `.py` files | `from splent_io.splent_feature_<x> ...` or `import splent_io.splent_feature_<x>` |
| `.html` templates | `url_for('<x>.endpoint', ...)`, where `<x>` is another feature's short name |

| Result | Meaning |
|--------|---------|
| `[✔]` allowed | The UVL has `A => B` |
| `[✖]` INVERTED | The UVL says the opposite, `B => A` |
| `[✖]` UNDECLARED | No UVL constraint between the two |

A feature of the model that is not in `features/` is listed as `(not in cache, skipped)`, and one with no `src/`, as after an interrupted clone, as `(no src/, skipped)`.

## Requirements

- An active product. The model is the product's SPL (`[tool.splent].spl`), from the working copy or the cache, fetched from UVLHub when it is pinned but not on disk. A product that names no SPL can point at a file under its `uvl/` directory with `[tool.splent.uvl].file`.

## See also

- [check:contracts](/cli/check/contracts). Contracts and UVL constraints tell the same story
- [spl:add-constraints](/cli/spl/add-constraints). Add the missing constraints interactively
- [feature:order](/cli/feature/order). The install order the dependencies give
