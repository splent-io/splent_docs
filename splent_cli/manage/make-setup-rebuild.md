---
layout: default
title: make setup-rebuild
parent: Manage
grand_parent: SPLENT CLI
permalink: /cli/manage/setup-rebuild
nav_order: 2
---

# make setup-rebuild
{: .no_toc }

Tears down the CLI environment and rebuilds it from scratch. Run it when the image is stale, after major dependency or `Dockerfile` changes, or when [`make setup`](/cli/manage/setup) starts from a broken image.

{: .warning }
> **Destructive.** It deletes this stack's volumes and every unused Docker image on the machine, not only SPLENT's. Data that lives only in a container volume is lost. It asks first and changes nothing until you answer `y`.

---

## Example

```
make setup-rebuild
```

```
⚠️  setup-rebuild is DESTRUCTIVE:
     • docker compose down -v   → deletes this stack's volumes
     • docker image prune -a -f → deletes ALL unused images on this machine
                                  (not just SPLENT — affects other projects)
   Continue? [y/N]
```

Anything but `y` or `yes` aborts before any other step runs.

## Options

| Option | Description |
|--------|-------------|
| `FORCE=1` | Skip the prompt, for automation. `CI=1` does the same. |

```
make setup-rebuild FORCE=1
```

---

## What it does

1. Asks for confirmation.
2. Runs [`env-prepare`](/cli/manage/env-prepare) and the host pre-flight.
3. `docker compose down -v --remove-orphans` stops the containers and drops the volumes.
4. `docker image prune -a -f` removes unused images.
5. `docker compose build --no-cache` rebuilds the images.
6. `docker compose up -d --build` starts fresh containers.
7. Enters the CLI shell, as [`make cli-enter`](/cli/manage/cli) does.

## Special cases

- **No TTY and no `FORCE`.** It refuses to run rather than guess.
