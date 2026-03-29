---
layout: default
title: product:missing
parent: Working with products
grand_parent: SPLENT CLI
permalink: /cli/product/missing
nav_order: 24
---

# product:missing
{: .no_toc }

Show features required by the UVL model that are not present in `pyproject.toml`.

---

## Usage

```
splent product:missing [--workspace PATH] [--pyproject PATH]
```

---

## Description

Compares the selected features in `pyproject.toml` against the implied dependencies from the UVL model. Reports any features that are required (via `=>` constraints) but not declared. Use this to identify missing dependencies before running `product:validate`.
