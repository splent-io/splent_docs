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

## Introduction

`make setup-rebuild` tears down the CLI environment and rebuilds it from scratch. Run it when the image is stale, after big dependency or `Dockerfile` changes, or when [`make setup`](/cli/manage/setup) starts from a broken image.

```bash
make setup-rebuild
```

```
⚠️  setup-rebuild is DESTRUCTIVE:
     • docker compose down -v   → deletes this stack's volumes
     • docker image prune -a -f → deletes ALL unused images on this machine
                                  (not just SPLENT — affects other projects)
   Continue? [y/N]
```

Anything but `y` or `yes` stops it before any other step, with nothing changed.

{: .warning }
> It deletes this stack's volumes and every unused Docker image on the machine, not only SPLENT's. Data that lives only in a container volume is lost.

---

## What it runs

1. Asks for confirmation.
2. Runs [`env-prepare`](/cli/manage/env-prepare) and the host pre-flight.
3. `docker compose down -v --remove-orphans` stops the containers and drops the volumes.
4. `docker image prune -a -f` removes unused images.
5. `docker compose build --no-cache` rebuilds the images.
6. `docker compose up -d --build` starts fresh containers.
7. Enters the CLI shell, as [`make cli-enter`](/cli/manage/cli) does.

---

## Running it without the prompt

```bash
make setup-rebuild FORCE=1
```

`FORCE=1` skips the confirmation, for automation. `CI=1` does the same.

Without a terminal to ask in, and without either variable, it refuses to run.

```
❌ setup-rebuild is destructive and there is no TTY to confirm.
   Re-run interactively, or force it with: make setup-rebuild FORCE=1
```
