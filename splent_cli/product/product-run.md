---
layout: default
title: product:run
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/run
nav_order: 3
---

# product:run
{: .no_toc }

Runs the product's entrypoint, `entrypoints/entrypoint.<env>.sh`, inside its web container. The entrypoint installs the features, applies the migrations and starts the server.

---

## Example

```bash
splent product:run --dev
```

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Run `entrypoint.dev.sh`. |
| `--prod` | Run `entrypoint.prod.sh` in the `product:up --prod` stack. |

Without either it uses `SPLENT_ENV`, and `dev` when that is unset.

---

## What it does

1. Checks that the entrypoint exists, or prints `Entrypoint not found: <path>` and exits 1.
2. Lists the running containers of the Compose project `<product>_<env>`, from `docker-compose.<env>.yml` or `docker-compose.yml`.
3. Picks the web container, the one whose service is `<product>_web` (dev) or `<product>_web_deploy` (prod), or else the one that mounts `/workspace`. It never takes the first container of the project, which could be the database.
4. Runs the entrypoint in it.
   ```
   docker exec -i <container> bash -lc "bash <entrypoint>"
   ```
5. In dev, waits for the server to answer HTTP on port 5000 in the container, once a second for up to 120 seconds, printing `waiting for the web server to answer...`. The dev entrypoint starts Flask in the background and returns at once, and the first start imports every feature. Any HTTP status counts, a 500 included.

## Special cases

- **The server does not answer in time.** It prints `The web server did not answer within 120s. Last lines of /var/log/entrypoint.log:` and the last 20 lines of that file, and exits 1. Flask writes there, not to the container's stdout, so `product:logs` would not show the cause.
- **The entrypoint fails.** It prints `Entrypoint failed (exit N).` and exits with that code, without waiting, so `product:derive` stops too.
- **No container running.** The entrypoint runs locally, with `No containers found, running locally (<env>)`.
- **Containers, but no web one.** `No web container found for <product> (<env>) among its running containers.`, exit 1.
- **`docker compose ps` fails.** `Failed to query running containers via 'docker compose ps'.`, with its exit code.
- **A deployment.** `--prod` only looks at `<product>_prod`. A deployment started with [`product:deploy`](/cli/product/deploy) already runs `entrypoint.prod.sh` as its command, so restart it with [`product:restart --prod`](/cli/product/restart).

## Requirements

- A selected product (`SPLENT_APP`) with `entrypoints/entrypoint.dev.sh` and `entrypoints/entrypoint.prod.sh`.
- Docker running.
