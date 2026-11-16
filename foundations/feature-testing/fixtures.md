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

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Introduction

The framework's fixtures build the app and reset the database. Your feature adds its own on top, for its test data. Import the framework's in your `conftest.py`.

```python
# splent_feature_notes/tests/conftest.py
from splent_framework.fixtures.fixtures import *  # noqa: F401,F403
```

---

## Using the framework's fixtures
{: #framework-fixtures }

Importing them also makes password hashing cheap for the whole test process: werkzeug's `generate_password_hash` defaults to `pbkdf2:sha256:1`. A real hash is slow on purpose, about 0.2 s and 32 MB for each hash and each check, and every test that signs a user in paid it. A hash names its method, so `check_password_hash` still reads any other.

### `test_client` (function scope)
{: #test_client-function-scope }

A Flask test client with a clean database for every test. Use it for most tests.

```python
def test_the_index_loads(test_client):
    assert test_client.get("/notes/").status_code == 200
```

### `test_app` (session scope)
{: #test_app-session-scope }

The product's app, built once with its testing configuration. Use it when a data fixture needs the app, or a test needs its config.

The test app keeps its files in a temporary store, removed when the test process ends, never where the product keeps them. `PROTECTED_UPLOADS_DIR`, `UPLOADS_DIR`, the instance folder and the static `uploads` folder all point there. To give a test a folder of its own, set the variable.

```python
def test_a_private_file(test_client, monkeypatch, tmp_path):
    monkeypatch.setenv("PROTECTED_UPLOADS_DIR", str(tmp_path))
    ...
```

### The other fixtures
{: #test_client_module-module-scope }

- `test_client_module` shares one database across a file, for tests that form a sequence. They depend on their order, so default to function scope.
- `clean_database` resets the database inside a test, where you choose.
- `no_access_policies` runs a test with no access policies registered, to test your feature's own role gate.

The first reset in a test run drops every table of the test database and creates the app's, so no table keeps rows from another product's tests. `splent_migrations` stays. Later resets only empty the app's tables and restart their id counters, which is much faster. If the schema changed since the first reset (a migration test, another app sharing the database), the reset drops and creates the tables again. On a database other than MariaDB or MySQL every reset drops and creates them.

---

## Writing your own fixtures
{: #custom-fixtures }

```python
# splent_feature_notes/tests/conftest.py
from splent_framework.fixtures.fixtures import *  # noqa: F401,F403
import pytest
from splent_io.splent_feature_notes.models import Notes
from splent_framework.db import db

@pytest.fixture(scope="function")
def sample_note(test_app):
    with test_app.app_context():
        note = Notes(title="First note", content="Hello", published=True)
        db.session.add(note)
        db.session.commit()
        db.session.expunge(note)
        return note

@pytest.fixture(scope="function")
def note_page(test_client, sample_note):
    return test_client.get(f"/notes/{sample_note.id}", follow_redirects=True)
```

`db.session.expunge()` detaches the object, so a test can use it without `DetachedInstanceError`. Expunge every object a fixture returns. pytest resolves the chain, from `test_app` through `test_client` and `sample_note` to `note_page`.

### Using another feature's models
{: #cross-feature-data }

```python
from splent_io.splent_feature_notes.models import Notes
```

The tests of `reports`, which requires `notes`, import its models. `feature:test` puts every feature your product declares on `PYTHONPATH`, at the version it pins. See [Which copy is tested](/cli/feature/test#which-copy-is-tested).

---

## Choosing a scope
{: #scope-rules }

| Scope | Resets the database | Use for |
|-------|---------------------|---------|
| `function` | Per test | Independent tests, the default |
| `module` | Per file | Sequential flows |
| `session` | Once | Building the app only |

Never create data at session scope, and match a fixture's scope to its client's.

---

## See also

- [Test levels](/foundations/feature-testing/levels), where to use each fixture
- [Test environment](/foundations/feature-testing/environment), how the test database is set up
