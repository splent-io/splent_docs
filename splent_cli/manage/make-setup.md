---
layout: default
title: make setup
parent: Manage
grand_parent: SPLENT CLI
permalink: /cli/manage/setup
nav_order: 1
---

# make setup
{: .no_toc }

Full first-time setup in a single command.

---

## Usage

```
make setup
```

## What it does

Runs the whole lifecycle in order.

1. **`env-prepare`**. Create `../.env` from the template (if missing) and
   repair it ([`fix-workdir`](/cli/manage/fix-workdir) + [`fix-app`](/cli/manage/fix-app)).
2. **`docker-up`**. Host pre-flight (including the `.env` validation), then
   `docker compose up -d` with your host UID/GID forwarded.
3. **`cli-enter`**. A quiet pre-flight on the container, then drop into the
   `splent` shell.

By the time you reach the prompt, the `.env` is guaranteed correct and the
container is verified.

## When to use

The first time you set up the workspace, or any time you want a clean,
validated start. Safe to run repeatedly. Every step is idempotent.

## Related

- [`make setup-rebuild`](/cli/manage/setup-rebuild). When images are stale.
- [`make cli`](/cli/manage/cli). When the container is already built.
