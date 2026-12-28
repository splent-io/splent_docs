---
layout: default
title: feature:order
parent: Feature Discovery
grand_parent: SPLENT CLI
permalink: /cli/feature/order
nav_order: 3
---

# feature:order
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:order` shows the order in which your product loads its features. A feature comes after the ones it requires in the UVL model, and a refiner after the feature it refines.

```bash
splent feature:order
```

```
  Feature load order · my_first_app
  ────────────────────────────────────────────────────────
  #    Feature                                      Requires
  ────────────────────────────────────────────────────────
  1    splent-io/splent_feature_accounts@v1.2.0     -
  2    splent-io/splent_feature_mailer@v1.3.2       -
  3    splent-io/splent_feature_notes@v1.3.0        splent_feature_accounts
  4    splent-io/splent_feature_reports@v1.0.0      splent_feature_notes

  UVL: my_spl.uvl
```

- The migrations, the seeders and the feature stacks of `product:up` follow this order too.
- The list is `features` plus `features_dev` or `features_prod` for the current `SPLENT_ENV`.
- Unrelated features keep their `pyproject.toml` order. Without a UVL model all of them do, except that each refiner comes after its base.
- **Requires** shows the direct dependencies. It does not show the base of a refiner, [`feature:xray`](/cli/feature/xray) does.

---

## Finding what breaks if you remove a feature
{: #reverse-dependencies }

```bash
splent feature:order --reverse notes
```

```
  Reverse dependencies · my_first_app
  UVL: my_spl.uvl

  ⚠ Removing splent_feature_notes would break 1 feature(s):

    • splent_feature_reports  (direct)
```

A feature that depends on `notes` through another one is marked `(transitive)`. When nothing depends on it, you read `It can be safely removed.`

---

## Reference

| Option | Description |
|--------|-------------|
| `--short` | Bare names. Same as `--no-namespace --no-version` |
| `--no-namespace` | Hide the namespace prefix |
| `--no-version` | Hide the version suffix |
| `--reverse TEXT` | List the features that would break without this one. Takes the short name or the full one |
| `--json` | Print each row as an object with `position`, `feature`, `namespace`, `name`, `version` and `requires` |

It needs a selected product (`SPLENT_APP`) and its SPL model, as the working copy `splent_spl_<name>/` or in `.splent_cache/spls/`.

These messages exit 1.

| Message | What to do |
|---------|------------|
| `Circular dependency detected among features: [...]` | Review the `constraints` of your `.uvl` file |
| `No UVL file found, cannot compute reverse dependencies.` | Fetch the model with [`spl:fetch`](/cli/spl/fetch) |
| `'<feature>' is not declared in this product.` | Pass a feature the product declares |

---

## See also

- [`product:validate`](/cli/product/validate) checks the selection against the UVL constraints.
- [`db:seed`](/cli/database/seed) runs the seeders in this order.
