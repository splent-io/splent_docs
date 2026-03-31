---
layout: default
title: Feature testing
parent: Foundations
permalink: /foundations/feature-testing
nav_order: 4
---

# Feature testing
{: .no_toc }

Every feature ships its own test suite organized in layers — unit, integration, functional, e2e, and load. The framework provides fixtures, helpers, and conventions so that setting up the test environment, creating test data, and choosing the right scope is consistent across all features.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Test environment

When tests run, the framework loads the active product's Flask app in **testing mode**. This is handled automatically by the `test_app` fixture.

### How it works

1. `SPLENT_APP` env var identifies the active product (e.g., `sample_splent_app`)
2. `app_loader.get_create_app_in_testing_mode()` imports that product and calls `create_app("testing")`
3. Flask picks up `TestingConfig`, which sets:

```python
class TestingConfig(Config):
    TESTING = True
    WTF_CSRF_ENABLED = False

    def __init__(self):
        super().__init__()
        self.SQLALCHEMY_DATABASE_URI = _build_db_uri(
            "MARIADB_TEST_DATABASE", "default_test_db"
        )
```

The test database URI is built from environment variables:

| Variable | Default | Purpose |
|----------|---------|---------|
| `MARIADB_USER` | `default_user` | Database username |
| `MARIADB_PASSWORD` | `default_password` | Database password |
| `MARIADB_HOSTNAME` | `localhost` | Database host |
| `MARIADB_TEST_DATABASE` | `default_test_db` | Test database name |

{: .important }
> Tests always run inside the CLI container where these variables are set. The test database is separate from the development database — `feature:test` validates that `SQLALCHEMY_DATABASE_URI` contains `test` before running.

---

## Framework fixtures

The framework provides four fixtures in `splent_framework.fixtures.fixtures`. Every feature inherits them through its `conftest.py`.

All fixtures share a common `_reset_db()` helper that drops and recreates all tables. It disables MariaDB's foreign key checks during the drop so that tables with cross-feature FK references (e.g., `user_profile.user_id → user.id`) can be dropped in any order:

```python
def _reset_db():
    db.session.remove()
    with db.engine.connect() as conn:
        conn.execute(text("SET FOREIGN_KEY_CHECKS=0"))
        db.metadata.drop_all(bind=conn)
        conn.execute(text("SET FOREIGN_KEY_CHECKS=1"))
        db.metadata.create_all(bind=conn)
        conn.commit()
```

### `test_app` — session scope

Creates the Flask app once per test session and initializes the database schema.

```python
@pytest.fixture(scope="session")
def test_app():
    app = get_create_app_in_testing_mode()
    with app.app_context():
        _reset_db()
    yield app
```

**Use when:** you need direct access to the Flask app object — reading `app.config`, pushing an app context manually, or creating data fixtures.

**Scope:** session — the app is created once and shared across all tests.

### `test_client` — function scope

Provides a Flask test client with **full database isolation per test**. All tables are dropped and recreated before the test runs.

```python
@pytest.fixture(scope="function")
def test_client(test_app):
    with test_app.app_context():
        _reset_db()
    with test_app.test_client() as client:
        yield client
```

**Use when:** you want every test function to start with a clean database. This is the default for most tests.

### `test_client_module` — module scope

Same as `test_client` but scoped to the **module**. The database is reset once at the start of the module, not between individual tests. Tests within the module share database state.

```python
@pytest.fixture(scope="module")
def test_client_module(test_app):
    with test_app.app_context():
        _reset_db()
        with test_app.test_client() as client:
            yield client
```

**Use when:** tests in the same file form a sequence that builds on shared state (e.g., create a record in one test, update it in the next, delete it in the last). Resetting the DB between each test would break the intended flow.

{: .warning }
> Module-scoped tests are **order-dependent** — if one test fails, subsequent tests may also fail. Use function scope by default and only switch to module scope when you have a clear reason.

### `clean_database` — function scope

Manually resets the database within a test. Does not provide a client — combine it with `test_client_module` when you need a selective reset inside a module-scoped session.

