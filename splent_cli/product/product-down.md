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
| `--prod` | Stop the production deployment (`docker-compose.deploy.yml`). |
| `--v` | Remove volumes for the product and all its features (asks for confirmation). The flag is spelled with two dashes. |

If neither `--dev` nor `--prod` is provided, the command auto-detects which environment is currently running. If the deployment project has running containers it stops the deployment, otherwise the development environment.

---

## Description

This command does the following.

- Stops the product Docker Compose stack first (project `<product>_dev`).
- Then stops all declared feature stacks, each under its per-product project, so another product's containers are never touched.
- Uses `docker compose down` for each component.
- `--prod` stops the deployment under the same Compose project and env file that [`product:deploy`](/cli/product/deploy) started it with: `docker compose -p <product>_deploy --env-file docker/.env.deploy -f docker/docker-compose.deploy.yml down` (the `--env-file` is passed only when `.env.deploy` exists).
- If `--v` is provided, also removes volumes (`docker compose down -v`) after confirmation.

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
- The product must contain `pyproject.toml` (to find the feature stacks in `--dev` mode).