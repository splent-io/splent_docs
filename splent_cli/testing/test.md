---
layout: default
title: test
parent: Testing
grand_parent: SPLENT CLI
permalink: /cli/testing/test
nav_order: 1
---

# test
{: .no_toc }

Run pytest on the loaded features.

---

## Usage

```
splent test [FEATURE_NAME] [-k KEYWORD]
```

### Examples

Run all tests:

```
splent test
```

Run tests for a specific feature:

```
splent test splent_feature_auth
```

Run only tests matching a keyword:

```
splent test -k login
```

---

## Options

| Option | Description |
|--------|-------------|
| `FEATURE_NAME` | Optional. Limit tests to the specified feature. |
| `-k KEYWORD` | Only run tests whose names match the given keyword (passed to pytest `-k`). |

---

## Description

Discovers `tests/` directories inside installed features and runs them with pytest. Each feature is tested in isolation to avoid cross-feature interference.
