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

Interactive wizard to add missing UVL constraints based on code analysis.

---

## Usage

```
splent spl:add-constraints <spl_name>
```

Requires **detached mode** (no product selected).

---

## Description

Cross-checks feature imports against the model's existing constraints and
offers to add the missing ones interactively.

Only the features **declared in the model** are scanned, and only those
whose directory is at the workspace root (`<workspace>/splent_feature_<name>/`).
For each of them, it does the following.

1. Scans the Python sources for imports of other `splent_io.splent_feature_*`
   packages declared in the same model.
2. Compares detected dependencies against constraints already declared in the `.uvl` file.
3. Classifies each missing one.
   - **UNDECLARED**. `a` imports `b` and no constraint relates them. The
     default action is `add`.
   - **INVERTED**. The model says `b => a` while the code has `a` import
     `b`. The default action is `skip`, and `invert` records it as a
     refactoring to do in `a`.
4. After the last prompt, lists the constraints to add and asks once
   before writing them after the last existing constraint. The file is
   backed up, written atomically and re-read; if a constraint did not land,
   the original is restored.

This keeps the UVL model in sync with the actual code dependencies without manual editing.

---

## Example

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

The constraints are written to the working copy `splent_spl_<name>/`, never to the cache. When the model so far only exists in the cache, answering **Y** first copies it to the working copy, as [`spl:add-feature`](/cli/spl/add-feature#how-it-works) does, and `UVL updated:` names the copy.

---

## See also

- [`spl:add-feature`](/cli/spl/add-feature). Add a feature with its constraints in one go
- [`spl:deps`](/cli/spl/deps). Show dependency tree from UVL
- [`product:validate` (phase 3)](/cli/product/validate). Validate code imports match UVL constraints
