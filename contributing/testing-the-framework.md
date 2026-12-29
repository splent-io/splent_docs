---
layout: default
title: Testing the Framework
parent: Contributing
permalink: /contributing/testing-the-framework
nav_order: 3
---

# Testing the Framework
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`splent_framework` has its own unit suite under `tests/`, independent of any product. It also ships the pytest fixtures every feature's tests use.

```bash
cd /workspace/splent_framework
pip install -e ".[dev]"
pytest
```

---

## Running the framework's own tests
{: #running-the-frameworks-own-tests }

The `dev` extra brings `pytest` and `pytest-cov`. `pyproject.toml` sets `testpaths = ["tests"]` and `pythonpath = ["src"]`.

```bash
pytest --cov=splent_framework --cov-report=term-missing
```

The suite stubs `locust`, `selenium`, `webdriver_manager` and `faker`, so you do not need them. The product's development image installs the framework with `pip install -e "./splent_framework[dev]"`, which is where `feature:test` gets `pytest`.

---

## The fixtures features use
{: #fixtures }

```python
# tests/conftest.py of a feature
from splent_framework.fixtures.fixtures import *  # noqa: F401,F403
```

| Fixture | Scope | Gives |
|---------|-------|-------|
| `test_app` | Session | The product's app in testing mode, built once |
| `test_client` | Function | A test client with a clean database for every test |
| `test_client_module` | Module | A test client whose database resets once per file |
| `clean_database` | Function | A reset inside a test, without a client |
| `no_access_policies` | Function | A test with no access policies registered |

[Fixtures](/foundations/feature-testing/fixtures) shows how a feature uses them, and how they reset the database. The first reset in each process also records a digest of the schema from `information_schema`. Later resets do the full reset again only when the schema no longer matches it.

The auth helpers sign a test client in and out.

```python
from splent_framework.helpers.test_helpers_auth import login, logout

def test_protected_route(test_client):
    login(test_client, "user@example.com", "secret")
    assert test_client.get("/notes/create").status_code == 200
    logout(test_client)
```

---

## How the fixtures find the product
{: #app_loader }

`get_create_app_in_testing_mode()`, in `splent_framework.utils.app_loader`, loads the product's `.env`, puts its `src/` on `sys.path`, imports the module `SPLENT_APP` names and calls its `create_app("testing")`. A missing module, or one without `create_app()`, raises a `RuntimeError` that names it.

The shell environment wins over the product's `.env`, and that over the workspace `.env`. A variable you export, such as `MARIADB_TEST_DATABASE` in CI, is kept. The loader does not need the CLI.

---

## Running a feature's tests
{: #running-feature-tests }

```bash
splent feature:test notes                    # one feature, default levels
splent feature:test notes --integration -v   # one level, verbose
```

`feature:test` runs inside the selected product's web container, so start it first with `splent product:up --dev`. A `full` feature's scaffold has every test level, a `light` one `unit/` and `functional/`, and `config` and `service` ones `unit/`. Add the other folders when you need them.

See [Feature testing](/foundations/feature-testing), [`feature:test`](/cli/feature/test) and [Application initialization](/framework/application-initialization) for `TestingConfig`.
