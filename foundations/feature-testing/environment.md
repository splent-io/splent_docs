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

How the test database and Flask app are configured when tests run.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## How it works

1. `SPLENT_APP` identifies the active product
2. `get_create_app_in_testing_mode()` calls `create_app("testing")`
3. Flask picks up `TestingConfig`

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

---

## Environment variables

| Variable | Default | Purpose |
|----------|---------|---------|
| `MARIADB_USER` | `default_user` | Database username |
| `MARIADB_PASSWORD` | `default_password` | Database password |
| `MARIADB_HOSTNAME` | `localhost` | Database host |
| `MARIADB_TEST_DATABASE` | `default_test_db` | Test database name |

{: .important }
> Tests run inside the product's web container (`<product>_web`), where the features' dependencies and pytest (from `splent_framework[dev]` in the dev image) are installed. Run from the CLI container, `feature:test` re-runs itself there, and stops if that container is not running (`splent product:up --dev` first). The test database is separate from dev. `feature:test` validates that the database name in `SQLALCHEMY_DATABASE_URI` contains `test` and differs from `MARIADB_DATABASE` before running.

---

## E2E and load variables

E2E and load tests run against a live server and read their own variables.

| Variable | Default | Purpose |
|----------|---------|---------|
| `SELENIUM_GRID_URL` | unset | Attach the Selenium driver to this grid hub instead of launching a local browser. |
| `SELENIUM_BROWSER` | `chrome` | Browser for E2E tests, `chrome` or `firefox`. |
| `SELENIUM_TARGET_URL` | unset | Base URL for E2E tests. Required with a grid, since the browser container resolves the URL and `localhost` would point at itself. |
| `SPLENT_LOCUSTFILES` | unset | Comma-separated glob patterns that replace the Locust bootstrap's default locustfile discovery. |

See [E2E (Selenium)](/cli/testing/selenium) and [Load (Locust)](/cli/testing/locust) for details.

---

## Production guard

If `SPLENT_ENV=prod` is detected, tests refuse to run. The check looks in three places.

- The tests' own environment, when they already run in the product's web container
- The product's `docker/.env`
- The running web container (`<product>_web`)

`docker/.env` is parsed like any `.env` file, so a quoted value (`SPLENT_ENV="prod"`) or an exported one (`export SPLENT_ENV=prod`) counts. The value is compared in any letter case, so `PROD` counts too.

```
❌ Cannot run tests in production.
   A production deployment is active.

   Stop the deployment and start dev:
     splent product:deploy --down
     splent product:derive --dev
```

---

## See also

- [Fixtures](/foundations/feature-testing/fixtures). The test fixtures that create the app and reset the DB
