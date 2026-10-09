---
layout: default
title: Load (Locust)
command: [locust, "locust:stop"]
parent: Testing
grand_parent: SPLENT CLI
permalink: /cli/testing/locust
nav_order: 4
---

# Load tests (Locust)
{: .no_toc }

Start Locust load tests inside the product's web container, and stop them with `locust:stop`.

---

## Usage

```
splent locust
splent locust <feature>
splent locust:stop
```

`splent locust` (CLI 1.13.0 and later) runs Locust inside the product's web container, which already has `splent_framework` and every installed feature importable, so no extra image is built. With no argument, the framework bootstrap discovers every feature's locustfile; naming a feature narrows discovery to that feature through `SPLENT_LOCUSTFILES`. Inside the container the web interface listens on port 8089. The host port is the one the product's `docker/docker-compose.dev.yml` maps to 8089. `product:create` sets it to 8089 plus the product's port offset, the same offset it applies to the web and database ports, so several products can run Locust at the same time. For an older product that does not publish 8089, add `"<host port>:8089"` to the web service's ports and recreate the container.

Two prerequisites, both reported with actionable errors when missing. The product must be up (`splent product:up`), and `locust` must be installed in the web image. New products declare it in the dev extras; for an older product add `"locust"` to `[project.optional-dependencies].dev` and rebuild, or install it once with `docker exec <product>_web pip install locust`.

Load tests live in `tests/load/locustfile.py` inside each feature and are **not** part of the default pytest run.

---

## Running and stopping

`splent locust` checks that the product's web container (`<product>_web`) is running and that `locust` is importable in it, then starts Locust **detached** inside it and returns.

Before the start it runs `locust -f <bootstrap> --list` in the container, which imports every locustfile. If that fails, nothing is started and the command exits with code 1, printing `Error: Locust could not load the locustfiles, so it was not started.` followed by Locust's output.

The detached run writes its output to `/tmp/locust.log` in the container. If the process is gone two seconds after the start (for example because the port is busy), the command prints `Error: Locust exited right after it started. Last lines of /tmp/locust.log in <product>_web:` with the last 20 lines of the log, and exits with code 1.

```
Command: docker exec -d -e WORKING_DIR=/workspace <product>_web sh -c ...
Locust is running at http://localhost:<port>
Stop it with: splent locust:stop
```

`<port>` is the host port the product's compose file maps to 8089.

If a Locust process is already running in the container, it prints `Locust is already running in the product container.` and starts nothing. The check looks for the process `splent locust` starts, matching `locustfile_bootstrap` on its command line.

With a `<feature>` argument, the feature can be given by its short name (`notes`), its package name (`splent_feature_notes`), or the pyproject form with a namespace or version (`splent-io/splent_feature_notes@v1.2.0`). All of them name the same feature. The feature must have a locustfile in one of these places inside the selected product's `features/` directory, or the command stops and lists them. The feature entry may carry a `@version` suffix; the patterns match it either way.

- `<product>/features/<namespace>/<feature>[@version]/tests/load/locustfile.py`
- `<product>/features/<namespace>/<feature>[@version]/tests/locustfile.py`
- `<product>/features/<namespace>/<feature>[@version]/src/*/*/tests/load/locustfile.py`
- `<product>/app/features/<feature>/tests/locustfile.py`, for a product that keeps its features inside the application package

`splent locust:stop` stops the Locust process that `splent locust` started (it matches `locustfile_bootstrap` on the process command line) and prints `Locust stopped.`. If no such process was running it prints `No Locust process was running.`. If the container is not running it prints `Container '<product>_web' is not running; nothing to stop.`

---

## Description

Locust tests simulate concurrent users hitting the application to measure performance under load. Each feature can define its own user behavior.

```python
from locust import HttpUser, TaskSet, between, task

class AuthBehavior(TaskSet):
    @task
    def login(self):
        self.client.post("/login", data={"email": "user@test.com", "password": "1234"})

class AuthUser(HttpUser):
    tasks = [AuthBehavior]
    wait_time = between(5, 9)
```

Use `wait_time`. Locust 2.x ignores the old `min_wait` and `max_wait` attributes.

The locustfile `feature:create` scaffolds requests the feature's own route (`/<short name>`) and counts 200 and 302 (the login redirect) as success.

### Target host and helpers

A locustfile sets its target with `host = get_host_for_locust_testing()` from `splent_framework.environment.host`. It returns `http://localhost:5000` when `WORKING_DIR` is unset, `/workspace` or `/vagrant`, ignoring a trailing slash. Locust runs inside the product web container, next to the dev server. Set `LOCUST_TARGET_URL` to aim it anywhere else.

`splent_framework.locust.common` provides `get_csrf_token(response)`, which reads the `csrf_token` hidden input of a page, and `fake`, a Faker instance. Faker comes with `splent_framework[dev]`, which the product dev image already installs.

---

## Locustfile discovery

To run every feature's load tests in a single Locust session, the framework ships a bootstrap module, `splent_framework.bootstraps.locustfile_bootstrap`. Pointing Locust at that module's file with `-f` makes it discover the locustfiles the product ships, import them, and re-export every `HttpUser` subclass so Locust offers them all.

Discovery covers the layouts SPLENT products actually use.

- `app/features/<feature>/tests/locustfile.py`. A product that keeps its features inside the application package.
- `features/<namespace>/<feature>[@version]/`. A product composed from installed feature packages. The bootstrap walks this directory and picks up every `locustfile.py` it holds, typically `tests/load/locustfile.py`. These entries are symlinks into the workspace or the feature cache, and discovery follows them.

These paths are resolved relative to the product directory, then deduplicated and sorted. When `SPLENT_APP` is set and `<WORKING_DIR>/<SPLENT_APP>` exists, as in every SPLENT container (`WORKING_DIR=/workspace`), that is the product directory. Otherwise `WORKING_DIR` itself is. Each locustfile is imported under a module name derived from its feature, so user classes from two features cannot shadow each other.

{: .note }
> A locustfile that fails to import is skipped with a logged exception instead of aborting the run. If no `HttpUser` class is found at all, the error message lists where the bootstrap searched and how to override it.

### Overriding discovery

Set `SPLENT_LOCUSTFILES` to a comma-separated list of glob patterns to replace the default discovery entirely. Patterns are resolved relative to `WORKING_DIR` unless absolute. Use it when a product keeps its load tests somewhere else.

```bash
SPLENT_LOCUSTFILES="load_tests/*.py,extra/locustfile.py" locust -f <path-to>/locustfile_bootstrap.py
```

---

## Requirements

- The product must be running (`splent product:up`).
- Locust must be installed in the product web image (dev extras in 1.13.0+ products).
- Once running, the Locust web UI is available on the host port the product's compose file maps to 8089 (8089 plus the product's port offset). The command prints the URL. Stop it with `splent locust:stop`.
