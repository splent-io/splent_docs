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

## Introduction

`product:compare` puts two products of your workspace side by side, the features they share and the ones only each has. The reuse percentage in the header is a quick health signal for your product line.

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
    splent_io/splent_feature_mailer
    splent_io/splent_feature_notes
    splent_io/splent_feature_reports
    splent_io/splent_feature_sessions_in_cache

  Only in my_product (2)
    splent_io/splent_feature_collections
    splent_io/splent_feature_shop

  Only in my_other_product (2)
    splent_io/splent_feature_followers
    splent_io/splent_feature_notes_tags
```

Reuse is the shared features over all the features of both. Two products that share little are hardly one line.

---

## How features are matched

Two entries are the same feature when the organisation and the package coincide. The version is ignored, so products pinned to different releases of a feature still share it.

Every list counts, `features`, `features_dev` and `features_prod`, so a feature only one environment uses is still compared.

---

## Reference

| Argument | Description |
|----------|-------------|
| `<product_a>`, `<product_b>` | Two product directories of the workspace |

A name with no `pyproject.toml` in the workspace fails with `Product not found: '<name>'`.

---

## Requirements

- Detached mode, with no product selected. A leading `SPLENT_APP=` runs [one command detached](/cli/product/select#another-product-for-one-command) and keeps your selection.

---

## See also

- [`spl:configurations`](/cli/spl/configurations) shows every product a line allows.
- [`product:validate`](/cli/product/validate) checks one product against its line.
