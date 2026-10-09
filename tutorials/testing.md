---
layout: default
title: "4. Testing"
parent: Tutorials
nav_order: 4
permalink: /tutorials/testing
---

# Testing
{: .no_toc }

Write unit, integration, and functional tests for `splent_feature_notes` using {% include splent.html %}'s layered test structure.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Prerequisites

You completed [Tutorial 3](/tutorials/create-feature) and have `splent_feature_notes` working in `my_first_app`.

---

## Test structure recap

Every feature has a layered test directory.

```
tests/
├── conftest.py           # Shared fixtures
├── unit/                 # Mocked dependencies, no DB, no HTTP
│   └── test_services.py
├── integration/          # Real test DB, repositories, services
│   └── test_repositories.py
├── functional/           # Flask test_client, full HTTP cycles
│   └── test_routes.py
├── e2e/                  # Selenium (requires running server)
│   └── test_browser.py
└── load/                 # Locust load tests (feature:test --load)
    └── locustfile.py
```

---

## Step 1. Set up fixtures

Edit `splent_feature_notes/src/splent_io/splent_feature_notes/tests/conftest.py`.

```python
from splent_framework.fixtures.fixtures import *  # noqa: F401,F403
import pytest
from splent_io.splent_feature_auth.models import User
from splent_io.splent_feature_notes.models import Notes
from splent_framework.db import db


@pytest.fixture(scope="function")
def auth_test_user(test_client, test_app):
    with test_app.app_context():
        user = User(email="notes_user@example.com", active=True)
        user.set_password("1234")
        db.session.add(user)
        db.session.commit()
        db.session.refresh(user)
        return user


@pytest.fixture(scope="function")
def logged_in_client(test_client, auth_test_user):
    test_client.post(
        "/login",
        data={"email": "notes_user@example.com", "password": "1234"},
        follow_redirects=True,
    )
    return test_client


@pytest.fixture(scope="function")
def sample_note(test_client, test_app, auth_test_user):
    with test_app.app_context():
        note = Notes(
            user_id=auth_test_user.id,
            title="Test Note",
            content="This is a test note.",
        )
        db.session.add(note)
        db.session.commit()
        db.session.refresh(note)
        return note
```
{: .e2e-file data-path="splent_feature_notes/src/splent_io/splent_feature_notes/tests/conftest.py"}

The `from splent_framework.fixtures.fixtures import *` line imports shared fixtures provided by the framework, namely `test_app` (a configured Flask app with a test database) and `test_client` (a Flask test client). Every feature test file inherits these through `conftest.py`.

---

## Step 2. Write unit tests

Edit `splent_feature_notes/src/splent_io/splent_feature_notes/tests/unit/test_services.py`.

```python
from unittest.mock import MagicMock
from splent_io.splent_feature_notes.services import NotesService


def test_create_note():
    repo = MagicMock()
    repo.create.return_value = MagicMock(id=1, title="My Note", user_id=1)

    service = NotesService()
    service.repository = repo

    result = service.create(user_id=1, title="My Note", content="Hello")

    repo.create.assert_called_once_with(user_id=1, title="My Note", content="Hello")
    assert result.title == "My Note"


def test_get_by_user():
    mock_note_1 = MagicMock(id=1, title="Note A", user_id=5)
    mock_note_2 = MagicMock(id=2, title="Note B", user_id=5)

    repo = MagicMock()
    repo.get_by_column.return_value = [mock_note_1, mock_note_2]

    service = NotesService()
    service.repository = repo

    results = service.get_by_user(5)

    repo.get_by_column.assert_called_once_with("user_id", 5)
    assert len(results) == 2


def test_delete_note():
    repo = MagicMock()
    repo.delete.return_value = True

    service = NotesService()
    service.repository = repo

    result = service.delete(1)

    repo.delete.assert_called_once_with(1)
    assert result is True
```
{: .e2e-file data-path="splent_feature_notes/src/splent_io/splent_feature_notes/tests/unit/test_services.py"}

Unit tests mock the repository entirely. No database, no Flask app, no HTTP. They run in milliseconds.

---

## Step 3. Write integration tests

Edit `splent_feature_notes/src/splent_io/splent_feature_notes/tests/integration/test_repositories.py`.

```python
from splent_io.splent_feature_notes.repositories import NotesRepository


def test_create_note(test_app, auth_test_user):
    with test_app.app_context():
        repo = NotesRepository()
        note = repo.create(
            user_id=auth_test_user.id,
            title="Integration Note",
            content="Created in test DB",
        )

        assert note.id is not None
        assert note.title == "Integration Note"
        assert note.user_id == auth_test_user.id


def test_get_by_column(test_app, auth_test_user):
    with test_app.app_context():
        repo = NotesRepository()
        repo.create(user_id=auth_test_user.id, title="Note 1", content="First")
        repo.create(user_id=auth_test_user.id, title="Note 2", content="Second")

        notes = repo.get_by_column("user_id", auth_test_user.id)

        assert len(notes) == 2
        assert all(n.user_id == auth_test_user.id for n in notes)


def test_delete_note(test_app, auth_test_user):
    with test_app.app_context():
        repo = NotesRepository()
        note = repo.create(
            user_id=auth_test_user.id,
            title="To Delete",
            content="Will be removed",
        )
        note_id = note.id

        result = repo.delete(note_id)

        assert result is True
        assert repo.get_by_id(note_id) is None
```
{: .e2e-file data-path="splent_feature_notes/src/splent_io/splent_feature_notes/tests/integration/test_repositories.py"}

