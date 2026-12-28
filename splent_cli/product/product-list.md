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

`product:list` shows the products of your workspace, with their version and how many features each one declares. Pass one of them to [`product:select`](/cli/product/select).

```bash
splent product:list
```

```
Products in /workspace (3):

  my_first_app     v0.0.1  (4 features) ◀ active
  another_product  v1.2.1  (3 features)
  splent_cli       v1.49.0  (0 features)
```

`◀ active` marks the selected product. The count leaves out `features_dev` and `features_prod`.

It lists every visible folder of the workspace with a `pyproject.toml`, so editable features and the `splent_cli` and `splent_framework` checkouts show up too, with `(0 features)`.
