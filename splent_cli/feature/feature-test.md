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

Run the test suite for one or all features of the active product, with granular level selection.

---

## Usage

```
splent feature:test [<feature_name>] [--unit] [--integration] [--functional] [--e2e] [--load] [-k KEYWORD] [-v]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | Optional. Run tests only for this feature. Accepts the short name (`auth`), the full name (`splent_feature_auth`), or the ref as the product declares it (`splent-io/splent_feature_auth@v1.12.0`). A namespace or version you give must match the declaration, or the command stops (for example `my_app declares splent_feature_auth pinned at v1.12.0, not v1.0.0.`). If omitted, all declared features are tested. |
| `--unit` | Run only unit tests. |
| `--integration` | Run only integration tests. |
| `--functional` | Run only functional tests. |
| `--e2e` | Run only end-to-end (Selenium) tests. |
| `--load` | Run only `test_*.py` files under `tests/load`. The scaffolded `locustfile.py` is not a pytest file; run it with `splent locust <feature>`. |
| `-k KEYWORD` | Only run tests whose name matches this keyword (passed to pytest). |
| `-v` | Verbose pytest output. |

When no level flags are given, the default is `--unit --integration --functional`.

---

## Examples

Test all features (default levels).

```
splent feature:test
```

Test a single feature.

```
splent feature:test auth
```

Only unit tests (fastest, no DB, no HTTP).

```
splent feature:test --unit
```

Only integration tests for a specific feature.

```
splent feature:test profile --integration -v
```

Keyword filter across all features.

```
splent feature:test -k test_login
```

### Example output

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

The summary counts pytest runs, one per feature and level; the test counts are pytest's own lines above it.

A feature the product does not declare is refused before anything runs.

```
❌ Feature 'splent_feature_careers' is not declared in my_app.
   The app loads only the features its pyproject.toml declares.
   Declare it first, for example with
     splent feature:add <namespace>/splent_feature_careers
```

---

## Test structure

Each feature follows a layered test structure.

```
tests/
├── conftest.py           # Shared fixtures (imports from splent_framework.fixtures)
├── unit/                 # Mocked dependencies, no DB, no HTTP — fast
│   └── test_services.py
├── integration/          # Real test DB, repositories, services
│   └── test_repositories.py
├── functional/           # Flask test_client, full HTTP request/response cycles
│   └── test_routes.py
├── e2e/                  # Selenium browser automation (real server required)
│   └── test_browser.py
└── load/                 # Locust performance tests
    └── locustfile.py
```

| Level | What it tests | Dependencies | Speed |
|-------|--------------|--------------|-------|
| **unit** | Services, helpers in isolation | Mocks only | ~0.1s |
| **integration** | Repositories, DB queries, relationships | Test database | ~1s |
| **functional** | HTTP endpoints, redirects, rendered HTML | Flask test client + DB | ~1s |
| **e2e** | Full browser flows | Running server + Selenium | ~10s |
| **load** | Performance under concurrent users | Running server + Locust | varies |

### Writing tests at each level

**Unit tests** should mock all external dependencies.

```python
from unittest.mock import MagicMock
from splent_io.splent_feature_auth.services import AuthenticationService

def test_login_calls_repository():
    repo = MagicMock()
    repo.get_by_email.return_value = MagicMock(check_password=MagicMock(return_value=True))
    service = AuthenticationService(user_repository=repo)
    assert service.login("user@test.com", "pass") is True
```

**Integration tests** use the real database via `test_client` fixture.

```python
from splent_framework.db import db
from splent_io.splent_feature_auth.models import User

def test_create_user(test_client):
    with test_client.application.app_context():
        user = User(email="test@test.com", active=True)
        db.session.add(user)
        db.session.commit()
        assert user.id is not None
```

**Functional tests** exercise HTTP endpoints.

```python
def test_login_page_renders(test_client):
    response = test_client.get("/login")
    assert response.status_code == 200
    assert b"Login" in response.data