Integration tests use the real test database. The `test_app` fixture builds the app once per session. The `test_client` fixture, which `auth_test_user` depends on, drops and recreates every table before each test, so every test starts from an empty database. There is no transaction rollback. Whatever a test writes stays until the next test resets the tables.

---

## Step 4. Write functional tests

Edit `splent_feature_notes/src/splent_io/splent_feature_notes/tests/functional/test_routes.py`.

```python
def test_notes_index_requires_login(test_client):
    response = test_client.get("/notes/")
    assert response.status_code == 302
    assert "/login" in response.headers["Location"]


def test_notes_index_authenticated(logged_in_client):
    response = logged_in_client.get("/notes/")
    assert response.status_code == 200
    assert b"My Notes" in response.data


def test_create_note(logged_in_client):
    response = logged_in_client.post(
        "/notes/create",
        data={"title": "Functional Test Note", "content": "Created via test client"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Functional Test Note" in response.data


def test_create_note_missing_title(logged_in_client):
    response = logged_in_client.post(
        "/notes/create",
        data={"title": "", "content": "No title provided"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Title is required." in response.data


def test_delete_note(logged_in_client, sample_note):
    response = logged_in_client.post(
        f"/notes/{sample_note.id}/delete",
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Note deleted." in response.data
    assert b"Test Note" not in response.data
```
{: .e2e-file data-path="splent_feature_notes/src/splent_io/splent_feature_notes/tests/functional/test_routes.py"}

Functional tests use Flask's test client to make real HTTP requests against the full application stack. Routes, templates, services, and the database are all exercised.

---

## Step 5. Run the tests

Run each level independently.

```bash
splent feature:test notes --unit
```
{: .e2e-cli data-e2e="t4-unit"}

```bash
splent feature:test notes --integration
```
{: .e2e-cli data-e2e="t4-integration"}

```bash
splent feature:test notes --functional
```
{: .e2e-cli data-e2e="t4-functional"}

Or run all three levels at once (the default).

```bash
splent feature:test notes
```
{: .e2e-cli data-e2e="t4-all"}

Each level runs as its own pytest session, and a summary closes the run.

```
🧪 Running tests for notes [unit, integration, functional]...

  ▶  splent_feature_notes
     unit
...
splent_io/splent_feature_notes/tests/unit/test_services.py ...           [100%]
...
     integration
...
splent_io/splent_feature_notes/tests/integration/test_repositories.py .. [ 66%]
.                                                                        [100%]
...
     functional
...
splent_io/splent_feature_notes/tests/functional/test_routes.py .....     [100%]

============================== 5 passed in 3.85s ===============================

✅ Test runs (feature × level): 3 passed.
```
{: .e2e-expect}

Add `-v` for verbose output showing each test name and result.

```bash
splent feature:test notes -v
```
{: .e2e-cli data-e2e="t4-verbose"}

Use `-k` to filter by test name.

```bash
splent feature:test notes -k test_create_note
```
{: .e2e-cli data-e2e="t4-filter"}

---

## Step 6. Check dependency consistency

```bash
splent product:validate
```
{: .e2e-cli data-e2e="t4-validate"}

```
  Validating my_first_app...

  1. Configuration  (UVL — splent product:validate --only config)
     ✅ Feature selection is satisfiable (10 features)

  2. Compatibility  (contracts — splent product:validate --only compat)
     ✅ No collisions detected
     ℹ️  5 informational note(s)

  3. Dependencies  (imports — splent product:validate --only deps)
     ✅ All imports respect UVL constraints (8 checks)

  ✅ Product is valid.
```
{: .e2e-expect}

The third check verifies that the Python imports in `splent_feature_notes` are consistent with the UVL constraints. Since notes imports `User` from auth, and the UVL declares `notes => auth`, the check passes. If you imported from a feature without declaring the dependency in the UVL, this command would flag it.

---

## Step 7. Batch test the product

With the product selected, run tests across all features at once.

```bash
splent product:test --unit
```
{: .e2e-cli data-e2e="t4-product-test"}

This runs the unit tests of every feature in the product that has some (auth, profile, session_redis, settings, theme and notes; public and redis ship none) in a single pass.

```
...
  ▶  splent_feature_notes
     unit
...
splent_io/splent_feature_notes/tests/unit/test_services.py ...           [100%]

============================== 3 passed in 0.03s ===============================

✅ Test runs (feature × level): 6 passed.

✅ All 1 product(s) passed.
```
{: .e2e-expect}

---

## What you learned

| Concept | Summary |
|---------|---------|
| **Unit tests** | Mock the repository, test service logic in isolation, no DB needed |
| **Integration tests** | Use the real test database, verify repository queries work |
| **Functional tests** | Use Flask's test client, verify routes return correct responses |
| **Fixtures** | `test_app` and `test_client` from the framework, custom fixtures in `conftest.py` |
| **feature:test** | Run tests by feature and level (`--unit`, `--integration`, `--functional`) |
| **product:validate** | Verify Python imports match UVL dependency declarations |
| **product:test** | Batch-run tests across all features in a product |

---

## Next

Continue with Tutorial 5, [Release and deploy](/tutorials/release-deploy), to rehearse the release of your feature and deploy a production build.
