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

Makes sure the workspace `.env` is right, then starts the CLI container without entering it. Use it in a script, or to apply the bind mounts again after editing `docker-compose.yml`.

---

## Example

```
make docker-up
```

---

## What it does

1. **`env-prepare`** creates or repairs `../.env`.
2. The host **pre-flight** checks Docker, Compose, gitconfig and ssh, and validates the whole `.env`.
3. **`_drop-legacy-cli`** acts only when `splent_cli_container` or `splent_network` belongs to a Compose project other than `splent_cli`. It prints `🧹 Moving the CLI container and network to the splent_cli Compose project...` and removes the container, which keeps no state since the workspace is a bind mount, so the next step recreates it. The network is recreated too, unless running products still use it.
4. Starts the stack, passing your UID and GID so the files the container creates belong to you, not `root`.
   ```
   HOST_UID=<uid> HOST_GID=<gid> docker compose -f docker/docker-compose.yml up -d
   ```

## See also

- [`make setup`](/cli/manage/setup). `docker-up`, then enter the shell
- [`make cli`](/cli/manage/cli). Enter a running container
