---
layout: default
title: Test environment
parent: Feature testing
grand_parent: Foundations
permalink: /foundations/feature-testing/environment
nav_order: 1
---
# Test environment
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Introduction

Tests run inside your product's web container, against a database of their own, and never against production. `feature:test` takes care of all of it.

```bash
splent product:up --dev
splent feature:test
```

Run from the CLI container, `feature:test` re-runs itself in `<product>_web`, where the features and pytest are installed, and stops if that container is not running.

---

## How the test app is built
{: #how-it-works }

The fixtures call `create_app("testing")`, which loads `TestingConfig`.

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

Before running, `feature:test` checks that the database name contains `test` and differs from `MARIADB_DATABASE`.

---

## Refusing production
{: #production-guard }

Tests refuse to run when `SPLENT_ENV=prod` is set in the tests' environment, in the product's `docker/.env` (quoted or exported, any case), or in the running web container.

```
❌ Cannot run tests in production.
   A production deployment is active.

   Stop the deployment and start dev:
     splent product:deploy --down
     splent product:derive --dev
```

---

## Reference

### Database variables
{: #environment-variables }

| Variable | Default | Purpose |
|----------|---------|---------|
| `MARIADB_USER`, `MARIADB_PASSWORD` | `default_user`, `default_password` | Credentials |
| `MARIADB_HOSTNAME`, `MARIADB_PORT` | `localhost`, `3306` | Server |
| `MARIADB_TEST_HOSTNAME` | `MARIADB_HOSTNAME` | The tests' own server, when the product has one |
| `MARIADB_TEST_DATABASE` | `default_test_db` | The test database |

A product made with `product:create` has a database server for its tests alone, `<product>_db_test` in its development compose. It keeps its data in memory and does not wait for the disk on every commit, which development's server must: the test workers reset tables between tests all the time, and on a shared server with durable commits a suite spent most of its time waiting for the disk. A product made before it has the server once its `docker/docker-compose.dev.yml` declares it and its `.env` names it in `MARIADB_TEST_HOSTNAME`; without that, the tests use development's server as before.

### Parallel runs
{: #parallel-runs }

| Variable | Default | Purpose |
|----------|---------|---------|
| `SPLENT_TEST_JOBS` | Every CPU but two, up to 12 | How many runs `feature:test` starts at a time |
| `SPLENT_TEST_WORKER` | Set by `feature:test` | The worker's number, from 1. Use it to keep apart anything else your tests share, such as a search index |

Worker 1 uses `MARIADB_TEST_DATABASE`, worker `k` uses `<that name>_k`. See [Running in parallel](/cli/feature/test#running-in-parallel).

### E2E and load variables
{: #e2e-and-load-variables }

| Variable | Default | Purpose |
|----------|---------|---------|
| `SELENIUM_GRID_URL` | Unset | Attach to this grid instead of a local browser |
| `SELENIUM_BROWSER` | `chrome` | `chrome` or `firefox` |
| `SELENIUM_TARGET_URL` | Unset | The base URL. Required with a grid |
| `SPLENT_LOCUSTFILES` | Unset | Comma-separated globs that replace locustfile discovery |

See [E2E (Selenium)](/cli/testing/selenium) and [`product:locust`](/cli/product/locust).

---

## See also

- [Fixtures](/foundations/feature-testing/fixtures), the fixtures that build the app and reset the database
