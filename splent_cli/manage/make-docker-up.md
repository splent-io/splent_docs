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

Ensure the `.env`, then start the CLI container.

---

## Usage

```
make docker-up
```

## What it does

1. **`env-prepare`** (prerequisite). Create or repair `../.env`.
2. Host **pre-flight**. Docker, Compose, gitconfig/ssh, and the full `.env`
   validation.
3. Moves a legacy CLI container and network to the `splent_cli` Compose
   project, if present. This only acts on a `splent_cli_container` or a
   `splent_network` left over from the old `docker` Compose project, and
   prints `🧹 Moving the CLI container and network to the splent_cli Compose project...`.
   The container is removed and recreated in the next step (it keeps no
   state, the workspace is a bind mount). The network is recreated too,
   unless running products still use it. Otherwise this step does nothing.
4. Starts the stack.

   ```
   HOST_UID=<uid> HOST_GID=<gid> docker compose -f docker/docker-compose.yml up -d
   ```

The host user's UID/GID are forwarded so files created inside the container are
owned by you, not `root`.

## When to use

To start (or restart) the container without entering it, e.g. in a script, or
to re-apply the bind-mounts after editing `docker-compose.yml`.

## Related

- [`make setup`](/cli/manage/setup). `docker-up` + enter the shell.
- [`make cli`](/cli/manage/cli). Enter an already-running container.
