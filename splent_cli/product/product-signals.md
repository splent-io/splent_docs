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

Lists the signals the active product's features define, with the feature that emits each one and the features that listen to it. It boots the app, so every feature's `signals.py` is imported, and reads the [signal](/framework/signals) registry.

---

## Example

```bash
splent product:signals
```

```
  sample_splent_app  —  2 signal(s)

  SIGNAL             EMITTED BY            LISTENERS
  ──────────────────────────────────────────────────────────────
  note-created       splent_feature_notes  (none)
  user-registered    splent_feature_auth   splent_feature_profile
```

Signals are sorted by name. `(none)` marks a signal no feature listens to. With no signals at all it prints `sample_splent_app: no signals registered.` It has no options.

## Requirements

- A selected product (`SPLENT_APP`).

The command builds the product's app, in development unless `SPLENT_ENV` says otherwise. It runs in the product's web container, `<product>_web`, when that container is up and the product is another one than the selection (`SPLENT_APP=<name> splent product:signals`), or when the features need a package the CLI's image lacks; otherwise it runs in the CLI's container. Up to CLI 1.44 it always built the app in the CLI's container, and failed on the first package only the product's image installs.

## See also

- [`product:routes`](/cli/product/routes) lists the HTTP routes.
- [`feature:contract`](/cli/feature/contract) validates signal contracts between features.