```

---

## Which copy is tested

The tests of a feature come from the first copy found in this order.

1. The working copy at the workspace root, `<workspace>/<feature>/`.
2. The product's link under `features/`.
3. The cache, `.splent_cache/features/`.

So when you are editing a feature, its working copy is tested, even when the product pins a released version. The command then says so before running.

```
  my_first_app pins splent_feature_auth at v1.18.0. This run tests the working copy in splent_feature_auth/ instead.
```

The app the tests build loads that same copy. For each feature it runs, `feature:test` sets `SPLENT_FEATURE_SOURCES=<feature>=<copy>` in the environment of pytest, and the framework (1.18.0 or later) [loads the feature from that directory](/framework/feature-loading#feature-sources) instead of through the product's link. Before, the tests came from the working copy while the app imported the pinned snapshot through the link, so a fix looked broken until it was released, unless a test happened to import the feature before the app was built. The other features of the product still load through their links, at the versions it declares.

To test the version the product pins, the feature must have no working copy at the workspace root.

---

## Cross-feature imports

The `PYTHONPATH` for every pytest session includes the `src/` directory of **all** features (workspace root + cache), not just the one being tested. This means a feature whose tests import models from another feature (e.g. `splent_feature_profile` importing `splent_feature_auth.models`) will resolve correctly.

---

## Requirements

Tests run **where the product runs**. From the CLI container, `feature:test` re-runs itself inside the product's web container (`<product>_web`) with `docker exec`, passing the same arguments, and exits with that run's exit code. A feature's tests import the feature and its dependencies, and those are installed in the product image, not in the CLI's. If the web container is not running, the command stops with this message.

```
  my_first_app_web is not running, so the tests would run against the CLI's own
  environment, where the features' dependencies are not installed.

  Start the product first:
    splent product:up --dev
```

The development image installs `splent_framework[dev]`, which brings pytest, so nothing else needs installing.

The run in the container lasts as long as the command that started it. Stopping the CLI, with Ctrl-C or by stopping a [`product:release`](/cli/product/release) halfway through its tests, stops the tests in the container too. Before, they went on against the product's test database, and the next run, started beside them, failed tests for no reason in the code.

A product's container runs one test run at a time, since every run uses the same test database. A run that finds another one going says so and waits for it.

```
  Another test run is using this product's test database. Waiting for it to finish...
```

Inside the container, the command first checks the feature argument (see above). Then it validates the testing environment before running.

1. **Production check**. `SPLENT_ENV=prod` is looked for in the product's `docker/.env` (read like any `.env` file, so quoted values and `export SPLENT_ENV=prod` count, in any letter case), in the running web container, or, when the command already runs inside that container, in its own environment. If it is found, the command refuses to run and exits with an error message suggesting to stop the production deployment first.
2. **TESTING flag**. `TESTING` must be `True` in the Flask app configuration.
3. **Test database**. The database name in `SQLALCHEMY_DATABASE_URI` must contain `test` and must not be the development database (`MARIADB_DATABASE`). The user, password and host are not looked at.

Error messages show the URI with the password masked (`mysql+pymysql://user:***@host:3306/name`). A non-test database stops the command with this message.

```
❌ Non-test database in use: <database>
   URI: <masked URI>

   Tests require a database with 'test' in its name, other than
   the development database (MARIADB_DATABASE).
   If a production deployment is running, stop it first:
     splent product:deploy --down
```

{: .warning }
Run this command from the CLI container (or inside the product's web container). The product must be up in development mode.

---

## Notes

- A selected level whose directory exists but has no `test_*.py` files is reported as `<level>  skipped, no test_*.py files` (for `load`, followed by `. Run the Locust file with splent locust <feature>`). A level with no directory is skipped quietly. When nothing ran at all, the command prints `⚠️  No tests ran. No test_*.py files at the selected levels.` and exits 0.
- Features not found on disk are skipped with a warning.
- Exit code `1` if any test suite fails, suitable for CI pipelines.
- `feature:create` scaffolds the full test directory structure automatically.
