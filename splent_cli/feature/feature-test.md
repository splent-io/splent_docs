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

## Introduction

`feature:test` runs the tests of one feature, or of every feature of the selected product. The tests run in the product's web container, against the product's app or against a [neutral app](#the-neutral-app) that holds the feature and nothing of the product. Run it while you work on a feature and before you release it.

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

The summary counts pytest runs. The test counts are pytest's own lines above it. A failing run makes the command exit 1, so it stops a CI job.

---

## Testing every feature

```bash
splent feature:test
```

Without a feature, it tests every feature the product declares for the current `SPLENT_ENV`. A feature with no copy on disk is skipped with a warning.

You can name a feature by its short name (`notes`), its package name (`splent_feature_notes`) or the entry the product declares (`splent-io/splent_feature_notes@v1.12.0`). A namespace or version you give must match the declaration, or the command stops.

---

## Running in parallel
{: #running-in-parallel }

```bash
splent feature:test -j 4
```

By default as many runs go at once as the machine has CPUs, but two, up to twelve. Each feature gets one pytest run for its unit, integration and functional tests, so its app starts once. With fewer features than workers, each level gets a run of its own so every worker has something to do.

A feature with much more than its share of the tests would keep every other worker waiting, so its run is split into several of about that share, each test file whole, the longest files spread first. Within each part the files keep the order the whole run had, its levels in turn. How long each file takes comes from the last [`product:test-profile`](/cli/product/test-profile) of the product, matched to the same file in any version of the feature, or is guessed from the number of files. Its output shows `part 2 of 3` next to the levels.

Every worker has its own test database, so no run empties another's tables. The first worker uses `MARIADB_TEST_DATABASE`, the next ones `<that name>_2`, `<that name>_3` and so on. They are created the first time, with the root password of the product's database, and kept for later runs. Each run also gets `SPLENT_TEST_WORKER`, the worker's number, for anything else your tests must keep apart, such as a search index or a cache prefix.

```
🧪 Running tests for 48 feature(s) [unit, integration, functional]...
  48 test runs on 4 workers, each with its own test database.
```

The heaviest runs start first, and each run's output appears whole as soon as it ends, so the short ones never wait for a long one. `-j 1` runs one at a time and prints as the tests go. `--e2e` and `--load` always run one at a time, since they drive the product's running server. If the worker databases cannot be created, the command says why and runs one at a time.

Set `SPLENT_TEST_JOBS` in the product's `.env` to change the default for everyone.

{: .note }
> Two levels with a test file of the same name, in folders without `__init__.py`, get separate runs, since pytest cannot collect both in one.

---

## Choosing the levels

```bash
splent feature:test --unit
splent feature:test reports --integration --functional
```

With no level flag it runs `unit`, `integration` and `functional`. Each flag picks one level, and you can combine them.

| Level | Tests | Needs |
|-------|-------|-------|
| `--unit` | Services and helpers in isolation | Mocks only |
| `--integration` | Repositories, queries and relationships | The test database |
| `--functional` | Endpoints, redirects and rendered HTML | Flask's test client and the database |
| `--e2e` | Whole browser flows | A running server and Selenium |
| `--load` | The `test_*.py` files under `tests/load` | A running server |

The scaffolded `locustfile.py` is not a pytest file, so run it with `splent product:locust <feature>`. [`feature:create`](/cli/feature/create) scaffolds one folder per level under `tests/`, and [Test levels](/foundations/feature-testing/levels) explains how to write each one.

---

## Running only some tests

```bash
splent feature:test -k test_publish -v
```

`-k` passes a keyword to pytest, so only the tests whose name matches run. `-v` turns on pytest's verbose output.

---

## Measuring coverage

```bash
splent feature:test --cov
```

`--cov` measures how much of each feature's code the tests run. A feature's tests, its migrations and its `conftest.py` are not counted. After the runs it prints one line per feature, lowest first, and the total:

```
  Coverage of the features' code (tests left out)
    auth        81.4%  2210/2715 lines
    dataset     86.0%  4021/4676 lines
    total       84.2%  6231/7391 lines
  report   /workspace/.splent_cache/coverage/my_product/html/index.html, /workspace/.splent_cache/coverage/my_product/coverage.json
```

The HTML report shows the lines no test reached. The JSON report is the same data, for scripts. Each run replaces the previous report. A feature tested in a neutral app is not measured. It needs `pytest-cov` where the tests run.

---

## Which copy is tested
{: #which-copy-is-tested }

The tests come from the copy the product declares, the one its app loads.

1. The product's link under `features/` to the version it declares: the release it pins, or the working copy of an editable declaration.
2. That release in `.splent_cache`, when the product has no link to it yet.
3. For an editable declaration with no link yet, its working copy at the workspace root, found by its `[tool.splent.contract]` whatever its folder is called (see [What each folder is](/cli/workspace#what-each-folder-is)).

A pinned feature is tested at the release the product pins, even when the workspace holds a working copy of it, as it does for every feature [`workspace:sync`](/cli/workspace/sync) clones. That is what the product runs, and what [`product:upgrade`](/cli/product/upgrade) has to try. To test your working copy of a pinned feature, name it with `--with`.

```bash
splent feature:test notes --with notes
```

```
  Loading splent_feature_notes from its working copy in splent_feature_notes/ instead of v1.18.0, the version my_first_app pins.
```

The app under test loads the copy whose tests run, through `SPLENT_FEATURE_SOURCES`, as [Feature sources](/framework/feature-loading#feature-sources) explains. Every other feature loads at the version the product declares. To work on a feature for a while, make it editable with [`feature:unlock`](/cli/feature/unlock): its working copy is then what the product declares.

---

## Testing two features together
{: #testing-two-features-together }

```bash
splent feature:test reports --with notes --with mailer
```

When reports' tests write notes through notes' service, they run against the notes the product pins. If you are changing both, name each with `--with`. Each loads from its working copy at the workspace root, and a feature under test named with `--with` is tested from it too.

```
  Loading splent_feature_notes from its working copy in splent_feature_notes/ instead of v1.20.0, the version my_first_app pins.
```

A feature named with `--with` must have a working copy, and in the product's app it must also be declared.

---

## Testing in a neutral app
{: #the-neutral-app }

```bash
splent feature:test card_payments
splent feature:test landing --neutral
```

A feature the product does not declare is tested in a neutral app. `--neutral` chooses it for one the product declares, so a template, error handler or setting of your product cannot make a shared feature's tests pass or fail. The neutral app is a new product, written to a temporary directory and removed after the run.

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

| The app holds | Taken from |
|---------------|------------|
| The feature under test | Its working copy, or the release you name as `<feature>@<version>` |
| What it requires | `requires.features`, `requires.features_manual` and the base it refines, at the newest release on the forge that meets each specifier, and what those require in turn |
| What its tests import | Each feature an `import`, `importlib.import_module` or `__import__` in its tests spells out, at its newest release. `pytest.importorskip` does not count |
| What its tests name | `[tool.splent.test] features`, for features the tests reach in a way no scan reads |
| The [platform](#the-platform) | One feature for sessions, sign-in and shells, unless a feature above already is it |
| `--with FEATURE` | Its working copy, in place of the release, or in addition. It need not be declared anywhere |
| The configuration | The framework's defaults and each feature's `[tool.splent.config]` |

Name the features only the tests need in the feature's `pyproject.toml`, with the same short names and specifiers as the contract.

```toml
[tool.splent.test]
features = ["shop>=0.9.0", "notes_tags"]
```

The tests get nothing of the product but its test database. Releases are cloned into `.splent_cache` when missing. When the forge does not answer, the newest cached release that meets the specifier is used.

When a feature asks for a Python package the product's image lacks, the run installs it in a virtual environment of its own, in the same temporary directory. The image is never written to. SPLENT's own packages are never installed this way, so a feature that needs a newer framework than the container's stops the run.

### The platform
{: #the-platform }

A product cannot start or render without three things the framework leaves to features. The neutral app holds one feature for each, found by what it does, never by its name.

| Capability | A feature is it when |
|------------|----------------------|
| Where the sessions live | Its `config.py` or `__init__.py` sets `SESSION_TYPE` |
| Who is signed in | It sets up Flask-Login's `LoginManager` |
| The shells | It ships `templates/public_base.html` |

A feature already in the app wins. Otherwise the command takes a release from `.splent_cache`, the one that requires the fewest other features, then the first by name. When none provides a capability, it stops.

```
❌ The neutral app cannot be put together: no release in .splent_cache provides sessions (a feature that sets SESSION_TYPE), and the app does not start without one. Name one in [tool.splent.test] features, or give a working copy with --with.
```

---

## Safety checks
{: #safety-checks }

Before pytest runs, the command refuses to touch anything but a test database.

| Check | Refuses when |
|-------|--------------|
| Production | `SPLENT_ENV=prod` is in the product's `docker/.env`, in the running web container, or in the command's own environment there |
| `TESTING` | `TESTING` is not `True` in the Flask configuration |
| Test database | The database name lacks `test`, or is the development database (`MARIADB_DATABASE`) |

In a neutral app the database is `MARIADB_TEST_DATABASE`, which must be set, contain `test` and differ from `MARIADB_DATABASE`. Messages show the URI with the password masked.

```
❌ Non-test database in use: <database>
   URI: <masked URI>

   Tests require a database with 'test' in its name, other than
   the development database (MARIADB_DATABASE).
   If a production deployment is running, stop it first:
     splent product:deploy --down
```

---

## Advanced

{: .note }
> From the CLI container, `feature:test` runs itself again in `<product>_web` with `docker exec`, as the user who owns the workspace, so what the tests write stays yours. It exits with that run's code, and stopping the CLI with Ctrl-C stops the tests too.

{: .note }
> A product runs one `feature:test` at a time, since its runs share the test databases. A second one prints `Another test run is using this product's test database. Waiting for it to finish...` and waits.

{: .note }
> A test that imports a model of a feature the app does not load fails only the query that meets it. See [A model of a feature the app does not load](/framework/database#a-model-of-a-feature-the-app-does-not-load).

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `FEATURE_REF` | The feature to test. Without it, every declared feature |
| `--unit`, `--integration`, `--functional`, `--e2e`, `--load` | Run only these levels |
| `-k KEYWORD` | Only tests whose name matches, passed to pytest |
| `-v` | Verbose pytest output |
| `-j, --jobs N` | Runs at a time. Default `SPLENT_TEST_JOBS`, or every CPU but two, up to 12 |
| `--with FEATURE` | Load `FEATURE` from its working copy too. Repeatable |
| `--neutral` | Test in a neutral app. Needs `FEATURE_REF` |
| `--cov` | Measure the coverage of the features' code, and print it per feature. See [Measuring coverage](#measuring-coverage) |

### Messages

| Message | Meaning |
|---------|---------|
| `<n> test runs on <w> workers, each with its own test database.` | The runs go in parallel. See [Running in parallel](#running-in-parallel) |
| `Running the tests one at a time: <reason>.` | The worker databases could not be created, so the runs go one by one |
| `<level>  skipped, no test_*.py files` | The level's folder has no tests. A missing folder is skipped quietly |
| `No tests ran. No test_*.py files at the selected levels.` | Nothing ran. Exits 0 |
| `<feature> not found on disk` | No copy of a declared feature |
| `my_app declares splent_feature_notes pinned at v1.12.0, not v1.0.0.` | The version you gave is not the one declared |
| `There is no copy of <feature> in the workspace to test` | An undeclared feature with no working copy and no cached release. Clone it first |
| `--with <feature>, but <feature> has no working copy at the workspace root.` | Run `splent feature:unlock <feature>` |
| `End-to-end tests drive the product's running server` | `--e2e` in a neutral app, which is never served |
| `<requirer> requires shop>=2.0, and the release the neutral app loads is v1.22.0.` | No release meets every specifier |
| `Cannot run tests in production.` | Stop the deployment with `splent product:deploy --down` |
| `<product>_web is not running` | Start the product with `splent product:up --dev` |

---

## Requirements
{: #requirements }

- A selected product (`SPLENT_APP`), up in development mode with `splent product:up --dev`. Its image installs `splent_framework[dev]`, which brings pytest.

---

## See also

- [`product:test`](/cli/product/test) runs the product's own tests.
- [`feature:create`](/cli/feature/create) scaffolds the test folders.
- [Feature testing](/foundations/feature-testing) explains the levels and the fixtures.
