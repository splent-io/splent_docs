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

CLI commands for running feature and product tests.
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
splent feature:test auth                     # Single feature
splent feature:test auth --unit              # Single level
splent feature:test auth --unit -v           # Verbose
splent feature:test -k test_login            # Keyword filter
splent feature:test --e2e                    # E2E only (needs running server)
splent feature:test --load                   # Load only (needs running server)
```

The default with no flags is **unit + integration + functional**.

The tests run inside the product's web container, so start the product first (`splent product:up --dev`). Called from the CLI container, `feature:test` re-runs itself there.

---

## Product tests

```bash
splent product:test                              # Active product
splent product:test --product my_app             # Explicit product
splent product:test --product app_a --product app_b --unit
```

Delegates to `feature:test` for each product.

---

## Default levels

| Flag | Level | Requires |
|------|-------|----------|
| `--unit` | Unit | Nothing |
| `--integration` | Integration | Test database |
| `--functional` | Functional | Test database + Flask app |
| `--e2e` | E2E (Selenium) | Running server |
| `--load` | Load (Locust) | Running server |

Without flags, the first three run. E2E and load need explicit flags because they require external services.

---

## See also

- [`feature:test`](/cli/feature/test). CLI command reference
- [`product:test`](/cli/product/test). Product-level test runner
- [Test levels](/foundations/feature-testing/levels). How to write tests at each level