```python
@pytest.fixture(scope="function")
def clean_database(test_app):
    with test_app.app_context():
        _reset_db()
        yield
```

**Use when:** most tests in a module share state, but one specific test must start with an empty database.

### When to use each fixture

| Fixture | Scope | DB reset | Best for |
|---------|-------|----------|----------|
| `test_client` | function | Before + after every test | Most tests (default choice) |
| `test_client_module` | module | Once at start + end of file | Sequential flows, performance-sensitive suites |
| `clean_database` | function | On demand | Selective reset within a module-scoped session |
| `test_app` | session | Once at start | Data fixtures that need app context but not a client |

---

## Setting up conftest.py

Every feature's `conftest.py` starts by importing the framework fixtures:

```python
# tests/conftest.py
from splent_framework.fixtures.fixtures import *  # noqa: F401,F403
```

This single line gives you access to `test_app`, `test_client`, `test_client_module`, and `clean_database` in all test files under `tests/`.

### Adding feature-specific fixtures

After the framework import, add your own fixtures. These are available to all test levels (unit, integration, functional) within the feature.

Here is the `conftest.py` from `splent_feature_auth` — it defines three fixtures for test users:

```python
from splent_framework.fixtures.fixtures import *  # noqa: F401,F403
import pytest
from splent_io.splent_feature_auth.models import User
from splent_framework.db import db


@pytest.fixture(scope="function")
def auth_test_user(test_app):
    with test_app.app_context():
        user = User(email="user1@example.com", active=True)
        user.set_password("1234")
        db.session.add(user)
        db.session.commit()
        db.session.expunge(user)
        return user


@pytest.fixture(scope="function")
def logged_in_client(test_client, auth_test_user):
    test_client.post(
        "/login",
        data={"email": "user1@example.com", "password": "1234"},
        follow_redirects=True,
    )
    return test_client


@pytest.fixture(scope="function")
def inactive_user(test_app):
    with test_app.app_context():
        user = User(email="inactive@example.com", active=False)
        user.set_password("1234")
        db.session.add(user)
        db.session.commit()
        return user
```

---

## Creating test users and data

### Basic pattern

To create test data, use a function-scoped fixture that receives `test_app` (for data-only) or `test_client` (if the test also needs HTTP):

```python
@pytest.fixture(scope="function")
def sample_user(test_app):
    with test_app.app_context():
        user = User(email="test@example.com", active=True)
        user.set_password("secret")
        db.session.add(user)
        db.session.commit()
        db.session.expunge(user)
        return user
```

### Why `db.session.expunge()`

When a fixture creates a database object and returns it, that object is bound to the SQLAlchemy session. If the session is later closed or rolled back (which happens between fixture scopes), accessing the object raises a `DetachedInstanceError`.

Calling `db.session.expunge(user)` detaches the object from the session, so it can be safely passed to test functions and used to read attributes like `user.id` or `user.email` without being tied to the session lifecycle.

**Rule of thumb:** always expunge objects that you `return` from a fixture. Objects created inside `yield` blocks (where the session stays open) don't need it.

### Composing fixtures

Fixtures can depend on other fixtures. This is how you build layered test setups:

```python
@pytest.fixture(scope="function")
def auth_test_user(test_app):
    """Creates an active user in the test database."""
    with test_app.app_context():
        user = User(email="user1@example.com", active=True)
        user.set_password("1234")
        db.session.add(user)
        db.session.commit()
        db.session.expunge(user)
        return user


@pytest.fixture(scope="function")
def logged_in_client(test_client, auth_test_user):
    """Returns a test client with the user already logged in."""
    test_client.post(
        "/login",
        data={"email": "user1@example.com", "password": "1234"},
        follow_redirects=True,
    )
    return test_client


@pytest.fixture(scope="function")
def sample_note(test_app, auth_test_user):
    """Creates a note owned by the auth_test_user."""
    with test_app.app_context():
        note = Note(
            user_id=auth_test_user.id,
            title="Test Note",
            content="This is a test note.",
        )
        db.session.add(note)
        db.session.commit()
        db.session.expunge(note)
        return note
```

The dependency chain is:

