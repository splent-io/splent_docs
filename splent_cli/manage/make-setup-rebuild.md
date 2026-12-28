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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`make setup-rebuild` tears down the CLI environment and rebuilds it from scratch. Run it when the image is stale, after big dependency or `Dockerfile` changes, or when [`make setup`](/cli/manage/setup) starts from a broken image.

{: .warning }
> It deletes this stack's volumes and every unused Docker image on the machine, not only SPLENT's. Data that lives only in a container volume is lost.

```bash
make setup-rebuild
```

```
⚠️  setup-rebuild is DESTRUCTIVE:
     • docker compose down -v   → deletes this stack's volumes
     • docker image prune -a -f → deletes ALL unused images on this machine
                                  (not just SPLENT, affects other projects)
   Continue? [y/N]
```

Anything but `y` or `yes` stops it with nothing changed.

---

## What it runs

1. [`env-prepare`](/cli/manage/env-prepare) and the host pre-flight.
2. `docker compose down -v --remove-orphans`
3. `docker image prune -a -f`
4. `docker compose build --no-cache`
5. `docker compose up -d --build`
6. The CLI shell, as [`make cli-enter`](/cli/manage/cli) opens it.

---

## Running it without the prompt

```bash
make setup-rebuild FORCE=1
```

`CI=1` does the same. Without a terminal to ask in, and without either variable, it refuses to run.

```
❌ setup-rebuild is destructive and there is no TTY to confirm.
   Re-run interactively, or force it with: make setup-rebuild FORCE=1
```
