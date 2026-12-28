---
layout: default
title: check:contracts
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/contracts
nav_order: 10
---

# check:contracts
{: .no_toc }

`check:contracts` checks that the feature contracts and the UVL constraints of a line declare the same dependencies. It compares each feature's `[tool.splent.contract.requires].features` with the `A => B` constraints of the model.

```bash
splent check:contracts --spl my_spl
```

```
  check:contracts  my_spl
  ------------------------------------------------------------
  ⚠  UVL says 'recipes => gallery' but recipes's contract does not require 'gallery'
      fix: add "gallery" to requires.features_manual in splent_feature_recipes/pyproject.toml (preserved on regeneration), or confirm it is SPL-level policy

  0 error(s), 1 warning(s).
```

Without `--spl` it checks every SPL the workspace knows, the ones [`spl:list`](/cli/spl/list) shows. It exits 1 when there are errors or no SPL is known, and 0 otherwise.

---

## Fixing what it reports

Every finding prints its fix under it.

| Level | Finding | What to do |
|-------|---------|------------|
| Error | A contract requires `B` and the model has no `A => B`, so a product could select `A` without `B` and break at runtime | Add the constraint with [`spl:add-constraints`](/cli/spl/add-constraints) |
| Error | A contract requires a feature that is not in the model | Add the feature to the model, or drop the requirement |
| Error | The model offers a feature that is not in the workspace, the cache or the forge | Create and release it, or drop it from the model |
| Warning | No contract backs a UVL implication, so `feature:install` and the marketplace do not see it | Add the feature to `requires.features_manual`, which survives a contract regeneration |
| Warning | The model is not on disk | Run the [`spl:fetch`](/cli/spl/fetch) command it prints. With no DOI recorded there is nothing to check against |

These are not findings:

- A constraint for a dependency the contract lists in `requires.features_optional`.
- A feature of the model with no local copy. It is listed as `not local (skipped)`.
- A feature the forge could not be asked about, offline or rate limited. It is assumed to exist.
