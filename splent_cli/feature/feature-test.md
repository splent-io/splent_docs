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

Runs the tests of one feature, or of every feature of the active product, at the levels you choose. The tests run in the product's web container, where the features and their dependencies are installed, against the product's app, or against a [neutral app](#the-neutral-app) that holds the feature and nothing of the product.

---

## Example

```bash
splent feature:test                            # every feature, default levels
splent feature:test notes                      # one feature
splent feature:test --unit                     # unit tests only, the fastest
splent feature:test reports --integration -v   # one level of one feature, verbose
splent feature:test -k test_publish            # a keyword across every feature
splent feature:test reports --with notes       # reports' tests against notes' working copy
splent feature:test card_payments              # not in the product: a neutral app
splent feature:test landing --neutral          # in the product, tested without it
```

```
🧪 Running tests for reports [unit, integration, functional]...

  ▶  splent_feature_reports
     unit
4 passed in 0.15s
     integration
3 passed in 1.39s
     functional
1 passed in 1.22s

✅ Test runs (feature × level): 3 passed.
```

The summary counts pytest runs, one per feature and level. The test counts are pytest's own lines above it.

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | Optional. The short name (`notes`), the full name (`splent_feature_notes`) or the ref as the product declares it (`splent-io/splent_feature_notes@v1.12.0`). A namespace or version you give must match the declaration, or the command stops, as in `my_app declares splent_feature_notes pinned at v1.12.0, not v1.0.0.` Without it, every declared feature is tested. |
| `--unit` | Only unit tests. |
| `--integration` | Only integration tests. |
| `--functional` | Only functional tests. |
| `--e2e` | Only end-to-end (Selenium) tests. |
| `--load` | Only `test_*.py` files under `tests/load`. The scaffolded `locustfile.py` is not a pytest file. Run it with `splent locust <feature>`. |
| `-k KEYWORD` | Only tests whose name matches the keyword, passed to pytest. |
| `-v` | Verbose pytest output. |
| `--with FEATURE` | Repeatable. Load `FEATURE` from its working copy at the workspace root too, instead of the version the product pins. See [Testing two features together](#testing-two-features-together). |
| `--neutral` | Run the tests in a [neutral app](#the-neutral-app) instead of the product's. Automatic for a feature the product does not declare. Needs `<feature_name>`. |

With no level flag, the levels are `--unit --integration --functional`.

---

## What it does

1. **Moves into the product's web container**, `<product>_web`, when run from the CLI container, and runs there with the same arguments (see [Requirements](#requirements)).
2. **Chooses the app.** A feature the product declares is tested in the product's app. One it does not declare, or any with `--neutral`, is tested in a [neutral app](#the-neutral-app), which the command puts together and prints first, from the CLI container, so every release it needs is in the cache before the run.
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
3. **Checks the test environment.** It refuses to run against production or a database that is not a test database (see [Safety checks](#safety-checks)).
4. **Runs pytest** once per feature and level, from the copy described in [Which copy is tested](#which-copy-is-tested).

### Test levels

```
tests/
├── conftest.py           # Shared fixtures (imports from splent_framework.fixtures)
├── unit/                 # Mocked dependencies, no DB, no HTTP — fast
├── integration/          # Real test DB, repositories, services
├── functional/           # Flask test_client, full HTTP request/response cycles
├── e2e/                  # Selenium browser automation (real server required)
└── load/                 # Locust performance tests
```

| Level | What it tests | Needs | Speed |
|-------|--------------|-------|-------|
| **unit** | Services and helpers in isolation | Mocks only | ~0.1s |
| **integration** | Repositories, queries, relationships | The test database | ~1s |
| **functional** | Endpoints, redirects, rendered HTML | Flask test client and the database | ~1s |
| **e2e** | Whole browser flows | A running server and Selenium | ~10s |
| **load** | Performance under concurrent users | A running server and Locust | varies |

`feature:create` scaffolds this layout. How to write each level is in [Test levels](/foundations/feature-testing/levels).

### Which copy is tested
{: #which-copy-is-tested }

The tests come from the first copy found.

1. The working copy at the workspace root, `<workspace>/<feature>/`.
2. The product's link under `features/` to the version it declares, the one the app loads. For an editable feature that link leads to the working copy.
3. That version in the cache, `.splent_cache/features/<namespace>/<feature>@<version>`, when the product has no link to it yet.

Never another version that happens to be in the cache, which keeps every release any product of the workspace has used. So a feature you are editing is tested from its working copy, even when the product pins a released version, and the command says so.

```
  my_first_app pins splent_feature_notes at v1.18.0. This run tests the working copy in splent_feature_notes/ instead.
```

The app under test loads that same copy. `feature:test` sets `SPLENT_FEATURE_SOURCES=<feature>=<copy>` for pytest, and the framework (1.18.0 or later) [loads the feature from that directory](/framework/feature-loading#feature-sources) instead of through the link. The other features load through their links, at the versions the product declares, unless `--with` names them. To test the pinned version, the feature must have no working copy at the workspace root.

The `PYTHONPATH` of a run holds one copy of each feature, the copy the app under test loads, so a test that imports another feature's models gets the code the app runs.

1. The copy whose tests run.
2. The working copies `--with` names.
3. Every other feature the product declares for `SPLENT_ENV`, through the product's link, so at the version it pins, or from the working copy of an editable one.

No other version from the cache and no working copy the product does not declare. When the product has no link to the version it declares but links another one, that one is used, as the framework's loader falls back to it. pytest imports `conftest.py`, and every feature it names, before the app exists, so with every cached version on the path an old release could be imported ahead of the one the product pins, and the app would then fail on a module only the pinned release has.

### Testing two features together
{: #testing-two-features-together }

A test that crosses into another feature, such as reports' tests writing notes through notes' service, runs against the version of notes the product pins. When you change both features together, name the other one with `--with`, once per feature.

```bash
splent feature:test reports --with notes --with mailer
```

Each one loads from its working copy at the workspace root, and the command says so.

```
  Loading splent_feature_notes from its working copy in splent_feature_notes/ instead of v1.20.0, the version my_first_app pins.
```

`SPLENT_FEATURE_SOURCES` then lists them after the feature under test, `splent_feature_reports=<copy>,splent_feature_notes=<copy>,...`. A feature the product does not declare is refused, since the app would never load it, and so is one without a working copy at the workspace root.

```
❌ --with notes, but splent_feature_notes has no working copy at the workspace root.
   Run 'splent feature:unlock notes' to make one.
```

### The neutral app
{: #the-neutral-app }

The product's app is the right test of the product, and the wrong gate for a feature of the catalogue. A template of the same name, an error handler or a setting of one product (`NOTES_PUBLIC_INDEX=false`) fails the tests of a feature other products use, and a feature the product does not declare cannot be tested in it at all. The neutral app is a new product, written to a temporary directory for the run and removed after it.

| What | Where it comes from |
|------|---------------------|
| The app | The files [`product:create`](/cli/product/create) writes for a new product's package: `__init__.py`, `config.py`, `base_template.html`, the 400 and 401 pages. Its `pyproject.toml` declares the features below in their load order, with no SPL |
| The feature | The copy whose tests run: its working copy at the workspace root, or the release `<feature_name>@<version>` names, from the cache |
| What it requires | `requires.features` and `requires.features_manual` of its contract, and the base it refines, at the newest release on the forge that meets the specifier (`shop>=1.20.0`), and what those require in turn. `features_optional` is left out |
| What its tests import | A feature named in an `import` of its tests (`from splent_io.splent_feature_shop.repositories import ShopRepository`), or in an `importlib.import_module` or `__import__` call that spells out the module, at its newest release. Read from the source, nothing runs. `pytest.importorskip` does not count, since its test skips without the feature |
| What its tests name | The features its `[tool.splent.test] features` lists, for the ones its tests reach in a way no scan reads, such as a module name built at run time. Short names with an optional specifier, as in the contract (CLI 1.45 and later) |
| The platform | What the framework leaves to a feature and cannot do without, unless a feature above already is it: where the sessions live, who is signed in, and the shells. Each is found by what the framework asks of the feature, never by its name, see [The platform](#the-platform) |
| `--with FEATURE` | Its working copy at the workspace root, in place of the release, or in addition when nothing requires it. The feature need not be declared anywhere |
| The configuration | The framework's defaults and each feature's `[tool.splent.config]`, the later feature winning, as [`product:env --merge`](/cli/product/env) writes them for a new product |

#### The platform
{: #the-platform }

Three things a product cannot start or render without are left to features, and the neutral app holds one feature for each.

| Capability | A feature is it when | Why the app needs it |
|------------|----------------------|----------------------|
| Where the sessions live | its `config.py` or `__init__.py` sets `SESSION_TYPE` | `SessionManager` stops the app without it |
| Who is signed in | it sets up Flask-Login's `LoginManager` | `login_required` and `role_required` ask it who the user is |
| The shells | it ships `templates/public_base.html` | the public shell resolves to it, and the 404 and 500 pages a new product leaves to it come with it |

A feature of the app that is one already is it, whether the feature under test requires it, its tests import it or `--with` gives it, so a feature tested with another session store gets that one. A missing one is a release in `.splent_cache`, each feature asked at its newest release there and a refinement left out, since it is its base's. When several are, the one that requires the fewest other features wins, then the first by name, so the app holds as little as it can and the same every time. The release loaded is then the newest on the forge, as for any other member. When none is (CLI 1.49 and later), the command stops and says which one is missing.

```
❌ The neutral app cannot be put together: no release in .splent_cache provides sessions (a feature that sets SESSION_TYPE), and the app does not start without one. Name one in [tool.splent.test] features, or give a working copy with --with.
```

Up to CLI 1.48 the CLI named the three features itself.

Every release comes from the forge, and is cloned into `.splent_cache` when it is not there. When the forge does not answer, the newest release in the cache that meets the specifier is used, and the command says so. A requirement no release meets stops the command, and so does a feature whose specifier the release chosen for another one does not meet.

```
❌ The neutral app cannot be put together: card_payments requires shop>=2.0, and the release the neutral app loads is v1.22.0.
```

The tests get nothing of the product's environment but its test database: `PATH` and the locale, `PYTEST_ADDOPTS`, the `MARIADB_*` settings of the database, and `SPLENT_ENV`. `WORKING_DIR` is the temporary directory and `SPLENT_APP` is `splent_neutral_app`. The `PYTHONPATH` holds the app and one copy of each feature, the feature under test first.

The tests run in the product's web container, whose image installs the dependencies of the product's own features. When a feature of the app asks in `[project].dependencies` for a package the image does not have, or not at the version asked for (a feature the product does not declare yet, or a release that added one), the run installs it in a virtual environment of its own, in the same temporary directory, and runs pytest with it. The environment sees the image's packages, so pip adds only what is missing, and it is removed with the app. The image's `site-packages` is never written to, and the product's own tests never see what a neutral run installed.

```
  my_product's image lacks what these need, so the run installs it in a
  virtual environment of its own, removed after it:
    stripe>=8.0 (card_payments needs it, not installed)
    qrcode>=7.4 (card_payments needs it, not installed)
```

The install needs the package index, as the image build does; when pip cannot install them, the command stops with what pip said. SPLENT's own packages are never installed this way: the container has the workspace's copies of the framework, the CLI and the features, and one from the index would replace the copy under test. A feature that asks for a newer framework than the container's stops the run instead.

```
❌ The neutral app needs SPLENT packages that my_product's container
   does not have at the version asked for:
     splent_framework>=1.23.0 (card_payments needs it, 1.22.0 is installed)
   The container has the workspace's copies of them. Update the
   working copy, or run the tests in a product that declares the
   feature.
```

A test of the neutral app that needs a feature it does not hold fails, or skips when the test says so (`pytest.skip("the product does not install billing")`). Add the feature to the contract when the feature cannot work without it, name it in `[tool.splent.test] features` when only the tests need it, or name its working copy with `--with` for the run.

```toml
# reports' tests reach shop and notes_tags by a module name they build.
[tool.splent.test]
features = ["shop>=0.9.0", "notes_tags"]
```

A model of a feature the app does not load, imported by a test, used to break every later query of the run when it could not be mapped without its feature (collections' `Collection`, whose relationship to `Item` needs the column collections' refinement adds). With splent_framework 1.27 the query that meets it fails, naming the class, and the framework leaves the class out of the mappers and logs which feature to load, so the rest of the run is unaffected. See [A model of a feature the app does not load](/framework/database#a-model-of-a-feature-the-app-does-not-load).

### Safety checks

| Check | Refuses when |
|-------|--------------|
| **Production** | `SPLENT_ENV=prod` is in the product's `docker/.env` (read as a `.env` file, so quotes, `export` and any letter case count), in the running web container, or in the command's own environment inside that container |
| **TESTING** | `TESTING` is not `True` in the Flask configuration |
| **Test database** | The database name in `SQLALCHEMY_DATABASE_URI` lacks `test`, or is the development database (`MARIADB_DATABASE`). User, password and host are not checked |

In a neutral app the checks are the same, read from the environment the tests get: production refuses, and the database is `MARIADB_TEST_DATABASE`, which must be set, contain `test` and not be `MARIADB_DATABASE`. The product's app is never built.

Messages show the URI with the password masked (`mysql+pymysql://user:***@host:3306/name`).

```
❌ Non-test database in use: <database>
   URI: <masked URI>

   Tests require a database with 'test' in its name, other than
   the development database (MARIADB_DATABASE).
   If a production deployment is running, stop it first:
     splent product:deploy --down
```

---

## Special cases

- **A level with no tests.** A level whose directory has no `test_*.py` files prints `<level>  skipped, no test_*.py files` (for `load`, followed by `. Run the Locust file with splent locust <feature>`). A level with no directory is skipped quietly. When nothing ran, the command prints `⚠️  No tests ran. No test_*.py files at the selected levels.` and exits 0.
- **A feature not on disk** is skipped with a warning. One the product does not declare and the workspace holds no copy of stops the command with `There is no copy of <feature> in the workspace to test`.
- **End-to-end tests in a neutral app.** `--e2e` is refused there, since those tests drive the product's running server and the neutral app is never served.
- **`--neutral` without a feature** is a usage error. The neutral app is built for one feature.
- **A failing suite** makes the command exit 1, for CI.

## Requirements

The tests run where the product runs. From the CLI container, `feature:test` runs itself again inside the product's web container with `docker exec`, and exits with that run's exit code. If the container is not running, it stops.

The exec runs as the user who owns the workspace (its files' uid and gid), not as the image's user, which is root in a development image. Whatever the run writes into the working copies, `__pycache__`, `.pytest_cache` and what the tests leave, is that user's, so a release can rewrite it. When the image has no account for that uid, Docker runs the bare uid, and the exec names it in `USER` and `LOGNAME` with `HOME` under `/tmp`. A workspace root owns runs as root, as before. `product:test` and the release gate run the same way.

```
  my_first_app_web is not running, so the tests would run against the CLI's own
  environment, where the features' dependencies are not installed.

  Start the product first:
    splent product:up --dev
```

- The product up in development mode. Its image installs `splent_framework[dev]`, which brings pytest.
- The run in the container lasts as long as the command. Stopping the CLI, with Ctrl-C or by stopping a [`product:release`](/cli/product/release) during its tests, stops the tests too.
- A product runs one test run at a time, since every run uses the same test database. A second run says `Another test run is using this product's test database. Waiting for it to finish...` and waits.
