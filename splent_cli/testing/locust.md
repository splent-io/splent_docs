---
layout: default
title: Load (Locust)
parent: Testing
grand_parent: SPLENT CLI
permalink: /cli/testing/locust
nav_order: 4
---

# Load tests (Locust)
{: .no_toc }

Performance and load testing using Locust.

---

## Usage

```
splent feature:test --load
splent feature:test auth --load
```

Load tests live in `tests/load/locustfile.py` inside each feature and are **not** included in the default test run. Use the `--load` flag explicitly.

---

## Description

Locust tests simulate concurrent users hitting the application to measure performance under load. Each feature can define its own user behavior:

```python
from locust import HttpUser, TaskSet, task

class AuthBehavior(TaskSet):
    @task
    def login(self):
        self.client.post("/login", data={"email": "user@test.com", "password": "1234"})

class AuthUser(HttpUser):
    tasks = [AuthBehavior]
    min_wait = 5000
    max_wait = 9000
```

---

## Locustfile discovery

To run every feature's load tests in a single Locust session, the framework ships a bootstrap module, `splent_framework.bootstraps.locustfile_bootstrap`. Pointing Locust at that module's file with `-f` makes it discover the locustfiles the product ships, import them, and re-export every `HttpUser` subclass so Locust offers them all.

Discovery covers the layouts SPLENT products actually use:

- `app/features/<feature>/tests/locustfile.py` — a product that keeps its features inside the application package.
- `features/<namespace>/<feature>/` — a product composed from installed feature packages, including `tests/load/locustfile.py`. These entries are symlinks into the workspace or the feature cache, and discovery follows them.

Paths are resolved relative to `WORKING_DIR`, deduplicated, and sorted. Each locustfile is imported under a module name derived from its feature, so user classes from two features cannot shadow each other.

{: .note }
> A locustfile that fails to import is skipped with a logged exception instead of aborting the run. If no `HttpUser` class is found at all, the error message lists where the bootstrap searched and how to override it.

### Overriding discovery

Set `SPLENT_LOCUSTFILES` to a comma-separated list of glob patterns to replace the default discovery entirely. Patterns are resolved relative to `WORKING_DIR` unless absolute. Use it when a product keeps its load tests somewhere else:

```bash
SPLENT_LOCUSTFILES="load_tests/*.py,extra/locustfile.py" locust -f <path-to>/locustfile_bootstrap.py
```

---

## Requirements

- The application must be running (`splent product:run`).
- Locust must be installed in the environment.
- Once running, the Locust web UI is available at `http://localhost:8089`.
