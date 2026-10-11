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

Runs [`feature:test`](/cli/feature/test) for every feature a product declares, for one or more products. It works with or without a selected product, so you can test another product without selecting it.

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

Repeat `--product` to test several products in one run. Each gets its results, then a summary, and a failure exits non-zero and names the products that failed.

```bash
splent product:test --product app_a --product app_b --product app_c --unit
```

```
🧪 product:test — 3 product(s)

  ▶  app_a  (5 features)
  ...
  ▶  app_b  (3 features)
  ...
  ▶  app_c  (7 features)
  ...

❌ 1/3 product(s) failed: app_b
```

## Options

| Option | Description |
|--------|-------------|
| `--product NAME` | A product to test. Repeat it for several. Default, the active product. |
| `--unit` | Unit tests only. |
| `--integration` | Integration tests only. |
| `--functional` | Functional tests only. |
| `-v` | Verbose output. |

Without a level flag it runs all three, as `feature:test` does.

---

## What it does

1. Checks every product of the run for a production deployment before any test starts (see [below](#production-safety)).
2. For each product, runs `feature:test` with `SPLENT_APP` set to that product. The tests run in the product's web container, one run at a time, and stop when the command stops, as [`feature:test`](/cli/feature/test#requirements) describes. [`product:release`](/cli/product/release) runs this command as one of its checks.

### Production safety

A product counts as in production when `SPLENT_ENV=prod` is in its `docker/.env` or its running web container (`<product>_web`). One such product stops the whole run. The selected product does not matter unless it is one of those being tested.

```
❌ Cannot run tests in production.
   A production deployment is active for app_b.

   Stop the deployment and start dev:
     splent product:deploy --down
     splent product:derive --dev
```

## See also

- [`feature:test`](/cli/feature/test) tests the features of the active product, for day-to-day work.
