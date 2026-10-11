---
layout: default
title: check:docker
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/docker
nav_order: 3
---

# check:docker
{: .no_toc }

Checks that Docker and Docker Compose are installed and that the daemon answers. Run it first when `product:up` or `product:clean` fails on Docker.

---

## Example

```
splent check:docker
```

```
🐳 Docker Check

[✔] Docker installed  —  Docker version 26.1.4, build 5650f9b
[✔] Docker Compose available  —  Docker Compose version v2.27.1
[✔] Docker daemon is running
[✔] Docker socket accessible  —  3 container(s) running

✅ Docker environment OK.
```

---

## What it does

1. **Docker binary.** `docker` is on the `PATH`, and its version.
2. **Docker Compose.** `docker compose version`. With only the standalone `docker-compose` binary it passes with a warning.
3. **Daemon.** `docker info` answers.
4. **Socket access.** `docker ps` works for the current user, and how many containers run.

Any failed check exits 1. When the daemon answers but the socket check fails, add your user to the `docker` group or start Docker Desktop.
