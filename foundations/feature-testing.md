---
layout: default
title: Feature testing
parent: Foundations
has_children: true
permalink: /foundations/feature-testing
nav_order: 4
---

# Feature testing

Every feature ships its own test suite organized in layers. The framework provides fixtures, helpers, and conventions so that test setup is consistent across all features.

```
tests/
├── conftest.py           # Shared fixtures
├── unit/                 # Mocked, no DB — fast
├── integration/          # Real test DB
├── functional/           # Flask test_client, HTTP
├── e2e/                  # Selenium (browser)
└── load/                 # Locust (performance)
```

- [Test environment](/foundations/feature-testing/environment) — how the test database and Flask app are configured
- [Fixtures](/foundations/feature-testing/fixtures) — framework fixtures, custom fixtures, scope rules
- [Test levels](/foundations/feature-testing/levels) — unit, integration, functional, e2e — with real examples
- [Running tests](/foundations/feature-testing/running) — CLI commands, flags, keyword filters

By default, `feature:test` runs **unit + integration + functional**. E2E and load require explicit flags.
