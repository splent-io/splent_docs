---
layout: default
title: product:missing
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/missing
nav_order: 4
---

# product:missing
{: .no_toc }

Show features required by the UVL model that are not present in `pyproject.toml`.

---

## Usage

```
splent product:missing [--pyproject PATH] [--fail]
```

---

## Options

| Option | Description |
|--------|-------------|
| `--pyproject` | Override the `pyproject.toml` path. |
| `--fail` | Exit with code 2 if missing dependencies are found. |

---

## Description

Compares the selected features against the implied dependencies from the UVL model. The selection is the base `[tool.splent].features` list plus the `features_dev` or `features_prod` list of the current `SPLENT_ENV` (`dev` when it is unset), the same selection `product:validate` checks. Reports any features that are required (via `=>` constraints) but not declared. Use this to identify missing dependencies before running `product:validate`.
