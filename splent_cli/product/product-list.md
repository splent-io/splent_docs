---
layout: default
title: product:list
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/list
nav_order: 1
---

# product:list
{: .no_toc }

## Introduction

`product:list` shows the products of your workspace, with their version and how many features each one declares. Run it to see what you can pass to [`product:select`](/cli/product/select).

```bash
splent product:list
```

```
Products in /workspace (3):

  my_first_app     v0.0.1  (4 features) ◀ active
  another_product  v1.2.1  (3 features)
  splent_cli       v1.49.0  (0 features)
```

`◀ active` marks the selected product.

---

## What counts as a product

Every visible folder of the workspace with a `pyproject.toml` is listed, by its `[project]` name. The count is the entries of `[tool.splent].features`, without `features_dev` or `features_prod`.

Editable features and the `splent_cli` and `splent_framework` checkouts have a `pyproject.toml` too, so they show up with `(0 features)`.
