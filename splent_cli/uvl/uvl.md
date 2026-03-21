---
layout: default
title: UVL
parent: SPLENT CLI
has_children: true
permalink: /cli/uvl
nav_order: 12
---

# UVL — Feature Model

Commands for working with the UVL (Universal Variability Language) feature model of the active product.

SPLENT supports SPL (Software Product Line) methodology through UVL models hosted on [UVLHub](https://www.uvlhub.io/). The UVL model defines which features exist, their constraints, and valid configurations.

---

## Configuration

The UVL model is declared in the product's `pyproject.toml`:

```toml
[tool.splent.uvl]
doi = "10.1234/uvlhub.splent_app"
mirror = "uvlhub"
file = "model.uvl"
```
