---
layout: default
title: "product:test"
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/test
nav_order: 7
---

# product:test
{: .no_toc }

Run all feature tests for one or more products. Works in both attached and detached mode.

---

## Usage

```
splent product:test [--product <name>]... [--unit] [--integration] [--functional] [-v]
```

## Options

| Option | Description |
|--------|-------------|
| `--product <name>` | Product(s) to test. Can be repeated. Defaults to the active product. |
| `--unit` | Run unit tests only |
| `--integration` | Run integration tests only |
| `--functional` | Run functional tests only |
| `-v` | Verbose output |

If no level flag is given, the default is unit + integration + functional (same as `feature:test`).

---

## Description

`product:test` is a convenience wrapper that runs `feature:test` for all features declared in a product's `pyproject.toml`. It sets `SPLENT_APP` to the target product for the test subprocess, so it works without having to select the product first. The tests run in the product's web container, one run at a time, and stop when the command stops, as [`feature:test`](/cli/feature/test#requirements) describes. That matters most to [`product:release`](/cli/product/release), which runs this command as one of its checks.

### Active product (attached mode)

When a product is selected, `product:test` tests it by default.

```bash
splent product:test --unit
```

### Explicit product (any mode)

Use `--product` to specify the target, regardless of whether a product is selected.

```bash
splent product:test --product sample_splent_app --unit
```

### Multiple products (batch testing)

Pass `--product` multiple times to test several products in a single run.

```bash
splent product:test --product app_a --product app_b --product app_c --unit
```

The command reports per-product results and a final summary.

```
🧪 product:test — 3 product(s)

  ▶  app_a  (5 features)
  ...
  ▶  app_b  (3 features)
  ...
  ▶  app_c  (7 features)
  ...

✅ All 3 product(s) passed.
```

If any product fails, the command exits with a non-zero code and lists the failures.

```
❌ 1/3 product(s) failed: app_b
```

---

## Example

```
$ splent product:test --product sample_splent_app --unit

🧪 product:test — 1 product(s)

  ▶  sample_splent_app  (7 features)

🧪 Running tests for 5 feature(s) [unit]...

  ▶  splent_feature_auth
     unit
  1 passed in 0.08s

  ▶  splent_feature_profile
     unit
  4 passed in 0.16s

✅ All 1 product(s) passed.
```

---

## Production safety

Like `feature:test`, this command checks whether a production deployment is active before running. The check runs for every product of the run (each `--product`, or the active product by default) before any tests are launched. A product counts as in production when `SPLENT_ENV=prod` is found in its `docker/.env` or in its running web container (`<product>_web`). One such product stops the whole run.

```
❌ Cannot run tests in production.
   A production deployment is active for app_b.

   Stop the deployment and start dev:
     splent product:deploy --down
     splent product:derive --dev
```

Only the products being tested matter. An active product in prod does not block testing a different product.

---

## When to use product:test vs feature:test

| Command | Scope | Use case |
|---------|-------|----------|
| `feature:test` | Single or all features of the active product | Day-to-day development |
| `product:test` | All features of one or more products | Batch testing, CI/CD, cross-product validation |

---

## See also

- [feature:test](/cli/feature/test). Test features of the active product
- [product:derive](/cli/product/derive). Full derivation pipeline with pre-flight checks
