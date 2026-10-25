---
layout: default
title: E2E (Selenium)
command: selenium
parent: Testing
grand_parent: SPLENT CLI
permalink: /cli/testing/selenium
nav_order: 5
---

# E2E tests (Selenium)
{: .no_toc }

End-to-end tests drive a real browser with Selenium against the running application, for flows functional tests cannot cover, such as JavaScript or multi-page workflows. They live in each feature's `tests/e2e/` and run only with `--e2e`.

---

## Example

```
splent feature:test --e2e
splent feature:test notes --e2e
```

A test gets the driver from a `browser` fixture and the base URL from the framework.

```python
import pytest
from splent_framework.environment.host import get_host_for_selenium_testing
from splent_framework.selenium.common import initialize_driver, close_driver

@pytest.fixture()
def browser():
    driver = initialize_driver()
    yield driver
    close_driver(driver)

def test_login_flow(browser):
    host = get_host_for_selenium_testing()
    browser.get(f"{host}/login")
    # ... interact with the page
```

---

## Driver modes

`initialize_driver()` picks a mode from the environment.

| Mode | When | Browser |
|------|------|---------|
| Local | By default | On the machine running the tests, with the driver binary from `webdriver_manager`. The browser must be installed |
| Grid | `SELENIUM_GRID_URL` is set | A `webdriver.Remote` on that Selenium Grid hub, so the browser runs in a grid node. This is what works under Docker Compose, where the app container has no browser |

Both support Chrome (the default) and Firefox, chosen with `initialize_driver("firefox")` or `SELENIUM_BROWSER`. Any other value raises `ValueError`. Every driver has a 30 second page-load timeout and a 10 second implicit wait.

The product's compose file starts a Selenium hub with Chrome and Firefox nodes and sets both variables on the web service, pointing the driver at the hub and the browser at the web container.

## The target host

The browser resolves the URL, not the test process. On a grid, `localhost` is the node itself, so the test must use a host the browser container can reach, such as the web or proxy container.

`get_host_for_selenium_testing()` returns `SELENIUM_TARGET_URL` when set. Otherwise it reads `WORKING_DIR`, ignoring a trailing slash. Unset, `/workspace` and `/vagrant` give `http://localhost:5000`, where the dev server listens in the web container. Any other value raises `ValueError` naming `SELENIUM_TARGET_URL` as the fix.

| Variable | Default | Purpose |
|----------|---------|---------|
| `SELENIUM_GRID_URL` | unset | Attach to this Selenium Grid hub instead of launching a local browser |
| `SELENIUM_BROWSER` | `chrome` | `chrome` or `firefox`, in both modes |
| `SELENIUM_TARGET_URL` | unset | The base URL `get_host_for_selenium_testing()` returns. Required with a grid |

---

## Special cases

- **`ModuleNotFoundError: No module named 'selenium'`.** The dev image lacks the packages. Add `selenium` and `webdriver-manager` to `[project.optional-dependencies].dev` and rebuild with `splent product:derive`, or install them once with `docker exec <product>_web pip install selenium webdriver-manager`.
- **`splent selenium [MODULE]`.** It runs each module's `tests/test_selenium.py` under `<product>/src/<product>/modules/` with its own `python <path>` process on the machine itself, and refuses to run inside the CLI container or Vagrant. It keeps going when one fails, prints `Selenium tests failed in: <paths>` and exits 1. A product composed from features has no `modules/` directory, so there it points to `splent feature:test --e2e` and exits 1.

## Requirements

- A selected product (`SPLENT_APP`), running (`splent product:up`).
- Without a grid, Chrome or Firefox installed locally. `webdriver_manager` downloads the matching driver.
- With a grid, `SELENIUM_GRID_URL` and `SELENIUM_TARGET_URL`. No local browser.
