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

## Introduction

`make setup` prepares the workspace and drops you into the CLI shell in one command. Run it the first time, or whenever you want a clean, checked start. Every step is safe to repeat.

```bash
make setup
```

```
🩺 SPLENT CLI pre-flight
  ...
✅ Pre-flight passed.

🐳 Starting containers...
🐳 Using UID=1000 GID=1000
🧠 Entering SPLENT CLI...
(detached) /workspace$
```

---

## What it runs

1. [`env-prepare`](/cli/manage/env-prepare) creates `../.env` from the template when it is missing, and repairs it.
2. [`docker-up`](/cli/manage/docker-up) runs the host pre-flight, `.env` checks included, then `docker compose up -d` with your UID and GID.
3. [`cli-enter`](/cli/manage/cli) runs a quiet pre-flight on the container and opens the `splent` shell.

---

## See also

- [`make setup-rebuild`](/cli/manage/setup-rebuild) when the images are stale.
- [`make cli`](/cli/manage/cli) when the container is already built.
