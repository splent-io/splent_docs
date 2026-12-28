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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`spl:add-constraints` compares what the features of a model import with the constraints the model declares, and offers to add the missing ones.

```bash
splent spl:add-constraints my_spl
```

```
  Found 1 missing constraint(s):

  ? UNDECLARED
    reports imports notes, no UVL constraint exists

    Suggested constraint: reports => notes

    Action (add, skip, invert) [add]: add
    Will add: reports => notes

  ---  ---  ---  ---  ---  ---  ---  ---  ---  ---  ---  ---  ---  ---  ---

  Adding 1 constraint(s) to /workspace/splent_spl_my/my_spl.uvl:
    + reports => notes

  Write to UVL file? [Y/n]: y
  UVL updated: /workspace/splent_spl_my/my_spl.uvl
```

With nothing missing it prints `All cross-feature imports have matching UVL constraints.`

---

## Choosing what to do with each one

| Kind | Means | Default |
|------|-------|---------|
| `UNDECLARED` | `a` imports `b` and no constraint relates them | `add` |
| `INVERTED` | The model says `b => a`, but the code has `a` import `b` | `skip` |

| Action | Effect |
|--------|--------|
| `add` | Queues the constraint. The queue is written after you confirm once |
| `skip` | Leaves it out |
| `invert` | Changes nothing in the model. The dependency is listed at the end as a refactoring to do in `a` |

---

## What it reads and writes

It scans the features the model declares whose directory is at the workspace root, such as `splent_feature_reports/`, for Python imports of other `splent_io.splent_feature_*` packages of the model.

It writes to the working copy, never to the cache. A model that only exists in the cache is copied to a working copy first, [as `spl:add-feature` does](/cli/spl/add-feature#how-it-works). If the new model does not parse, the original is restored.

---

## Requirements

- Detached mode, with no product selected. A leading `SPLENT_APP=` runs [one command detached](/cli/product/select#another-product-for-one-command) and keeps your selection.

---

## See also

- [`spl:deps`](/cli/spl/deps) shows the dependencies the model declares.
- [`product:validate`](/cli/product/validate) checks a product's imports against the model.
