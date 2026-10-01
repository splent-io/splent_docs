---
layout: default
title: product:logs
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/logs
nav_order: 7
---

# product:logs
{: .no_toc }

Stream logs from the active product's Docker Compose services.

---

## Usage

```
splent product:logs [--dev] [--prod] [--tail N] [--no-follow] [--service SERVICE]
```

### Examples

Follow all logs (default).

```
splent product:logs
```

Show the last 100 lines and exit.

```
splent product:logs --tail 100 --no-follow
```

Follow logs from a specific service.

```
splent product:logs --service my_first_app_web
```

---

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Use the development Docker Compose file. |
| `--prod` | Use the production Docker Compose file. |
| `--tail N` | Number of lines to show from the end (defaults to 50). |
| `--no-follow` | Print a snapshot and exit instead of following. |
| `--service` | Restrict output to a specific service name. |

If neither `--dev` nor `--prod` is provided, `SPLENT_ENV` is used (defaults to `dev`).

---

## Description

Wraps `docker compose logs` for the active product's own stack (Compose project `<product>_<env>`, file `docker-compose.<env>.yml` or `docker-compose.yml`). Feature stacks are not included; use `docker logs <container>` for those (see [`product:containers`](/cli/product/containers) for the names). By default it follows new output (equivalent to `docker compose logs -f`). Press `Ctrl+C` to stop.

{: .note }
`--prod` reads the `<product>_prod` project of `docker-compose.prod.yml`. A deployment started with [`product:deploy`](/cli/product/deploy) runs under the `<product>_deploy` project instead; read its logs with `docker logs <product>_web_deploy`.

Use `--service` with a Compose service name (for example `<product>_web` or `<product>_db`) to limit output to one container when debugging a specific component.
