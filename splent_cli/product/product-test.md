---
layout: default
title: "product:test"
parent: Working with products
grand_parent: SPLENT CLI
permalink: /cli/product/test
nav_order: 22
---

# product:test
{: .no_toc }

Run all feature tests for a product. Requires **detached mode** (no product selected).

---

## Usage

```
splent product:test <product_name> [--unit] [--integration] [--functional] [-v]
```

{: .important }
> This command requires detached mode. If a product is selected, use `splent feature:test` instead or run `splent product:deselect` first.

## Options

| Option | Description |
|--------|-------------|
| `--unit` | Run unit tests only |
| `--integration` | Run integration tests only |
| `--functional` | Run functional tests only |
| `-v` | Verbose output |

If no level flag is given, the default is unit + integration + functional (same as `feature:test`).

---

## Description

`product:test` is a convenience wrapper that runs `feature:test` for all features declared in a product's `pyproject.toml`. It sets `SPLENT_APP` to the target product for the test subprocess, so it works without having to select the product first.

This is designed for **batch testing** — testing multiple products in a loop without switching the active product:

```bash
splent product:deselect

splent product:test sample_splent_app --unit
splent product:test enterprise_app --unit
splent product:test research_portal --unit
```

---

## Example

```
$ splent product:test sample_splent_app --unit

🧪 product:test — sample_splent_app (7 features)

🧪 Running tests for 5 feature(s) [unit]...

  ▶  splent_feature_auth
     unit
  1 passed in 0.08s

  ▶  splent_feature_profile
     unit
  4 passed in 0.16s

  ▶  splent_feature_mail
  ▶  splent_feature_confirmemail
  ▶  splent_feature_reset

✅ 2 passed.

✅ product:test passed for sample_splent_app.
```

---

## When to use product:test vs feature:test

| Command | Mode | Scope | Use case |
|---------|------|-------|----------|
| `feature:test` | Product selected | Single or all features of the active product | Day-to-day development |
| `product:test` | Detached | All features of a named product | Batch testing, CI/CD, cross-product validation |

---

## See also

- [feature:test](/cli/feature/test) — test features of the active product
- [product:derive](/cli/product/derive) — full derivation pipeline with pre-flight checks
