---
layout: default
title: Running tests
parent: Feature testing
grand_parent: Foundations
permalink: /foundations/feature-testing/running
nav_order: 4
---

# Running tests
{: .no_toc }

`feature:test` runs a feature's tests inside the product's web container, and `product:test` runs them for whole products, followed by each product's own tests.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Feature tests

```bash
splent feature:test                          # All features, default levels
splent feature:test notes                    # Single feature
splent feature:test notes --unit             # Single level
splent feature:test notes --unit -v          # Verbose
splent feature:test -k test_login            # Keyword filter
splent feature:test --e2e                    # E2E only (needs running server)
splent feature:test --load                   # Load only (needs running server)
```

With no flag, unit, integration and functional tests run. Start the product first (`splent product:up --dev`), since `feature:test` re-runs itself in the product's web container.

---

## Product tests

```bash
splent product:test                              # Active product
splent product:test --product my_app             # Explicit product
splent product:test --product app_a --product app_b --unit
```

It runs `feature:test` for each product, then the tests the product keeps under its own `tests/`, which run only without a level flag (see [The product's own tests](/cli/product/test#the-products-own-tests)).

---

## Default levels

| Flag | Level | Requires |
|------|-------|----------|
| `--unit` | Unit | Nothing |
| `--integration` | Integration | Test database |
| `--functional` | Functional | Test database + Flask app |
| `--e2e` | E2E (Selenium) | Running server |
| `--load` | Load (Locust) | Running server |

Without flags the first three run. E2E and load need their flag, because they need a running server.

---

## See also

- [`feature:test`](/cli/feature/test). CLI command reference
- [`product:test`](/cli/product/test). Product-level test runner
- [Test levels](/foundations/feature-testing/levels). How to write tests at each level
