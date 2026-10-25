---
layout: default
title: Testing
parent: SPLENT CLI
has_children: true
permalink: /cli/testing
nav_order: 19
---

# Testing

Commands to run tests, measure coverage, lint and load test. Feature tests run with [`feature:test`](/cli/feature/test), at five levels.

| Level | Directory | Dependencies | Run with |
|-------|-----------|--------------|----------|
| **Unit** | `tests/unit/` | Mocks only, no DB, no HTTP | `splent feature:test --unit` |
| **Integration** | `tests/integration/` | Real test database | `splent feature:test --integration` |
| **Functional** | `tests/functional/` | Flask test client and DB | `splent feature:test --functional` |
| **E2E** | `tests/e2e/` | Selenium and a running server | `splent feature:test --e2e` |
| **Load** | `tests/load/` | A running server | `splent feature:test --load` |

Without flags, `feature:test` runs unit, integration and functional. E2E and load need external services, so they run only when asked. `--load` runs pytest over `tests/load/` and does not start Locust, which [`splent locust`](/cli/testing/locust) does.

```bash
splent feature:test                      # All features, default levels
splent feature:test notes --unit         # Unit tests for notes only
splent feature:test --integration -v     # Integration tests, verbose
splent feature:test -k test_login        # Keyword filter
```
