---
layout: default
title: product:validate
parent: Working with products
grand_parent: SPLENT CLI
permalink: /cli/product/validate
nav_order: 23
---

# product:validate
{: .no_toc }

Validate the current feature selection in `pyproject.toml` against the UVL model.

---

## Usage

```
splent product:validate [--workspace PATH] [--pyproject PATH] [--print-config] [--features <f1> <f2> ...]
```

---

## Options

| Option | Description |
|--------|-------------|
| `--workspace` | Override the workspace path. |
| `--pyproject` | Override the `pyproject.toml` path. |
| `--print-config` | Print the resolved feature configuration before validation. |
| `--features` | Validate an explicit list of features instead of reading from `pyproject.toml`. |

---

## Description

Compares the features listed in `pyproject.toml` against the constraints defined in the UVL model. Reports any violations (e.g. mandatory features missing, mutually exclusive features selected, unsatisfied cross-tree constraints).

Run this after adding or removing features to ensure the product configuration remains valid.

Use `--features` to validate an arbitrary feature combination without modifying `pyproject.toml`.
