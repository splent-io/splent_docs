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

Runs a product's tests, for one or more products: [`feature:test`](/cli/feature/test) for every feature it declares, then the [product's own tests](#the-products-own-tests) under `tests/`, when it has any. It works with or without a selected product, so you can test another product without selecting it.

---

## Example

```
$ splent product:test --product sample_splent_app --unit

🧪 product:test — 1 product(s)

  ▶  sample_splent_app  (7 features)

🧪 Running tests for 5 feature(s) [unit]...

  ▶  splent_feature_notes
     unit
  1 passed in 0.08s

  ▶  splent_feature_reports
     unit
  4 passed in 0.16s

✅ All 1 product(s) passed.
```

A level flag asks for a quick, partial run, so the product's own tests wait for a run without one.

```
$ splent product:test --product my_first_app

🧪 product:test — 1 product(s)

  ▶  my_first_app  (7 features)
  ...

  ▶  my_first_app  its own tests (1 file(s) in tests/)
  ...
tests/test_urls.py ....                                                  [100%]

============================== 4 passed in 1.02s ===============================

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

Without a level flag it runs all three, as `feature:test` does, and then the product's own tests.

---

## What it does

1. Checks every product of the run for a production deployment before any test starts (see [below](#production-safety)).
2. For each product, runs `feature:test` with `SPLENT_APP` set to that product. The tests run in the product's web container, one run at a time, and stop when the command stops, as [`feature:test`](/cli/feature/test#requirements) describes. A product that declares no features says `ℹ️  <product>: no features declared.` and goes on.
3. Then, without a level flag, runs the product's own tests, see [below](#the-products-own-tests).

A product fails when either part fails, and the next product is tested all the same. [`product:release`](/cli/product/release) runs this command as one of its checks, and so does the test job of the product's [CI](/foundations/continuous-delivery#the-features-tests).

### The product's own tests
{: #the-products-own-tests }

A product may keep tests of its own under `tests/`, in files named `test_*.py` or `*_test.py`. They check the configuration the product is, which no feature's tests can, such as the URLs it promises to keep serving through the features it pins. Running them here means they run wherever the features' tests run: from the CLI, in the checks of `product:release` and in the CI.

- **Where.** They build the product's app, so from the CLI container they run in the product's web container, as `feature:test` does, one test run at a time on the test database, stopped when the command stops, and after the same [safety checks](/cli/feature/test#safety-checks).
- **Which features.** The ones the product's app loads, at the version it pins, or from the working copy an editable feature is linked to. A working copy named in `SPLENT_FEATURE_SOURCES` is not used, so `feature:test --with` has no counterpart here.
- **The product's package.** Its `src/` goes on `PYTHONPATH` after the features, so a test can import it in the CI job too, which does not install the product.
- **Levels.** They are not split by level. With a level flag the run says `<product>'s own tests (tests/) run only without a level flag.` and leaves them out.
- **Nothing collected.** The run says `no tests collected in tests/`, and the product passes.

A product without a `tests/` folder runs its features' tests alone.

They run through the hidden `product:test --own-tests`, which runs only the own tests of one product, the one `--product` names or else the active one. It refuses a second `--product` with `❌ --own-tests runs one product's tests. Pass one --product at most.`

### What the own tests are handed
{: #what-the-own-tests-are-handed }

The exec into the web container carries `SPLENT_APP` and what pytest reads (`PYTEST_ADDOPTS`, `PYTHONDONTWRITEBYTECODE`), not the rest of your environment. A test that needs something only you have, such as a throwaway database server you started for it, names its variables in the product's `pyproject.toml`:

```toml
[tool.splent.test]
# The migrator's tests use a server of their own, never the test database.
env = ["MIGRATION_V2_TEST_*"]
```

```bash
export MIGRATION_V2_TEST_DB_HOST=migv2_db MIGRATION_V2_TEST_DB_ROOT_PASSWORD=...
splent product:test --own-tests
```

```
     handing the tests MIGRATION_V2_TEST_DB_HOST, MIGRATION_V2_TEST_DB_ROOT_PASSWORD ([tool.splent.test] env)
```

- **Entries.** A variable's name, or a prefix ending in `*`. Anything else stops the run with `[tool.splent.test] env names '<entry>', which is neither a variable's name nor a prefix ending in *`.
- **What goes.** The variables set in your environment that an entry matches, by name: Docker reads each value from the CLI's environment, so a password is not an argument of the exec. The run says their names, never their values.
- **What never goes.** `SPLENT_*`, which the run sets itself, and `MARIADB_*`: the tests use the web container's database settings, so a variable of yours cannot point them at another database.
- **Elsewhere.** In the web container and in the CI job that stands in for it, the tests already run in the whole environment.
- **Nothing is started.** `product:test` hands over what you set. It starts no server, so a test that finds none skips or fails as it was written to.

`feature:test`, and the features' half of `product:test`, are not handed them.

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
