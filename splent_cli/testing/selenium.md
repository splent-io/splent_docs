---
layout: default
title: selenium
parent: Testing
grand_parent: SPLENT CLI
permalink: /cli/testing/selenium
nav_order: 5
---

# selenium
{: .no_toc }

Execute Selenium end-to-end tests.

---

## Usage

```
splent selenium [MODULE]
```

### Examples

Run all Selenium tests:

```
splent selenium
```

Run tests for a specific feature:

```
splent selenium splent_feature_auth
```

---

## Description

Discovers `test_selenium.py` files from installed features and runs them. Execution mode (local or Docker) is selected based on the environment.
