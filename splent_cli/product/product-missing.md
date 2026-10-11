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

Lists the features the UVL model requires, through its `=>` constraints, that `pyproject.toml` does not declare. Run it before [`product:validate`](/cli/product/validate) to find the missing dependencies, and [`product:auto-require`](/cli/product/auto-require) to add them.

---

## Example

```bash
splent product:missing
```

The selection it checks is the one `product:validate` checks, `[tool.splent].features` plus `features_dev` or `features_prod` for the current `SPLENT_ENV` (`dev` when unset).

## Options

| Option | Description |
|--------|-------------|
| `--pyproject PATH` | Read this `pyproject.toml` instead of the product's. |
| `--fail` | Exit with code 2 when a dependency is missing. |

## Requirements

- A selected product (`SPLENT_APP`).
