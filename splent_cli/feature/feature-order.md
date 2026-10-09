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

Show the topological load order of features in the active product, resolved against UVL dependency constraints and refinements.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent feature:order [--json] [--no-namespace] [--no-version] [--short] [--reverse <feature>]
```

---

## Options

| Option | Description |
|--------|-------------|
| `--json` | Output the resolved order as a JSON array. |
| `--no-namespace` | Hide the `org/` prefix from feature names. |
| `--no-version` | Hide the `@vX.Y.Z` suffix from feature names. |
| `--short` | Shorthand for `--no-namespace --no-version`. |
| `--reverse <feature>` | Show what would break if this feature were removed (reverse dependency closure). |

---

## Example output

```
splent feature:order
```

```
  Feature load order — sample_splent_app
  ────────────────────────────────────────────────────────
  #    Feature                                      Requires
  ────────────────────────────────────────────────────────
  1    splent-io/splent_feature_redis@v1.2.7        —
  2    splent-io/splent_feature_public@v1.2.7       —
  3    splent-io/splent_feature_mail@v1.2.7         —
  4    splent-io/splent_feature_confirmemail@v1.2.7 splent_feature_mail
  5    splent-io/splent_feature_auth@v1.2.7         —
  6    splent-io/splent_feature_profile@v1.2.7      splent_feature_auth
  7    splent-io/splent_feature_reset@v1.2.7        splent_feature_mail

  UVL: sample_splent_spl.uvl
```

```
splent feature:order --short
```

```
  Feature load order — sample_splent_app
  ──────────────────────────────────────────────
  #    Feature                            Requires
  ──────────────────────────────────────────────
  1    splent_feature_redis               —
  2    splent_feature_public              —
  3    splent_feature_mail                —
  4    splent_feature_confirmemail        splent_feature_mail
  5    splent_feature_auth                —
  6    splent_feature_profile             splent_feature_auth
  7    splent_feature_reset               splent_feature_mail

  UVL: sample_splent_spl.uvl
```

---

## Description

Reads the features the active product loads from its `pyproject.toml` (`features` plus the list for `SPLENT_ENV`) and reorders them using a stable Kahn topological sort driven by the UVL constraints (`profile => auth`, `confirmemail => mail`, etc.) and by the refinement metadata, so every refiner comes after the feature it refines. The refinements come from `FeatureManager.read_refines`, which reads the same sources as the boot.

This is exactly the order used by these commands.

- **`FeatureManager`** when registering blueprints at Flask startup
- **`db:upgrade`**, **`db:migrate`** and **`db:reset`** when walking the feature migrations
- **`db:seed`** when running seeders
- **`product:up`** and **`product:restart`** when starting the feature stacks

If no UVL file exists or contains no applicable constraints, the order falls back to the declaration order in `pyproject.toml`, except that a refiner listed before its base still moves after it. The footer then says `No UVL found, so only refinements change the pyproject.toml order` instead of `No UVL found — preserving pyproject.toml order`.

---

## How the order is resolved

The UVL constraint `A => B` means "A requires B". The resolver guarantees that B appears before A in the load order. Independent features preserve their original `pyproject.toml` order (stable sort).

For example, with constraints `profile => auth` and `confirmemail => mail`.

```
pyproject.toml order:   redis, public, mail, confirmemail, auth, profile, reset
resolved order:         redis, public, mail, confirmemail, auth, profile, reset
                                              ↑ before profile  ↑ before reset
```

---

## Reverse dependencies

Use `--reverse` to find out what would break if you removed a feature.

```
splent feature:order --reverse auth
```

```
  Reverse dependencies — sample_splent_app
  UVL: sample_splent_spl.uvl

  ⚠ Removing splent_feature_auth would break 2 feature(s):

    • splent_feature_profile  (direct)
    • splent_feature_notes  (direct)
```

If no features depend on it, the output looks like this.

```
splent feature:order --reverse redis
```

```
  Reverse dependencies — sample_splent_app
  UVL: sample_splent_spl.uvl

  ✓ No features depend on splent_feature_redis.
  It can be safely removed.
```

Accepts both short (`auth`) and full names (`splent_feature_auth`). The closure is transitive. If A depends on B and B depends on C, `--reverse C` shows both A and B, distinguishing direct from transitive dependencies.

---

## Circular dependency detection

If the constraints form a cycle, the command aborts with an error.

```
❌ Circular dependency detected among features: ['auth', 'profile'].
   Review the 'constraints' section in your .uvl file.
```

---

## Requires column

The `Requires` column shows direct dependencies read from the UVL constraints (`A => B` means A requires B). This is always available as long as the UVL file is present. No `feature:release` needed.

A refinement is not shown there. A refiner that the UVL does not relate to its base shows a dash, even though it is placed after its base. Run `feature:xray` to see who refines whom.

---

## JSON output

```
splent feature:order --json
```

```json
[
  {
    "position": 1,
    "feature": "splent-io/splent_feature_redis@v1.2.7",
    "namespace": "splent-io",
    "name": "splent_feature_redis",
    "version": "v1.2.7",
    "requires": []
  },
  {
    "position": 6,
    "feature": "splent-io/splent_feature_profile@v1.2.7",
    "namespace": "splent-io",
    "name": "splent_feature_profile",
    "version": "v1.2.7",
    "requires": ["splent_feature_auth"]
  }
]
```

---

## Requirements

- A product must be selected (`splent product:select`).
- `SPLENT_APP` must be set.
- The product's SPL model must be on disk for constraint resolution, either the working copy `splent_spl_<name>/` or the cache `.splent_cache/spls/<name>@<version>/` (run [`spl:fetch`](/cli/spl/fetch) if it is missing), or, for a legacy product, `<product>/uvl/<file>` from `[tool.splent.uvl].file`. Without it the order falls back to `pyproject.toml` (`No UVL found — preserving pyproject.toml order`), and `--reverse` stops with an error.
- The list ordered is `[tool.splent].features` plus `features_dev` or `features_prod` for the environment in `SPLENT_ENV`, the same list `FeatureManager` loads. With `SPLENT_ENV` unset only `[tool.splent].features` is ordered.
- A malformed `pyproject.toml` prints `❌ Invalid TOML in <path>: <detail>` and exits 1.

---

## See also

- [Feature lifecycle](/foundations/feature-lifecycle). Full state machine
- [`product:validate`](/cli/product/validate). Validates the feature selection is satisfiable under UVL constraints
- [`db:seed`](/cli/database/seed). Uses this same order when running seeders