```
test_app (session)
  └─ test_client (function) ─── resets DB
       └─ auth_test_user (function) ─── creates user
            └─ logged_in_client (function) ─── logs in
            └─ sample_note (function) ─── creates note
```

pytest resolves this automatically — when a test requests `logged_in_client`, it gets a fresh database, a test user, and a client with an active session.

### Cross-feature data

Features that depend on other features (e.g., `profile` depends on `auth`) often need to create data from the upstream feature. Import the upstream model directly:

```python
# splent_feature_profile/tests/functional/test_routes.py
from splent_io.splent_feature_auth.models import User
from splent_io.splent_feature_profile.models import UserProfile

@pytest.fixture(scope="function")
def test_client(test_client):
    with test_client.application.app_context():
        user = User(email="user@example.com", password="test1234")
        db.session.add(user)
        db.session.commit()

        profile = UserProfile(user_id=user.id, name="Name", surname="Surname")
        db.session.add(profile)
        db.session.commit()

    yield test_client
```

This works because `feature:test` sets `PYTHONPATH` to include the `src/` directory of **all** features in the product — both workspace root and cache.

{: .note }
> You can override framework fixtures by redefining them with the same name. In the example above, the local `test_client` fixture wraps the framework's `test_client` and adds seed data. pytest uses the most local definition.

---

## Test helpers

The framework provides helper functions for common test operations.

### Auth helpers

**Module:** `splent_framework.helpers.test_helpers_auth`

```python
from splent_framework.helpers.test_helpers_auth import login, logout

def test_protected_route(test_client):
    # Create user first...
    login(test_client, "user@example.com", "secret")
    response = test_client.get("/profile/edit")
    assert response.status_code == 200
    logout(test_client)
```

| Function | Parameters | Description |
|----------|-----------|-------------|
| `login(test_client, email, password)` | test client, credentials | POST to `/login`, follows redirects, returns response |
| `logout(test_client)` | test client | GET to `/logout`, follows redirects, returns response |

Use `login`/`logout` when you need fine-grained control over authentication within a test. For tests where the user is always logged in, prefer the `logged_in_client` fixture pattern instead.

---

## Writing tests at each level

### Unit tests

Mock all external dependencies. No database, no Flask app, no HTTP. These are the fastest tests.

```python
# tests/unit/test_services.py
from unittest.mock import MagicMock, patch
from splent_io.splent_feature_auth.services import AuthenticationService


@patch("splent_io.splent_feature_auth.services.login_user")
def test_authenticate_valid_user(mock_login_user):
    mock_user = MagicMock()
    mock_user.check_password.return_value = True

    repo = MagicMock()
    repo.get_by_email.return_value = mock_user

    service = AuthenticationService(user_repository=repo)
    result = service.login("user@example.com", "1234")

    assert result is True
    mock_login_user.assert_called_once_with(mock_user, remember=True)
```

**Key points:**
- No fixtures needed — no `test_app`, no `test_client`
- Mock repositories with `MagicMock()`
- Patch external calls (`login_user`, signal sends, etc.)
- Test service logic in isolation

### Integration tests

Use the real test database. Verify that repositories, queries, and model relationships work correctly.

```python
# tests/integration/test_repositories.py
from splent_framework.db import db
from splent_io.splent_feature_auth.models import User
from splent_io.splent_feature_profile.models import UserProfile
from splent_io.splent_feature_profile.services import UserProfileService


def test_create_and_retrieve_profile(test_client):
    with test_client.application.app_context():
        user = User(email="integration@test.com", active=True)
        user.set_password("pass123")
        db.session.add(user)
        db.session.commit()

        profile = UserProfile(user_id=user.id, name="Test", surname="User")
        db.session.add(profile)
        db.session.commit()

        service = UserProfileService()
        found = service.get_by_user_id(user.id)

        assert found is not None
        assert found.name == "Test"
        assert found.user_id == user.id
```

**Key points:**
- Use `test_client` fixture (provides clean DB per test)
- Wrap DB operations in `with test_client.application.app_context():`
- Create test data inline or via fixtures
- Test real queries, relationships, constraints

