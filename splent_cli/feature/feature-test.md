---
layout: default
title: feature:test
parent: Working with features
grand_parent: SPLENT CLI
permalink: /cli/feature/test
nav_order: 18
---

# feature:test
{: .no_toc }

Run the test suite for one or all features of the active product.

---

## Usage

```
splent feature:test [<feature_name>] [-k KEYWORD] [-v]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | Optional. Run tests only for this feature (e.g. `splent_feature_auth` or just `auth`). If omitted, all declared features are tested. |
| `-k KEYWORD` | Only run tests whose name matches this keyword (passed directly to pytest). |
| `-v` | Verbose pytest output. |

---

## Examples

Test all features:

```
splent feature:test
```

Test a single feature:

```
splent feature:test auth
```

Run only tests matching a keyword:

```
splent feature:test -k test_login
```

Single feature, verbose:

```
splent feature:test auth -v
```

### Example output

```
🧪 Running tests for 5 feature(s)...

  ▶  splent_feature_confirmemail
1 passed in 0.79s

  ▶  splent_feature_auth
5 passed in 1.42s

  ▶  splent_feature_profile
1 passed in 0.88s

  ▶  splent_feature_reset
1 passed in 0.65s

  ▶  splent_feature_mail
1 passed in 0.71s

✅ All 5 feature(s) passed.
```

---

## Description

Reads the features declared in the active product's `pyproject.toml` and runs pytest on each one individually, each in its own session.

### Test discovery

Tests are discovered at `src/{namespace}/{feature_name}/tests/` inside each feature's cache directory. Both flat and namespace-package layouts are supported:

```
src/splent_io/splent_feature_auth/tests/   ← namespace package (standard)
src/splent_feature_auth/tests/             ← flat layout (fallback)
```

Selenium tests are excluded automatically (`--ignore-glob=*selenium*`).

### Cross-feature imports

The `PYTHONPATH` for every pytest session includes the `src/` directory of **all** cached features, not just the one being tested. This means a feature whose tests import models or services from another feature (e.g. `splent_feature_profile` importing `splent_feature_auth.models`) will resolve correctly even when run in isolation.

### Exit code

Exits with code `1` if any feature has failing tests, making it suitable for CI pipelines.

---

## Requirements

The command validates the testing environment before running any tests:

- `TESTING` must be `True` in the Flask app configuration.
- `SQLALCHEMY_DATABASE_URI` must contain `test` to prevent accidentally running tests against a production database.

{: .warning }
Run this command inside the development container where the test database is available, not on the host machine.

---

## Notes

- `feature:test` replaces the old `splent test` command with consistent `entity:action` naming and proper namespace-package support.
- Features that have no `tests/` directory are silently skipped.
- Features not found on disk (not yet cloned or cached) are skipped with a warning.
