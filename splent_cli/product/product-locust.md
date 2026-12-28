---
layout: default
title: product:locust
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/locust
nav_order: 20
---

# product:locust
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:locust` starts a [Locust](https://locust.io) load test in your product's web container. The product must be selected (`SPLENT_APP`) and running.

```bash
splent product:locust
```

```
Command: docker exec -d -e WORKING_DIR=/workspace my_first_app_web sh -c ...
Locust is running at http://localhost:8089
Stop it with: splent product:locust --stop
```

Open the URL and start the swarm. The port is 8089 plus the product's port offset.

| Command | Does |
|---------|------|
| `splent product:locust` | Runs the load tests of every feature |
| `splent product:locust notes` | Runs those of one feature. `splent_feature_notes` and `splent-io/splent_feature_notes@v1.2.0` work too |
| `splent product:locust --stop` | Stops Locust |

---

## Writing a locustfile

Each feature keeps its load test in `tests/load/locustfile.py`. [`feature:create`](/cli/feature/create) scaffolds this one, which counts 200 and 302, the login redirect, as success.

```python
from locust import HttpUser, TaskSet, between, task
from splent_framework.environment.host import get_host_for_locust_testing


class NotesBehavior(TaskSet):
    @task
    def index(self):
        with self.client.get("/notes", allow_redirects=False, catch_response=True) as response:
            if response.status_code in (200, 302):
                response.success()
            else:
                response.failure(f"Notes index returned {response.status_code}")


class NotesUser(HttpUser):
    tasks = [NotesBehavior]
    wait_time = between(5, 9)
    host = get_host_for_locust_testing()
```

- Use `wait_time`. Locust 2.x ignores `min_wait` and `max_wait`.
- `get_host_for_locust_testing()` returns `http://localhost:5000`. Set `LOCUST_TARGET_URL` to aim elsewhere.
- `splent_framework.locust.common` gives you `get_csrf_token(response)`, which reads a form's hidden `csrf_token`, and `fake`, a Faker instance.
- A locustfile that fails to import is skipped and its exception logged.
- `SPLENT_LOCUSTFILES` replaces the search for `locustfile.py` under `features/` with comma-separated glob patterns, relative to `WORKING_DIR` unless absolute. `splent_framework.bootstraps.locustfile_bootstrap` reads it.

---

## Reference

| Argument or option | Description |
|----------|-------------|
| `FEATURE` | Load-test only this feature |
| `--stop` | Stop the Locust that is running |

| Message | What to do |
|---------|------------|
| `Container '<product>_web' is not running.` | Start the product with `splent product:up` |
| `locust is not installed in '<product>_web'.` | Add `"locust"` to `[project.optional-dependencies].dev` and run `splent product:derive`, or `docker exec <product>_web pip install locust` once |
| `No locustfile found for feature '<feature>'` | Put it where the message says it looked, usually `tests/load/locustfile.py` |
| `Locust could not load the locustfiles, so it was not started.` | Fix the error in Locust's output below it |
| `Locust exited right after it started.` | Read the last lines of `/tmp/locust.log` it prints. A busy port is a common cause |
| `Locust is already running in the product container.` | Stop it first with `splent product:locust --stop` |
| `... does not publish port 8089.` | Locust runs, but you cannot open it. Add `"<host port>:8089"` to the web service's ports and recreate the container |

All but the last two exit 1.
