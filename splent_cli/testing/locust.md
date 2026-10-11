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

`splent locust` starts a Locust load test inside the product's web container, which already imports `splent_framework` and every installed feature, so no extra image is built. `splent locust:stop` stops it. Each feature keeps its load test in `tests/load/locustfile.py`, outside the default pytest run.

---

## Example

```
splent locust
splent locust <feature>
splent locust:stop
```

```
Command: docker exec -d -e WORKING_DIR=/workspace <product>_web sh -c ...
Locust is running at http://localhost:<port>
Stop it with: splent locust:stop
```

`<port>` is the host port the product's `docker/docker-compose.dev.yml` maps to 8089. `product:create` sets it to 8089 plus the product's port offset, like the web and database ports, so several products can run Locust at once.

## Options

| Argument | Description |
|----------|-------------|
| `<feature>` | Load-test only this feature. Its short name (`notes`), package (`splent_feature_notes`) or pyproject form (`splent-io/splent_feature_notes@v1.2.0`) all work. |

---

## What it does

1. Checks that `<product>_web` is running and that `locust` is importable in it.
2. Runs `locust -f <bootstrap> --list` in the container, which imports every locustfile. If that fails, nothing starts and it exits 1 with `Error: Locust could not load the locustfiles, so it was not started.` and Locust's output.
3. Starts Locust detached in the container, logging to `/tmp/locust.log`, and returns. Without an argument the framework bootstrap discovers every feature's locustfile. With `<feature>` it narrows discovery to that feature through `SPLENT_LOCUSTFILES`.
4. Checks two seconds later that the process is still alive.

`splent locust:stop` stops the process `splent locust` started, matched by `locustfile_bootstrap` on its command line, and prints `Locust stopped.`

## Writing a locustfile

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

- Use `wait_time`. Locust 2.x ignores `min_wait` and `max_wait`.
- The locustfile `feature:create` scaffolds requests the feature's own route (`/<short name>`) and counts 200 and 302 (the login redirect) as success.
- `host = get_host_for_locust_testing()`, from `splent_framework.environment.host`, returns `http://localhost:5000`, the dev server next to Locust, when `WORKING_DIR` is unset, `/workspace` or `/vagrant` (a trailing slash is ignored). Set `LOCUST_TARGET_URL` to aim elsewhere.
- `splent_framework.locust.common` provides `get_csrf_token(response)`, which reads a page's `csrf_token` hidden input, and `fake`, a Faker instance. Faker comes with `splent_framework[dev]`, which the product dev image installs.

## Locustfile discovery

The framework module `splent_framework.bootstraps.locustfile_bootstrap` finds the product's locustfiles, imports each under a module name derived from its feature (so two features' user classes never shadow each other), and re-exports every `HttpUser` subclass to Locust.

| Layout | Where it looks |
|--------|----------------|
| Features installed in the product | `features/<namespace>/<feature>[@version]/`, every `locustfile.py`, typically `tests/load/locustfile.py`. These are links into the workspace or the cache, and discovery follows them |
| Features inside the application package | `app/features/<feature>/tests/locustfile.py` |

Paths are relative to the product directory, `<WORKING_DIR>/<SPLENT_APP>` when it exists, else `WORKING_DIR`. They are deduplicated and sorted. A locustfile that fails to import is skipped with a logged exception. When no `HttpUser` is found at all, the error lists where it searched and how to override it.

`SPLENT_LOCUSTFILES` replaces discovery with a comma-separated list of glob patterns, relative to `WORKING_DIR` unless absolute.

```bash
SPLENT_LOCUSTFILES="load_tests/*.py,extra/locustfile.py" locust -f <path-to>/locustfile_bootstrap.py
```

With `<feature>`, the locustfile must be in one of these places inside the selected product's `features/` directory, with or without a `@version` suffix on the entry, or the command stops and lists them.

- `<product>/features/<namespace>/<feature>[@version]/tests/load/locustfile.py`
- `<product>/features/<namespace>/<feature>[@version]/tests/locustfile.py`
- `<product>/features/<namespace>/<feature>[@version]/src/*/*/tests/load/locustfile.py`
- `<product>/app/features/<feature>/tests/locustfile.py`

---

## Special cases

- **Locust is already running.** It prints `Locust is already running in the product container.` and starts nothing.
- **Locust dies right after starting**, for instance on a busy port. It prints `Error: Locust exited right after it started. Last lines of /tmp/locust.log in <product>_web:` with the last 20 lines, and exits 1.
- **The compose file does not publish 8089.** Add `"<host port>:8089"` to the web service's ports and recreate the container.
- **`locust` is not in the web image.** Add `"locust"` to `[project.optional-dependencies].dev` and rebuild, or install it once with `docker exec <product>_web pip install locust`.
- **`locust:stop` with nothing to stop.** It prints `No Locust process was running.`, or `Container '<product>_web' is not running; nothing to stop.`

## Requirements

- The product running (`splent product:up`).
- `locust` in the product's dev extras.
