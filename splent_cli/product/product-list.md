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

Lists the products of the workspace with their version and feature count. Run it to see what you can pass to [`product:select`](/cli/product/select).

---

## Example

```bash
splent product:list
```

```
Products in /workspace (3):

  sample_splent_app  v0.0.1  (7 features) ◀ active
  another_product    v1.2.1  (3 features)
  legacy_app         v0.5.0  (0 features)
```

It lists every visible directory of the workspace that has a `pyproject.toml`, and counts the entries of `[tool.splent].features`. Editable features and the `splent_cli` and `splent_framework` checkouts show up too, with `(0 features)`. `◀ active` marks the product in `SPLENT_APP`.
