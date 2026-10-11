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

Sets up the workspace and drops you into the CLI shell in one command. Run it the first time, or any time you want a clean, validated start. Every step is idempotent, so running it again is safe.

---

## Example

```
make setup
```

---

## What it does

1. [`env-prepare`](/cli/manage/env-prepare) creates `../.env` from the template when it is missing and repairs it.
2. [`docker-up`](/cli/manage/docker-up) runs the host pre-flight, `.env` checks included, then `docker compose up -d` with your host UID and GID.
3. [`cli-enter`](/cli/manage/cli) runs a quiet pre-flight on the container and opens the `splent` shell.

## See also

- [`make setup-rebuild`](/cli/manage/setup-rebuild) when the images are stale.
- [`make cli`](/cli/manage/cli) when the container is already built.
