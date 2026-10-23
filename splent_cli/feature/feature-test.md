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

Runs the tests of one feature, or of every feature of the active product, at the levels you choose. The tests run in the product's web container, where the features and their dependencies are installed.

---

## Example

```bash
splent feature:test                            # every feature, default levels
splent feature:test auth                       # one feature
splent feature:test --unit                     # unit tests only, the fastest
splent feature:test profile --integration -v   # one level of one feature, verbose
splent feature:test -k test_login              # a keyword across every feature
splent feature:test profile --with auth         # profile's tests against auth's working copy
```

```
🧪 Running tests for profile [unit, integration, functional]...

  ▶  splent_feature_profile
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
| `<feature_name>` | Optional. The short name (`auth`), the full name (`splent_feature_auth`) or the ref as the product declares it (`splent-io/splent_feature_auth@v1.12.0`). A namespace or version you give must match the declaration, or the command stops, as in `my_app declares splent_feature_auth pinned at v1.12.0, not v1.0.0.` Without it, every declared feature is tested. |
| `--unit` | Only unit tests. |
| `--integration` | Only integration tests. |
| `--functional` | Only functional tests. |
| `--e2e` | Only end-to-end (Selenium) tests. |
| `--load` | Only `test_*.py` files under `tests/load`. The scaffolded `locustfile.py` is not a pytest file. Run it with `splent locust <feature>`. |
| `-k KEYWORD` | Only tests whose name matches the keyword, passed to pytest. |
| `-v` | Verbose pytest output. |
| `--with FEATURE` | Repeatable. Load `FEATURE` from its working copy at the workspace root too, instead of the version the product pins. See [Testing two features together](#testing-two-features-together). |

With no level flag, the levels are `--unit --integration --functional`.

---

## What it does

1. **Moves into the product's web container**, `<product>_web`, when run from the CLI container, and runs there with the same arguments (see [Requirements](#requirements)).
2. **Checks the feature argument.** A feature the product does not declare is refused before anything runs.
   ```
   ❌ Feature 'splent_feature_careers' is not declared in my_app.
      The app loads only the features its pyproject.toml declares.
      Declare it first, for example with
        splent feature:add <namespace>/splent_feature_careers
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
  my_first_app pins splent_feature_auth at v1.18.0. This run tests the working copy in splent_feature_auth/ instead.
```

The app under test loads that same copy. `feature:test` sets `SPLENT_FEATURE_SOURCES=<feature>=<copy>` for pytest, and the framework (1.18.0 or later) [loads the feature from that directory](/framework/feature-loading#feature-sources) instead of through the link. The other features load through their links, at the versions the product declares, unless `--with` names them. To test the pinned version, the feature must have no working copy at the workspace root.

The `PYTHONPATH` of a run holds one copy of each feature, the copy the app under test loads, so a test that imports another feature's models gets the code the app runs.

1. The copy whose tests run.
2. The working copies `--with` names.
3. Every other feature the product declares for `SPLENT_ENV`, through the product's link, so at the version it pins, or from the working copy of an editable one.

No other version from the cache and no working copy the product does not declare. When the product has no link to the version it declares but links another one, that one is used, as the framework's loader falls back to it. pytest imports `conftest.py`, and every feature it names, before the app exists, so with every cached version on the path an old release could be imported ahead of the one the product pins, and the app would then fail on a module only the pinned release has.

### Testing two features together
{: #testing-two-features-together }

A test that crosses into another feature, such as profile's tests creating accounts through auth, runs against the version of auth the product pins. When you change both features together, name the other one with `--with`, once per feature.

```bash
splent feature:test profile --with auth --with mail
```

Each one loads from its working copy at the workspace root, and the command says so.

```
  Loading splent_feature_auth from its working copy in splent_feature_auth/ instead of v1.20.0, the version my_first_app pins.
```

`SPLENT_FEATURE_SOURCES` then lists them after the feature under test, `splent_feature_profile=<copy>,splent_feature_auth=<copy>,...`. A feature the product does not declare is refused, since the app would never load it, and so is one without a working copy at the workspace root.

```
❌ --with auth, but splent_feature_auth has no working copy at the workspace root.
   Run 'splent feature:unlock auth' to make one.
```

### Safety checks

| Check | Refuses when |
|-------|--------------|
| **Production** | `SPLENT_ENV=prod` is in the product's `docker/.env` (read as a `.env` file, so quotes, `export` and any letter case count), in the running web container, or in the command's own environment inside that container |
| **TESTING** | `TESTING` is not `True` in the Flask configuration |
| **Test database** | The database name in `SQLALCHEMY_DATABASE_URI` lacks `test`, or is the development database (`MARIADB_DATABASE`). User, password and host are not checked |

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
- **A feature not on disk** is skipped with a warning.
- **A failing suite** makes the command exit 1, for CI.

## Requirements

The tests run where the product runs. From the CLI container, `feature:test` runs itself again inside the product's web container with `docker exec`, and exits with that run's exit code. If the container is not running, it stops.

```
  my_first_app_web is not running, so the tests would run against the CLI's own
  environment, where the features' dependencies are not installed.

  Start the product first:
    splent product:up --dev
```

- The product up in development mode. Its image installs `splent_framework[dev]`, which brings pytest.
- The run in the container lasts as long as the command. Stopping the CLI, with Ctrl-C or by stopping a [`product:release`](/cli/product/release) during its tests, stops the tests too.
- A product runs one test run at a time, since every run uses the same test database. A second run says `Another test run is using this product's test database. Waiting for it to finish...` and waits.
