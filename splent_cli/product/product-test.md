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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:test` runs the tests of every feature of a product, then the product's own. With `--product` it needs no selected product.

```bash
splent product:test --product my_first_app
```

```
🧪 product:test · 1 product(s)

  ▶  my_first_app  (7 features)
  ...

  ▶  my_first_app  its own tests (1 file(s) in tests/)
  ...
tests/test_urls.py ....                                                  [100%]

============================== 4 passed in 1.02s ===============================

✅ All 1 product(s) passed.
```

| It runs | When |
|---------|------|
| [`feature:test`](/cli/feature/test) on every declared feature | Always |
| [The product's own tests](#the-products-own-tests), in `tests/` | Without a level flag |
| [`product:ui-audit`](/cli/product/ui-audit), which opens the pages in a browser | Without a level flag, when the product has a `[tool.splent.ui_audit]` table and is up |

| You want | Add |
|----------|-----|
| Only one level of the features' tests | `--unit`, `--integration` or `--functional` |
| Several products | `--product app_a --product app_b` |
| Everything but the UI audit | `--no-ui-audit` |
| One test run at a time | `-j 1` (see [Running in parallel](/cli/feature/test#running-in-parallel)) |
| The coverage of the features' code | `--cov` (see [Measuring coverage](/cli/feature/test#measuring-coverage)) |

Every product is tested even when an earlier one failed. A failure exits 1 and names the products.

```
❌ 1/3 product(s) failed: app_b
```

[`product:release`](/cli/product/release) runs this command as one of its checks, and so does the product's [CI](/foundations/continuous-delivery#the-features-tests).

---

## The product's own tests
{: #the-products-own-tests }

Put them under the product's `tests/`, in files named `test_*.py` or `*_test.py`. Use them for what no feature's tests can check, such as the URLs the product promises to keep serving.

They run in the product's web container, on the test database, after the same [safety checks](/cli/feature/test#safety-checks) as `feature:test`. They can import the product's `src/` and the features at the version the product uses.

### Passing them your variables
{: #what-the-own-tests-are-handed }

The own tests get `SPLENT_APP` and what pytest reads, not the rest of your environment. To pass them a variable, such as the address of a throwaway database server, name it in `pyproject.toml`.

```toml
[tool.splent.test]
env = ["MIGRATION_V2_TEST_*"]
```

```bash
export MIGRATION_V2_TEST_DB_HOST=migv2_db
splent product:test
```

```
     handing the tests MIGRATION_V2_TEST_DB_HOST ([tool.splent.test] env)
```

An entry is a variable's name or a prefix ending in `*`. The run prints the names, never the values. `SPLENT_*` and `MARIADB_*` are never passed, so your variables cannot point the tests at another database. The features' tests do not get them, and starting the server is up to you.

---

## Production safety
{: #production-safety }

A product with `SPLENT_ENV=prod` in its `docker/.env` or in its running web container is in production. One such product stops the whole run.

```
❌ Cannot run tests in production.
   A production deployment is active for app_b.

   Stop the deployment and start dev:
     splent product:deploy --down
     splent product:derive --dev
```

---

## Reference

| Option | Description |
|--------|-------------|
| `--product NAME` | A product to test. Repeat it for several. Default, the active product |
| `--unit` | Unit tests only |
| `--integration` | Integration tests only |
| `--functional` | Functional tests only |
| `-v` | Verbose output |
| `-j, --jobs N` | Test runs at a time |
| `--no-ui-audit` | Leave out `product:ui-audit`, and run every test |
| `--cov` | Measure the coverage of the features' code |

| Message | Meaning |
|---------|---------|
| `ℹ️  <product>: no features declared.` | Only the own tests run, if any |
| `<product>'s own tests (tests/) run only without a level flag.` | They were left out |
| `no tests collected in tests/` | The product passes |
| `The UI audit did not run.` | The stack or the app is down. The run goes on |
| `❌ Product not found: <product>` | No product of that name in the workspace |
| `❌ No product selected and no --product given.` | Select a product or pass `--product` |
| `[tool.splent.test] env names '<entry>', ...` | An entry is neither a variable's name nor a prefix ending in `*` |

To test a sample of the products of a whole line, use [`spl:test`](/cli/spl/test).
