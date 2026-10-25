---
layout: default
title: "spl:compare"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/compare
nav_order: 9
---

# spl:compare
{: .no_toc }

Compares two products of the workspace by their feature sets, what they share and what is specific to each. The header gives a **reuse** percentage (shared over union), a quick health signal for a product line. It runs in detached mode (no product selected).

---

## Example

```
$ splent spl:compare my_product my_other_product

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

---

## What it does

1. Reads every feature list in each product's `pyproject.toml` (`features`, `features_dev` and `features_prod`), so a feature only one environment uses still counts.
2. Matches features by organisation and package. The version is ignored, so two products pinned to different versions of a feature still share it.
3. Prints the shared features and those only in each product.
