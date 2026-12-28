---
layout: default
title: make docker-up
parent: Manage
grand_parent: SPLENT CLI
permalink: /cli/manage/docker-up
nav_order: 3
---

# make docker-up
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`make docker-up` prepares the workspace `.env`, then starts the CLI container without entering it. Use it in a script, or to apply your changes to `docker-compose.yml`. [`make setup`](/cli/manage/setup) does the same and opens the shell.

```bash
make docker-up
```

```
🩺 SPLENT CLI pre-flight
  ...
✅ Pre-flight passed.

🐳 Starting containers...
🐳 Using UID=1000 GID=1000
```

---

## What it runs

1. `env-prepare` creates or repairs `../.env`.
2. The host pre-flight checks Docker, Compose, gitconfig, ssh and the whole `.env`.
3. `_drop-legacy-cli` moves a legacy CLI container and network into the `splent_cli` Compose project, only when `splent_cli_container` or `splent_network` belongs to another project. It prints `🧹 Moving the CLI container and network to the splent_cli Compose project...`. Nothing is lost, since the workspace is a bind mount. The network stays if running products use it.
4. It starts the stack with your UID and GID, so the files the container creates belong to you.

```
HOST_UID=<uid> HOST_GID=<gid> docker compose -f docker/docker-compose.yml up -d
```

---

## Running commands in the container

Pass `-u splent`. Without it `docker exec` runs as root, and the files the command writes belong to root.

```bash
docker exec -u splent -w /workspace splent_cli_container splent product:list
```
