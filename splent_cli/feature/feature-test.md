---
layout: default
title: feature:test
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/test
nav_order: 5
---

# feature:test
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:test` runs the tests of one feature, or of every feature of the selected product.

```bash
splent feature:test reports
```

```
🧪 Running tests for reports [unit, integration, functional]...
  3 test runs on 3 workers, each with its own test database.

  ▶  splent_feature_reports
     unit
4 passed in 0.15s
     integration
3 passed in 1.39s
     functional
1 passed in 1.22s

✅ Test runs: 3 passed.
```

The last line counts pytest runs. The number of tests is on pytest's own lines. If a run fails, the command exits 1.

There are two places to run them.

| | In the product | In a [neutral app](#the-neutral-app) |
|---|---|---|
| **The app holds** | Everything the product declares | The feature and what it requires, nothing of the product |
| **Tells you** | Whether the feature works in this product | Whether the feature works on its own |
| **When** | The product declares the feature | It does not, or you pass `--neutral` |

---

## Options
{: #requirements }

| Option | What it does |
|--------|--------------|
| `FEATURE_REF` | The feature, as `notes`, `splent_feature_notes` or the entry the product declares, `splent-io/splent_feature_notes@v1.12.0`. Without it, every feature declared for the current `SPLENT_ENV` |
| [`--unit`, `--integration`, `--functional`, `--e2e`, `--load`](#levels) | Run only these levels |
| `-k KEYWORD` | Run only the tests whose name matches |
| `-v` | Verbose pytest output |
| [`--cov`](#measuring-coverage) | Measure the coverage |
| [`--with FEATURE`](#which-copy-is-tested) | Use your working copy of `FEATURE` instead of the pinned release. Repeatable |
| [`--neutral`](#the-neutral-app) | Test in a neutral app. Needs `FEATURE_REF` |
| [`-j`, `--jobs N`](#running-in-parallel) | Runs at a time. Default `SPLENT_TEST_JOBS`, or every CPU but two, up to 12 |

It needs a selected product (`SPLENT_APP`), up with `splent product:up --dev`. The tests run in its web container, whose image brings pytest. Ctrl-C stops them too.

---

## Choosing the levels
{: #levels }

Without a level flag it runs `unit`, `integration` and `functional`. You can combine the flags.

| Level | Tests | Needs |
|-------|-------|-------|
| `--unit` | Services and helpers in isolation | Mocks only |
| `--integration` | Repositories, queries and relationships | The test database |
| `--functional` | Endpoints, redirects and rendered HTML | Flask's test client and the database |
| `--e2e` | Whole browser flows | A running server and Selenium |
| `--load` | The `test_*.py` files under `tests/load` | A running server |

Run the scaffolded `locustfile.py` with `splent product:locust <feature>`, since it is not a pytest file. [Test levels](/foundations/feature-testing/levels) explains how to write each level.

---

## Measuring coverage
{: #measuring-coverage }

```bash
splent feature:test --cov
```

```
  Coverage of the features' code (tests left out)
    auth        81.4%  2210/2715 lines
    dataset     86.0%  4021/4676 lines
    total       84.2%  6231/7391 lines
  report   /workspace/.splent_cache/coverage/my_product/html/index.html, /workspace/.splent_cache/coverage/my_product/coverage.json
```

The HTML report shows the lines no test reached, and each run replaces it. Tests, migrations and `conftest.py` are not counted. A neutral app is not measured. It needs `pytest-cov` where the tests run.

---

## Which copy is tested
{: #which-copy-is-tested }

The one the product declares, taken from the first of these that exists.

1. The product's link under `features/`, to the pinned release or to the working copy of an editable feature.
2. For a pinned feature, that release in `.splent_cache`.
3. For an editable feature, its working copy at the workspace root, whatever its folder is called (see [What each folder is](/cli/workspace#what-each-folder-is)).

{: .warning }
> A pinned feature is tested at its pinned release, even when you have a working copy of it. Your changes are not tested unless you name it with `--with`.

```bash
splent feature:test notes --with notes
```

```
  Loading splent_feature_notes from its working copy in splent_feature_notes/ instead of v1.18.0, the version my_first_app pins.
```

To work on a feature for a while, make it editable with [`feature:unlock`](/cli/feature/unlock). The app loads the tested copy through `SPLENT_FEATURE_SOURCES`, see [Feature sources](/framework/feature-loading#feature-sources).

---

## Testing two features together
{: #testing-two-features-together }

```bash
splent feature:test reports --with notes --with mailer
```

The tests of `reports` run against your working copies of `notes` and `mailer`, instead of the versions the product pins. Each feature named with `--with` must have a working copy at the workspace root, and the product must declare it, except in a neutral app.

---

## Testing in a neutral app
{: #the-neutral-app }

```bash
splent feature:test card_payments
splent feature:test landing --neutral
```

```
  splent_feature_card_payments is not declared in my_product, so its tests run in a neutral app.
  Neutral app: the framework, these features and their default configuration.
  Nothing of my_product reaches it but its test database.
    splent_feature_sessions_on_disk    v1.2.0        platform: where the sessions live
    splent_feature_accounts            v1.22.0       platform: who is signed in
    splent_feature_my_theme            v0.14.0       platform: the shells and the error pages
    splent_feature_shop                v0.5.0        required by card_payments
    splent_feature_card_payments       working copy  under test
