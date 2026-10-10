---
layout: default
title: product:down
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/down
nav_order: 2
---

# product:down
{: .no_toc }

Stop the active product and its features using Docker Compose.

---

## Usage

```
splent product:down [--dev | --prod] [--v]
```

---

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Stop the development environment (uses `docker-compose.dev.yml` or `docker-compose.yml`). |
| `--prod` | Stop production. That is the deployment (`deploy/docker-compose.yml`, project `<product>_deploy`) and the stacks `product:up --prod` started (project `<product>_prod` and the features' `_prod` stacks). |
| `--v` | Remove volumes for the product and all its features (asks for confirmation). The flag is spelled with two dashes. |

If neither `--dev` nor `--prod` is provided, the command auto-detects which environment is running. If the deployment project `<product>_deploy` or the `product:up --prod` project `<product>_prod` has running containers, it stops production, otherwise the development environment.

---

## Description

This command does the following.

- In development, stops the product Docker Compose stack first (project `<product>_dev`).
- Then stops every feature stack of the environment (`features` plus `features_dev`), each under its per-product project, so another product's containers are never touched.
- Uses `docker compose down` for each component, with the product's merged env file (`docker/.env` in dev) when it exists.
- `--prod` first stops the deployment with `docker compose -p <product>_deploy --env-file deploy/.env -f deploy/docker-compose.yml down`, run in `deploy/` (the `--env-file` only when `deploy/.env` exists). This is the same Compose project, compose file and env file that [`product:deploy`](/cli/product/deploy) started it with. A product built before the deploy bundle has `docker/docker-compose.deploy.yml` instead, and a deployment not moved yet `docker/.env.deploy`, and those are used until the next `product:build` and `product:deploy`. It then stops the stacks `product:up --prod` started. That is `<product>_prod` from `docker/docker-compose.prod.yml` (or `docker/docker-compose.yml`), and every feature in `features` plus `features_prod` under `<product>_<org>_<feature>_prod`, all with `--env-file deploy/.env` when that file exists. When the product has neither compose file it prints `No production stack found for <product>: neither deploy/docker-compose.yml nor docker/docker-compose.prod.yml exists.` and stops nothing.
- If `--v` is provided, also removes volumes (`docker compose down -v`) after confirmation. In production `--v` asks `Remove the volumes of the PRODUCTION deployment <product>_deploy and <product>_prod (database, uploads)?` (only the projects that exist are named). In development it asks `Remove the volumes of the development stack <product>_dev and its feature stacks (database, uploads)?`. When production was auto-detected, it first prints `Production is running (<project>), so this stops production. Use --dev to stop development instead.`

If a `docker compose down` fails, the command prints `<name>: 'docker compose down' failed (exit N).` and keeps stopping the remaining stacks. It then prints `N stack(s) did not stop: <names>.` and exits 1.

---

## Examples

```bash
splent product:down --dev       # Stop the dev environment
splent product:down --prod      # Stop the production deployment
splent product:down --prod --v  # Stop prod and remove volumes
splent product:down             # Auto-detect and stop whichever is running
```

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- Docker installed and its daemon running (checked before anything is stopped).
- The product must contain `pyproject.toml` to find the feature stacks. Without it the command prints `⚠️ pyproject.toml not found.` and stops only the product's own stack.