---
layout: default
title: E2E (Selenium)
parent: Testing
grand_parent: SPLENT CLI
permalink: /cli/testing/selenium
nav_order: 5
---

# E2E tests (Selenium)
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

End-to-end tests drive a real browser against your running product, for what functional tests cannot reach, such as JavaScript. They live in each feature's `tests/e2e/` and run only when you ask.

```bash
splent feature:test --e2e
splent feature:test notes --e2e
```

The product must be selected (`SPLENT_APP`) and running (`splent product:up`).

---

## Writing a test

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

`initialize_driver()` gives you a Chrome driver, or Firefox with `initialize_driver("firefox")`. Every driver waits up to 30 seconds for a page and 10 seconds for an element.

---

## Where the browser runs

| | Selenium grid | Local browser |
|---|---|---|
| **When** | The default. The product's dev Compose file starts a hub with a Chrome and a Firefox node | Without `SELENIUM_GRID_URL` |
| **You need** | Nothing. `SELENIUM_GRID_URL` and `SELENIUM_TARGET_URL` are already set on the web container | Chrome or Firefox on the machine that runs the tests. `webdriver_manager` downloads the driver |
| **`get_host_for_selenium_testing()`** | `SELENIUM_TARGET_URL`, the web container. `localhost` would be the grid node | `http://localhost:5000` when `WORKING_DIR` is unset, `/workspace` or `/vagrant`. Any other value raises `ValueError`, so set `SELENIUM_TARGET_URL` |

---

## Reference

| Variable | Default | Purpose |
|----------|---------|---------|
| `SELENIUM_GRID_URL` | unset | Use this Selenium Grid hub instead of a local browser |
| `SELENIUM_BROWSER` | `chrome` | `chrome` or `firefox`. Any other value raises `ValueError` |
| `SELENIUM_TARGET_URL` | unset | The base URL `get_host_for_selenium_testing()` returns. Needed with a grid |

If you get `ModuleNotFoundError: No module named 'selenium'`, add `selenium` and `webdriver-manager` to `[project.optional-dependencies].dev` and run `splent product:derive`, or run `docker exec <product>_web pip install selenium webdriver-manager` once.
