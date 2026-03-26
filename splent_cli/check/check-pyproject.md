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

Validate the active product's pyproject.toml: parsing, dependencies, feature declarations, and UVL.

---

## Usage

```
splent check:pyproject
```

## What it checks

| Check | Pass | Fail/Warn |
|-------|------|-----------|
| TOML parsing | Parses successfully | Fail: invalid syntax |
| Project name | Present | Warn: missing |
| Project version | Present | Warn: missing |
| Dependencies | All installed | Fail: missing packages |
| Features | Count in `[tool.splent.features]` | — |
| Dev/prod features | Count if present | — |
| UVL file | Exists at `uvl/<file>` | Fail: not found |

Also part of [`splent doctor`](/cli/doctor) (phase 3).
