---
layout: default
title: product:signals
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/signals
nav_order: 3
---

# product:signals
{: .no_toc }

`product:signals` lists the [signals](/framework/signals) your product's features define, with the feature that emits each one and the features that listen to it. It needs a selected product (`SPLENT_APP`) and has no options.

```bash
splent product:signals
```

```
  my_product · 2 signal(s)

  SIGNAL             EMITTED BY            LISTENERS
  ──────────────────────────────────────────────────────────────
  note-created       splent_feature_notes  splent_feature_reports
  note-deleting      splent_feature_notes  (none)
```

`(none)` marks a signal no feature listens to. With no signals at all it prints `my_product: no signals registered.`

It builds your product's app, in development unless `SPLENT_ENV` says otherwise. It runs in the CLI's container, or in the running `<product>_web` when you name another product with `SPLENT_APP=<name> splent product:signals` or a feature needs a package the CLI's image lacks.

[`feature:contract`](/cli/feature/contract) validates the signal contracts between features.
