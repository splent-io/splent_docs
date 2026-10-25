---
layout: default
title: feature:compat
parent: Feature Discovery
grand_parent: SPLENT CLI
permalink: /cli/feature/compat
nav_order: 7
---

# feature:compat
{: .no_toc }

Compares the contracts of two features and reports what would clash. Run it before adding a feature next to another one. To check every feature of a product at once, use [`product:validate`](/cli/product/validate).

---

## Example

```bash
splent feature:compat splent_feature_notes splent_feature_reports
splent feature:compat splent_feature_notes splent_feature_reports --min-severity error
```

With no finding at or above `--min-severity`, it prints `Compatible.`

## Options

| Argument or option | Description |
|-------------------|-------------|
| `<feature_a>`, `<feature_b>` | `name`, `namespace/name` or `name@version`. Looked up at the workspace root first, then in `.splent_cache/features/<namespace>/` (the given version, or the first cached one in name order). |
| `--min-severity` | `error`, `warning` or `info` (default). Hides findings below that level. |
| `--json` | Prints the findings as a JSON array. |

---

## What is compared

Both features' `[tool.splent.contract]`.

| Severity | Finding |
|----------|---------|
| error | The same route, or the same blueprint name, in both |
| warning | The same model class, or the same service class, in both |
| info | A hook slot both fill (both callbacks run), an env var both require, one feature declaring a dependency on the other |

## Requirements

- A selected product (`SPLENT_APP`).

## See also

- [`product:validate`](/cli/product/validate). Validate the whole product
- [`feature:xray`](/cli/feature/xray). The refinement and hook map