```

In the [CI of a feature](/cli/feature/sync-template#ci) there is no product at all, and the command tests the feature this way.

It is a new product in a temporary directory, removed after the run, so no template or setting of yours can make the tests pass or fail.

| The app holds | Taken from |
|---------------|------------|
| The feature under test | Its working copy, or the release you name as `<feature>@<version>` |
| What it requires | `requires.features`, `requires.features_manual` and the base it refines, at the newest release on the forge that meets each specifier, and what those require in turn |
| What its tests import | Each feature an `import`, `importlib.import_module` or `__import__` in its tests spells out, at its newest release. `pytest.importorskip` does not count |
| What its tests name | `[tool.splent.test] features`, for features the tests use without importing them |
| The [platform](#the-platform) | One feature for sessions, sign-in and shells, unless a feature above already is it |
| `--with FEATURE` | Its working copy, in place of the release, or in addition. It need not be declared anywhere |
| The configuration | The framework's defaults and each feature's `[tool.splent.config]` |

Features only the tests need go in the feature's `pyproject.toml`.

```toml
[tool.splent.test]
features = ["shop>=0.9.0", "notes_tags"]
```

Missing releases are cloned into `.splent_cache`. If the forge does not answer, the newest cached release that meets the specifier is used.

Python packages the product's image lacks are installed for that run only. SPLENT's own packages are not, so a feature that needs a newer framework than the container's stops the run.

### The platform
{: #the-platform }

A product cannot start or render without three things that features provide. The neutral app holds one feature for each.

| Capability | A feature provides it when |
|------------|----------------------------|
| Where the sessions live | Its `config.py` or `__init__.py` sets `SESSION_TYPE` |
| Who is signed in | It sets up Flask-Login's `LoginManager` |
| The shells | It ships `templates/public_base.html` |

If no feature of the app provides one, it is taken from `.splent_cache`, the release that requires the fewest other features, then the first by name. If the cache has none, it comes from the [marketplace](https://marketplace.splent.io). If there is none there either, it stops.

```
❌ The neutral app cannot be put together: no release in .splent_cache or in the marketplace provides sessions (a feature that sets SESSION_TYPE), and the app does not start without one. Name one in [tool.splent.test] features, or give a working copy with --with.
```

---

## Running in parallel
{: #running-in-parallel }

```bash
splent feature:test -j 4
```

```
🧪 Running tests for 48 feature(s) [unit, integration, functional]...
  48 test runs on 4 workers, each with its own test database.
```

Set `SPLENT_TEST_JOBS` in the product's `.env` to change the default for everyone.

| What | How it works |
|------|--------------|
| **Databases** | The first worker uses `MARIADB_TEST_DATABASE`, the next ones `<that name>_2`, `<that name>_3` and so on. They are created with the root password of the product's database, and kept |
| **Other shared resources** | Each run gets `SPLENT_TEST_WORKER`, the worker's number. Use it to keep apart a search index or a cache prefix |
| **Output** | Each run is printed whole when it ends. With `-j 1`, as the tests go |
| **`--e2e` and `--load`** | Always one at a time, since they use the product's running server |

Each feature gets one pytest run, or one per level when there are workers to spare. A feature with many tests is split into parts by file, shown as `part 2 of 3`, using the times of the last [`product:test-profile`](/cli/product/test-profile).

A product runs one `feature:test` at a time. A second one prints `Another test run is using this product's test database. Waiting for it to finish...` and waits.

---

## Safety checks
{: #safety-checks }

The tests empty the database they use, so the command checks it first.

| Check | Refuses when |
|-------|--------------|
| Production | `SPLENT_ENV=prod` is in the product's `docker/.env`, in the running web container, or in the command's own environment there |
| `TESTING` | `TESTING` is not `True` in the Flask configuration |
| Test database | The database name lacks `test`, or is the development database (`MARIADB_DATABASE`) |

A neutral app uses `MARIADB_TEST_DATABASE`, which must be set, contain `test` and differ from `MARIADB_DATABASE`.

```
❌ Non-test database in use: <database>
   URI: <masked URI>

   Tests require a database with 'test' in its name, other than
   the development database (MARIADB_DATABASE).
   If a production deployment is running, stop it first:
     splent product:deploy --down
```

---

## Messages

| Message | Meaning |
|---------|---------|
| `Running the tests one at a time: <reason>.` | The worker databases could not be created |
| `<level>  skipped, no test_*.py files` | The level's folder has no tests. A missing folder is skipped quietly |
| `No tests ran. No test_*.py files at the selected levels.` | Nothing ran. Exits 0 |
| `<feature> not found on disk` | A declared feature has no copy. It is skipped |
| `my_app declares splent_feature_notes pinned at v1.12.0, not v1.0.0.` | The version you gave is not the one declared |
| `There is no copy of <feature> in the workspace to test` | An undeclared feature with no working copy and no cached release. Clone it first |
| `--with <feature>, but <feature> has no working copy at the workspace root.` | Run `splent feature:unlock <feature>` |
| `End-to-end tests drive the product's running server` | `--e2e` does not work in a neutral app, which is never served |
| `<requirer> requires shop>=2.0, and the release the neutral app loads is v1.22.0.` | No release meets every specifier |
| `Cannot run tests in production.` | Stop the deployment with `splent product:deploy --down` |
| `<product>_web is not running` | Start the product with `splent product:up --dev` |

---

## See also

- [`product:test`](/cli/product/test) runs the product's own tests.
- [`feature:create`](/cli/feature/create) scaffolds one test folder per level.
- [Feature testing](/foundations/feature-testing) explains the levels and the fixtures.
- [A model of a feature the app does not load](/framework/database#a-model-of-a-feature-the-app-does-not-load) explains what a test that imports one can do.
