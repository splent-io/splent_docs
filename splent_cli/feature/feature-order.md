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

Shows the order in which the active product loads its features, resolved from the UVL constraints and the refinements. The app, the migrations, the seeders and the feature stacks all follow this order, and `--reverse` tells what would break if you removed a feature.
{: .fs-4 .fw-300 }

---

## Example

```bash
splent feature:order
```

```
  Feature load order — my_product
  ────────────────────────────────────────────────────────
  #    Feature                                      Requires
  ────────────────────────────────────────────────────────
  1    splent-io/splent_feature_cache@v1.2.7        —
  2    splent-io/splent_feature_landing@v1.2.7      —
  3    splent-io/splent_feature_mailer@v1.2.7       —
  4    splent-io/splent_feature_followers@v1.2.7    splent_feature_mailer
  5    splent-io/splent_feature_notes@v1.2.7        —
  6    splent-io/splent_feature_reports@v1.2.7      splent_feature_notes
  7    splent-io/splent_feature_digest@v1.2.7       splent_feature_mailer

  UVL: my_spl.uvl
```

`--short` prints the same table with bare names (`splent_feature_cache`).

## Options

| Option | Description |
|--------|-------------|
| `--json` | Print the order as a JSON array. |
| `--no-namespace` | Hide the `org/` prefix. |
| `--no-version` | Hide the `@vX.Y.Z` suffix. |
| `--short` | Both of the above. |
| `--reverse <feature>` | List the features that would break if this one were removed. |

---

## What it does

1. **Reads the features** the product loads, `[tool.splent].features` plus `features_dev` or `features_prod` for `SPLENT_ENV`, the same list `FeatureManager` loads. With `SPLENT_ENV` unset, only `features`.
2. **Sorts them** with a stable topological sort. A UVL constraint `A => B` ("A requires B") puts B before A, and every refiner comes after the feature it refines, with refinements read by `FeatureManager.read_refines` from the same sources as the boot. Unrelated features keep their `pyproject.toml` order.
3. **Prints the order**, with the UVL file in the footer.

These use the same order.

- `FeatureManager`, when it registers blueprints at startup.
- `db:upgrade`, `db:migrate` and `db:reset`, when they walk the migrations.
- `db:seed`, when it runs the seeders.
- `product:up` and `product:restart`, when they start the feature stacks.

The **Requires** column shows the direct dependencies from the UVL constraints, so it needs only the UVL file. Refinements are not shown there. A refiner the UVL does not relate to its base shows a dash, though it is placed after its base. [`feature:xray`](/cli/feature/xray) shows who refines whom.

### Reverse dependencies

```bash
splent feature:order --reverse notes
```

```
  Reverse dependencies — my_product
  UVL: my_spl.uvl

  ⚠ Removing splent_feature_notes would break 2 feature(s):

    • splent_feature_reports  (direct)
    • splent_feature_followers  (direct)
```

```
  Reverse dependencies — my_product
  UVL: my_spl.uvl

  ✓ No features depend on splent_feature_cache.
  It can be safely removed.
```

It takes the short name (`notes`) or the full one (`splent_feature_notes`). The closure is transitive. When A depends on B and B on C, `--reverse C` shows both, telling direct from transitive.

### JSON output

```json
[
  {
    "position": 1,
    "feature": "splent-io/splent_feature_cache@v1.2.7",
    "namespace": "splent-io",
    "name": "splent_feature_cache",
    "version": "v1.2.7",
    "requires": []
  },
  {
    "position": 6,
    "feature": "splent-io/splent_feature_reports@v1.2.7",
    "namespace": "splent-io",
    "name": "splent_feature_reports",
    "version": "v1.2.7",
    "requires": ["splent_feature_notes"]
  }
]
```

---

## Special cases

- **No UVL, or no applicable constraint.** The order is the declaration order in `pyproject.toml`, except that a refiner listed before its base still moves after it. The footer reads `No UVL found, so only refinements change the pyproject.toml order`, or `No UVL found — preserving pyproject.toml order` when nothing moved. `--reverse` stops with an error.
- **A cycle.** The command stops.
  ```
  ❌ Circular dependency detected among features: ['notes', 'reports'].
     Review the 'constraints' section in your .uvl file.
  ```
- **A malformed `pyproject.toml`.** `❌ Invalid TOML in <path>: <detail>`, exit 1.

## Requirements

- A selected product (`SPLENT_APP`).
- The product's SPL model on disk, as the working copy `splent_spl_<name>/` or in the cache at `.splent_cache/spls/<name>@<version>/` (run [`spl:fetch`](/cli/spl/fetch) when it is missing). A product that names its model in `[tool.splent.uvl].file` reads `<product>/uvl/<file>`.

## See also

- [Feature lifecycle](/foundations/feature-lifecycle). The full state machine
- [`product:validate`](/cli/product/validate). Check that the selection satisfies the UVL constraints
- [`db:seed`](/cli/database/seed). Runs the seeders in this order
