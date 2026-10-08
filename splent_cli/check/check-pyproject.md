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

Validate the active product's pyproject.toml (parsing, dependencies, feature declarations, duplicate detection, namespace consistency, and SPL/UVL configuration).

---

## Usage

```
splent check:pyproject
```

## What it checks

| Check | Pass | Fail/Warn |
|-------|------|-----------|
| TOML parsing | Parses successfully | Fail (invalid syntax) |
| Project name | Present | Warn (missing) |
| Project version | Present | Warn (missing) |
| Dependencies | All installed | Fail (missing packages) |
| Features | Count in `[tool.splent].features` | n/a |
| Dev/prod features | Count if present | n/a |
| Duplicate features | No feature appears twice across `features`, `features_dev`, `features_prod` | Fail (lists every entry of the duplicate) |
| Namespace consistency | All feature refs use the same org format (e.g., `splent-io`) | Warn (mixed `splent_io` / `splent-io` refs detected) |
| SPL model | `[tool.splent].spl` names a model whose UVL is on disk (working copy or `.splent_cache/spls/`), or the legacy `[tool.splent.uvl].file` exists under `uvl/` | Warn when the model is pinned in `[tool.splent.spl_model]` but not fetched yet (prints the `splent spl:fetch` command). Fail when there is no UVL on disk and no DOI recorded, or the legacy file is missing. Warn ("No SPL configured") if neither key is present |

Only failures make the command exit non zero.

Also part of [`splent doctor`](/cli/doctor), in its Environment section.
