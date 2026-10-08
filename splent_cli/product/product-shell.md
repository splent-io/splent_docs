---
layout: default
title: product:shell
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/shell
nav_order: 5
---

# product:shell
{: .no_toc }

Open an interactive shell inside the active product's main container.

---

## Usage

```
splent product:shell [--dev] [--prod] [--service SERVICE] [--cmd CMD]
```

### Examples

Open an interactive bash shell.

```
splent product:shell
```

Run a one-off command without an interactive shell.

```
splent product:shell --cmd "splent db:status"
```

Open a shell in a specific service.

```
splent product:shell --service my_first_app_db
```

---

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Use the development Docker Compose file. |
| `--prod` | Use the production Docker Compose file. |
| `--service` | Target a specific service by name instead of the main container. |
| `--cmd` | Run a single command and exit instead of opening an interactive shell. |

If neither `--dev` nor `--prod` is provided, `SPLENT_ENV` is used (defaults to `dev`).

---

## Description

Identifies the main product container as the one with `/workspace` mounted and opens `bash` inside it (falls back to `sh` if `bash` is not available). Use `--service` to target a different container of the product stack by its Docker Compose service name (for example `<product>_db`).

The command looks in the product's own Compose project, `<product>_<env>`. A deployment started with [`product:deploy`](/cli/product/deploy) runs under `<product>_deploy` and its web container mounts nothing, so that lookup cannot see it. With `--prod`, when no container of `<product>_prod` is found, the command falls back to the running `<product>_web_deploy` container, so `splent product:shell --prod` reaches the deployment. `--service` has no such fallback. It runs `docker compose exec` against `<product>_prod`, so for another container of the deployment use `docker exec -it <container> bash`.

Use `--cmd` to run automation or one-off tasks without an interactive session.
