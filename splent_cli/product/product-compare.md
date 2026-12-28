---
layout: default
title: "product:compare"
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/compare
nav_order: 18
---

# product:compare
{: .no_toc }

`product:compare` shows which features two products of your workspace share, and which only one of them has.

```bash
splent product:compare my_product my_other_product
```

```
  my_product  ↔  my_other_product
  8 feature(s) in my_product   ·   8 feature(s) in my_other_product
  Reuse: 6/10 shared (60%)

  Shared (6)
    splent_io/splent_feature_cache
    splent_io/splent_feature_landing
    ...

  Only in my_product (2)
    splent_io/splent_feature_collections
    splent_io/splent_feature_shop

  Only in my_other_product (2)
    splent_io/splent_feature_followers
    splent_io/splent_feature_notes_tags
```

Reuse is the shared features over all the features of both products.

Two entries are the same feature when the organisation and the package coincide. The version is ignored. The lists `features`, `features_dev` and `features_prod` all count.

---

## Reference

| Argument | Description |
|----------|-------------|
| `<product_a>`, `<product_b>` | Two product directories of the workspace |

A name with no `pyproject.toml` in the workspace fails with `Product not found: '<name>'`.

It only runs in detached mode, with no product selected. To keep your selection, run it as `SPLENT_APP= splent product:compare ...` (see [Another product for one command](/cli/product/select#another-product-for-one-command)).
