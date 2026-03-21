---
layout: default
title: uvl:check
parent: UVL
grand_parent: SPLENT CLI
permalink: /cli/uvl/check
nav_order: 4
---

# uvl:check
{: .no_toc }

Validate the current feature selection in `pyproject.toml` against the UVL model.

---

## Usage

```
splent uvl:check [--workspace PATH] [--pyproject PATH] [--print-config]
```

---

## Options

| Option | Description |
|--------|-------------|
| `--workspace` | Override the workspace path. |
| `--pyproject` | Override the `pyproject.toml` path. |
| `--print-config` | Print the resolved feature configuration before validation. |

---

## Description

Compares the features listed in `pyproject.toml` against the constraints defined in the UVL model. Reports any violations (e.g. mandatory features missing, mutually exclusive features selected, unsatisfied cross-tree constraints).

Run this after adding or removing features to ensure the product configuration remains valid.
