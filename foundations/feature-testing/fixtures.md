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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

The framework's fixtures build the app and reset the database. Import them in your `conftest.py` and add your own for test data.

```python
# splent_feature_notes/tests/conftest.py
from splent_framework.fixtures.fixtures import *  # noqa: F401,F403
```

---

## Using the framework's fixtures
{: #framework-fixtures }

| Fixture | Scope | Gives | Use it for |
|---------|-------|-------|------------|
| `test_client` | Function | A Flask test client with a clean database for every test | Most tests |
| `test_app` | Session | The product's app, built once with its testing configuration | A data fixture that needs the app, or a test that needs its config |
| `test_client_module` | Module | A test client that shares one database across a file | Tests that form a sequence. They depend on their order |
| `clean_database` | Function | A database reset inside a test, where you choose | Resetting without a client |
| `no_access_policies` | Function | A test with no access policies registered | Testing your feature's own role gate |
{: #test_client_module-module-scope }

Importing them also makes password hashing cheap for the whole test process, since `generate_password_hash` then defaults to `pbkdf2:sha256:1`. `check_password_hash` still reads any other hash.

### `test_client` (function scope)
{: #test_client-function-scope }

```python
def test_the_index_loads(test_client):
    assert test_client.get("/notes/").status_code == 200
```

### `test_app` (session scope)
{: #test_app-session-scope }

The test app keeps its files in a temporary store, removed when the test process ends. `PROTECTED_UPLOADS_DIR`, `UPLOADS_DIR`, the instance folder and the static `uploads` folder all point there. To give a test a folder of its own, set the variable.

```python
def test_a_private_file(test_client, monkeypatch, tmp_path):
    monkeypatch.setenv("PROTECTED_UPLOADS_DIR", str(tmp_path))
    ...
```

### How the database is reset
{: #database-reset }

{: .warning }
> The first reset in a test run drops every table of the test database except `splent_migrations`, whichever product made it, and creates the app's.

Later resets only empty the app's tables and restart their id counters, which is much faster. If the schema changed since the first reset, the tables are dropped and created again. On a database other than MariaDB or MySQL every reset does that.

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

Call `db.session.expunge()` on every object a fixture returns, so a test can use it without `DetachedInstanceError`.

### Using another feature's models
{: #cross-feature-data }

```python
from splent_io.splent_feature_notes.models import Notes
```

The tests of a feature can import the models of one it requires. `feature:test` puts every feature your product declares on `PYTHONPATH`, at the version it pins. See [Which copy is tested](/cli/feature/test#which-copy-is-tested).

---

## Choosing a scope
{: #scope-rules }

| Scope | Resets the database | Use for |
|-------|---------------------|---------|
| `function` | Per test | Independent tests, the default |
| `module` | Per file | Sequential flows |
| `session` | Once | Building the app only |

Never create data at session scope, and match a fixture's scope to its client's.
