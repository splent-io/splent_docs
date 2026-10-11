---
layout: default
title: make preflight
parent: Manage
grand_parent: SPLENT CLI
permalink: /cli/manage/preflight
nav_order: 10
---

# make preflight
{: .no_toc }

Runs the host pre-flight checks of `scripts/preflight_cli.sh` and nothing else, with no container and no changes. Run it before [`make setup`](/cli/manage/setup) to confirm Docker is up and the `.env` is healthy. [`setup`](/cli/manage/setup), [`docker-up`](/cli/manage/docker-up) and [`cli`](/cli/manage/cli) run the same checks themselves.

---

## Example

```
make preflight
```

It exits `1` on a hard problem and `0` otherwise.

---

## What it checks

1. Docker is installed.
2. The Docker daemon answers without `sudo`.
3. Docker Compose v2 (`docker compose`) is available.
4. `~/.gitconfig` and `~/.ssh` can be bind-mounted.
5. The workspace `.env`, with the checks of [`make env-check`](/cli/manage/env-check).

## Special cases

- **No `.env` yet.** Before the first `make setup` this is not a failure. The pre-flight prints an info line and passes. Only `make env-check` fails on it.
  ```
    • .env not created yet (make setup creates it from .env.example)
  ```

## See also

- [`splent doctor`](/cli/doctor) diagnoses from inside the container.
