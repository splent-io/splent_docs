---
layout: default
title: Fixtures
parent: Feature testing
grand_parent: Foundations
permalink: /foundations/feature-testing/fixtures
nav_order: 2
---

# Fixtures
{: .no_toc }

The framework's fixtures create the app and reset the database. A feature adds its own on top, for its test data.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Framework fixtures

`splent_framework.fixtures.fixtures` provides them. Import them in your `conftest.py`.

```python
from splent_framework.fixtures.fixtures import *  # noqa: F401,F403
```

They share a `_reset_db()` helper that, with foreign key checks off, drops every table of the test database, then creates the app's. The test database is shared by the product's tests and by the [neutral app](/cli/feature/test#the-neutral-app) of a feature, which loads only a few features, so a table only the product knows would otherwise keep the rows its last test left, pointing at ids the reset hands out again. `splent_migrations` stays. Before framework 1.23 only the app's own tables were reset.

### `test_app` (session scope)

Creates the Flask app once and initialises the schema.

```python
@pytest.fixture(scope="session")
def test_app():
    app = get_create_app_in_testing_mode()
    with app.app_context():
        _reset_db()
    yield app
```

Use it when a data fixture needs the app, or a test needs its config.

The app is the product's, built with its testing configuration, and it keeps its files in a temporary store of the test process, removed when the process ends, never where the product keeps them:

| What | In the test app |
|------|-----------------|
| `PROTECTED_UPLOADS_DIR` | `<store>/protected_uploads`, whatever the product's `.env` or the container's environment says. The app's config for it is left empty, as in development, so the environment decides when a file is written |
| `UPLOADS_DIR` | `<store>/uploads`, where uploads wait (auth's `temp/<user id>`) |
| The instance folder | `<store>/instance`, where protected uploads go when `PROTECTED_UPLOADS_DIR` is empty |
| The static folder | `<store>/static`, whose entries link to the product's, but for `uploads`, which is empty |

Before framework 1.23 the test app kept the product's: a test that removed a dataset sent the development app's files of the same id to the trash, since the test database repeats the ids. The store is a default. A test that wants a folder of its own sets the variable (`monkeypatch.setenv("PROTECTED_UPLOADS_DIR", str(tmp_path))`), per test against the session's app, or before it builds an app, and that folder wins: one set before the app is built, to a value neither the process started with nor the product's `.env` gave, is kept, and the app's config says it.

### `test_client` (function scope)

A Flask test client with a **clean database for every test**.

```python
@pytest.fixture(scope="function")
def test_client(test_app):
    with test_app.app_context():
        _reset_db()
    with test_app.test_client() as client:
        yield client
```

Use it for most tests.

### `test_client_module` (module scope)

The same, scoped to the file, so its tests share the database. Use it when tests form a sequence (create, update, delete).

{: .warning }
> Module-scoped tests are order-dependent. Default to function scope.

### `clean_database` (function scope)

Resets the database inside a test. Combine it with `test_client_module` to reset only where you choose.

---

## Custom fixtures

Add the feature's fixtures after the framework import.

```python
# splent_feature_auth/tests/conftest.py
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
    test_client.post("/login", data={"email": "user1@example.com", "password": "1234"}, follow_redirects=True)
    return test_client
```

### Why `db.session.expunge()`

It detaches the object from the session, so a test can use it without `DetachedInstanceError`. Expunge every object a fixture returns.

### Composing fixtures

```
test_app (session)
  └─ test_client (function) ─── resets DB
       └─ auth_test_user (function) ─── creates user
            └─ logged_in_client (function) ─── logs in
            └─ sample_note (function) ─── creates note
```

pytest resolves the chain.

### Cross-feature data

Import the models of features this one depends on.

```python
from splent_io.splent_feature_auth.models import User
```

It works because `feature:test` puts on `PYTHONPATH` every feature the product declares, at the version it pins (see [Which copy is tested](/cli/feature/test#which-copy-is-tested)). A feature the product does not declare cannot be imported.

---

## Scope rules

| Scope | Resets DB? | Shared across | Use for |
|-------|-----------|---------------|---------|
| `function` | Per test | Nothing | Independent tests (default) |
| `module` | Per file | Tests in same file | Sequential flows |
| `session` | Once | All tests | App creation only |

1. Default to function scope.
2. Use module scope only for sequential flows.
3. Never create data at session scope.
4. Match the fixture's scope to the client's.

---

## See also

- [Test levels](/foundations/feature-testing/levels). Where to use each fixture type
- [Test environment](/foundations/feature-testing/environment). How the test DB is configured
