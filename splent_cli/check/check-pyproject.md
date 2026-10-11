---
layout: default
title: check:pyproject
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/pyproject
nav_order: 5
---

# check:pyproject
{: .no_toc }

Checks the active product's `pyproject.toml`, its syntax, dependencies, feature lists, namespaces and SPL. [`splent doctor`](/cli/doctor) runs it in its Environment section.

---

## Example

```
splent check:pyproject
```

Only failures make it exit non zero.

---

## What it checks

| Check | Pass | Fail or warn |
|-------|------|--------------|
| TOML | Parses | Fail, invalid syntax |
| Project name | Present | Warn, missing |
| Project version | Present | Warn, missing |
| Dependencies | All installed, compared by distribution name. PEP 508 markers and direct URLs are understood, and a dependency whose marker excludes this platform or Python is skipped | Fail, `Missing dependencies: <names>`, or `Invalid dependency '<dep>' (not a PEP 508 requirement)` |
| Features | Counts `[tool.splent].features` | n/a |
| Dev and prod features | Counts them when present | n/a |
| Duplicate features | No feature twice across `features`, `features_dev` and `features_prod` | Fail, lists every entry of the duplicate |
| Namespaces | Each org spelled one way. Features of different orgs are fine | Warn, such as `Inconsistent namespaces: splent-io, splent_io. Use one spelling consistently` |
| SPL model | `[tool.splent].spl` names a model whose UVL is on disk (working copy or `.splent_cache/spls/`), or `[tool.splent.uvl].file` exists under `uvl/` | Warn when the model is pinned in `[tool.splent.spl_model]` but not fetched yet, with the `splent spl:fetch` command. Fail with no UVL on disk and no DOI recorded, or a `[tool.splent.uvl].file` that is missing. Warn `No SPL configured` when neither key is set |
