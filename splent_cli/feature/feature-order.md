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

## Introduction

`feature:order` shows the order in which your product loads its features. A feature always comes after the features it requires in the UVL model, and a refiner after the feature it refines. Run it to understand why one feature loads before another, or what breaks if you remove one.

```bash
splent feature:order
```

```
  Feature load order — my_first_app
  ────────────────────────────────────────────────────────
  #    Feature                                      Requires
  ────────────────────────────────────────────────────────
  1    splent-io/splent_feature_auth@v1.2.0         —
  2    splent-io/splent_feature_mailer@v1.3.2       —
  3    splent-io/splent_feature_notes@v1.3.0        splent_feature_auth
  4    splent-io/splent_feature_reports@v1.0.0      splent_feature_notes

  UVL: my_spl.uvl
```

The app follows this order when it registers the features, and so do the migrations (`db:upgrade`, `db:migrate`, `db:reset`), the seeders (`db:seed`) and the feature stacks of `product:up` and `product:restart`.

The features listed are `features` plus `features_dev` or `features_prod` for the current `SPLENT_ENV`, as the app loads them. Unrelated features keep their `pyproject.toml` order.

---

## Shortening the names

```bash
splent feature:order --short
```

`--short` prints bare names such as `splent_feature_auth`. `--no-namespace` hides only the `splent-io/` prefix, and `--no-version` only the `@v1.2.0` suffix.

---

## Finding what breaks if you remove a feature
{: #reverse-dependencies }

```bash
splent feature:order --reverse notes
```

```
  Reverse dependencies — my_first_app
  UVL: my_spl.uvl

  ⚠ Removing splent_feature_notes would break 1 feature(s):

    • splent_feature_reports  (direct)
```

It takes the short name or the full one. The search is transitive, so a feature that needs one that needs `notes` is listed too, marked `(transitive)`.

When nothing depends on it, you are told it can go.

```
  ✓ No features depend on splent_feature_mailer.
  It can be safely removed.
```

---

## Reading it from a script
{: #json-output }

```bash
splent feature:order --json
```

```json
[
  {
    "position": 3,
    "feature": "splent-io/splent_feature_notes@v1.3.0",
    "namespace": "splent-io",
    "name": "splent_feature_notes",
    "version": "v1.3.0",
    "requires": ["splent_feature_auth"]
  }
]
```

---

## Advanced

{: .note }
> **Requires** lists the direct dependencies from the UVL constraints. Refinements are not shown there, though a refiner is still placed after its base. [`feature:xray`](/cli/feature/xray) shows who refines whom.

{: .note }
> Without a UVL model the order is the `pyproject.toml` order, with each refiner moved after its base. The footer says `No UVL found`, and `--reverse` stops with an error.

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `--short` | Bare names. Same as `--no-namespace --no-version` |
| `--no-namespace` | Hide the namespace prefix |
| `--no-version` | Hide the version suffix |
| `--reverse TEXT` | List the features that would break if this one were removed |
| `--json` | Print the order as a JSON array |

### Messages

| Message | Exit | What to do |
|---------|------|------------|
| `No features declared in pyproject.toml.` | 0 | Add features to the product |
| `Circular dependency detected among features: [...]` | 1 | Review the `constraints` section of your `.uvl` file |
| `No UVL file found — cannot compute reverse dependencies.` | 1 | Fetch the model with `spl:fetch` |
| `'<feature>' is not declared in this product.` | 1 | Pass a feature the product declares |
| `Invalid TOML in <path>` | 1 | Fix the product's `pyproject.toml` |

---

## Requirements

- A selected product (`SPLENT_APP`).
- The product's SPL model on disk, as the working copy `splent_spl_<name>/` or in `.splent_cache/spls/<name>@<version>/`. Run [`spl:fetch`](/cli/spl/fetch) when it is missing. A product that names its model in `[tool.splent.uvl].file` reads `<product>/uvl/<file>`.

---

## See also

- [`product:validate`](/cli/product/validate) checks that the selection satisfies the UVL constraints.
- [`feature:xray`](/cli/feature/xray) shows refinements and hook usage.
- [`db:seed`](/cli/database/seed) runs the seeders in this order.
