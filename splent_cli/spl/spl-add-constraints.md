---
layout: default
title: "spl:add-constraints"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/add-constraints
nav_order: 6
---

# spl:add-constraints
{: .no_toc }

Compares what the features of a model import with the constraints the model declares, and offers to add the missing ones. Run it to keep the UVL model in step with the code without editing it by hand. It runs in **detached mode** (no product selected).

---

## Example

The sample model declares `profile => auth`, so a fresh copy has nothing to add. This is the output after deleting that line from your working copy, with `splent_feature_profile` cloned at the workspace root.

```
$ splent spl:add-constraints sample_splent_spl

  Found 1 missing constraint(s):

  ? UNDECLARED
    profile imports auth, no UVL constraint exists

    Suggested constraint: profile => auth

    Action (add, skip, invert) [add]: add
    Will add: profile => auth

  ---  ---  ---  ---  ---  ---  ---  ---  ---  ---  ---  ---  ---  ---  ---

  Adding 1 constraint(s) to /workspace/splent_spl_sample_splent/sample_splent_spl.uvl:
    + profile => auth

  Write to UVL file? [Y/n]: y
  UVL updated: /workspace/splent_spl_sample_splent/sample_splent_spl.uvl
```

With nothing missing it prints `All cross-feature imports have matching UVL constraints.`

---

## What it does

It scans only the features declared in the model whose directory is at the workspace root, `<workspace>/splent_feature_<name>/`.

1. Scans their Python sources for imports of other `splent_io.splent_feature_*` packages of the same model.
2. Compares them with the constraints in the `.uvl` file.
3. Classifies each missing one and asks what to do.

   | Kind | Meaning | Default |
   |------|---------|---------|
   | UNDECLARED | `a` imports `b` and no constraint relates them | `add` |
   | INVERTED | The model says `b => a` while the code has `a` import `b` | `skip`. `invert` records it as a refactoring to do in `a` |

4. Lists the constraints to add and asks once, then writes them after the last existing constraint, creating a `constraints` section when there is none.
5. Backs the file up, writes it atomically and re-reads it. When flamapy is installed it also parses the result with the UVL parser product derivation uses. If a constraint did not land or the model does not parse, the original is restored.
   ```
   Error: UVL validation failed after write. These constraints were not found in the saved file: <list>
   ```

The constraints go to the working copy `splent_spl_<name>/`, never to the cache. When the model only exists in the cache, answering **Y** first copies it to a working copy, as [`spl:add-feature`](/cli/spl/add-feature#how-it-works) does, and `UVL updated:` names the copy.

## See also

- [`spl:add-feature`](/cli/spl/add-feature) adds a feature with its constraints in one go.
- [`spl:deps`](/cli/spl/deps) shows the dependency tree from the UVL.
- [`product:validate`](/cli/product/validate) checks that code imports match the UVL constraints (phase 3).