### Functional tests

Exercise HTTP endpoints through Flask's test client. The full stack is active — routes, templates, services, and the database.

```python
# tests/functional/test_routes.py
def test_login_success(test_client, auth_test_user):
    response = test_client.post(
        "/login",
        data={"email": "user1@example.com", "password": "1234"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Invalid credentials" not in response.data


def test_notes_requires_login(test_client):
    response = test_client.get("/notes")
    assert response.status_code == 302
    assert "login" in response.headers.get("Location", "").lower()
```

**Key points:**
- Use `test_client` for unauthenticated tests
- Use `logged_in_client` (or `login()` helper) for authenticated tests
- Assert on status codes, response data, redirects, rendered HTML

### E2E tests

Drive a real browser via Selenium. These are slow and require a running server.

```python
# tests/e2e/test_browser.py
import pytest
from splent_framework.environment.host import get_host_for_selenium_testing
from splent_framework.selenium.common import initialize_driver, close_driver


@pytest.fixture()
def browser():
    driver = initialize_driver()
    yield driver
    close_driver(driver)


def test_index_page_loads(browser):
    host = get_host_for_selenium_testing()
    browser.get(f"{host}/notes")
    assert "notes" in browser.page_source.lower()
```

**Key points:**
- Define a `browser` fixture that manages the Selenium driver lifecycle
- Use `get_host_for_selenium_testing()` to get the server URL
- Run with `splent feature:test --e2e` (requires running server)

---

## Extending the test client per file

Sometimes a single test file needs specific seed data that doesn't belong in the feature-level `conftest.py`. You can override or wrap `test_client` locally:

```python
# tests/functional/test_admin_flow.py
import pytest
from splent_framework.db import db
from splent_io.splent_feature_auth.models import User

@pytest.fixture(scope="function")
def test_client(test_client):
    """Seed an admin user for this test file only."""
    with test_client.application.app_context():
        admin = User(email="admin@example.com", active=True)
        admin.set_password("admin1234")
        db.session.add(admin)
        db.session.commit()
    yield test_client
```

Every test in this file gets a database pre-populated with the admin user. Other test files are not affected.

---

## Fixture scope rules

| Scope | Resets DB? | Shared across | Use for |
|-------|-----------|---------------|---------|
| `function` | Yes, per test | Nothing | Independent tests (default) |
| `module` | Yes, per file | Tests in same file | Sequential flows |
| `session` | Yes, once | All tests | App creation only |

**Golden rules:**

1. **Default to function scope.** Each test gets a clean slate. No surprises.
2. **Use module scope only for sequential flows** where tests intentionally share state (create -> update -> delete).
3. **Never create data fixtures at session scope.** The session-scoped `test_app` creates the schema, not the data. Data fixtures must be function or module scoped so they reset between tests (or test files).
4. **Match the fixture scope to the client scope.** A function-scoped data fixture paired with a module-scoped client works, but a module-scoped data fixture with a function-scoped client does not — the data will be dropped when the client resets the DB.

---

## Running tests

```bash
splent feature:test                          # All features, default levels (unit+integration+functional)
splent feature:test auth                     # Single feature
splent feature:test auth --unit              # Single level
splent feature:test auth --unit -v           # Verbose output
splent feature:test -k test_login            # Keyword filter across all features
splent feature:test --e2e                    # E2E only (requires running server)
splent feature:test --load                   # Load only (requires running server)
```

By default (no flags), `feature:test` runs **unit + integration + functional**. E2E and load tests require explicit flags since they need external services.

---

## See also

- [Feature anatomy](/foundations/feature-anatomy) — full directory structure including `tests/`
- [`feature:test`](/cli/feature/test) — CLI command reference
- [Tutorial: Testing](/tutorials/testing) — step-by-step walkthrough writing tests for a feature
- [Testing the framework](/contributing/testing-the-framework) — framework-level fixtures and helpers reference
- [Selenium](/cli/testing/selenium) — E2E testing setup
- [Locust](/cli/testing/locust) — load testing setup
- [Coverage](/cli/testing/coverage) — test coverage reporting
