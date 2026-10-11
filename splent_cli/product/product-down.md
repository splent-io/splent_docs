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

Stops the active product and its features. Without a flag it stops production when production is running, and development otherwise.

---

## Example

```bash
splent product:down --dev       # Stop the dev environment
splent product:down --prod      # Stop the production deployment
splent product:down --prod --v  # Stop prod and remove volumes
splent product:down             # Auto-detect and stop whichever is running
```

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Stop development (`docker-compose.dev.yml` or `docker-compose.yml`). |
| `--prod` | Stop production, the deployment (project `<product>_deploy`) and the stacks `product:up --prod` started (`<product>_prod` and the features' `_prod` stacks). |
| `--v` | Also remove the volumes of the product and its features, after a confirmation. Spelled with two dashes. |

Without a flag, production counts as running when `<product>_deploy` or `<product>_prod` has a running container. The command then says `Production is running (<project>), so this stops production. Use --dev to stop development instead.`

---

## What it does

**Development.** It stops the product's stack (project `<product>_dev`), then every feature stack of `features` plus `features_dev`, each under this product's project name, so another product's containers are never touched. Each `docker compose down` uses `docker/.env` when it exists.

**Production.**

1. Stops the deployment as [`product:deploy`](/cli/product/deploy) started it, from `deploy/`.
   ```
   docker compose -p <product>_deploy --env-file deploy/.env -f deploy/docker-compose.yml down
   ```
   `--env-file` is passed only when `deploy/.env` exists. When `deploy/docker-compose.yml` does not exist and `docker/docker-compose.deploy.yml` does, it uses that file, with `docker/.env.deploy`.
2. Stops `<product>_prod` from `docker/docker-compose.prod.yml` (or `docker/docker-compose.yml`), and every feature of `features` plus `features_prod` as `<product>_<org>_<feature>_prod`, with `--env-file deploy/.env` when it exists.

With `--v` each stack runs `docker compose down -v` after one question, which names only the projects that exist.

```
Remove the volumes of the PRODUCTION deployment <product>_deploy and <product>_prod (database, uploads)?
Remove the volumes of the development stack <product>_dev and its feature stacks (database, uploads)?
```

## Special cases

- **A stack that does not stop.** It prints `<name>: 'docker compose down' failed (exit N).`, stops the others, then prints `N stack(s) did not stop: <names>.` and exits 1.
- **No production compose file.** `No production stack found for <product>: neither deploy/docker-compose.yml nor docker/docker-compose.prod.yml exists.` Nothing is stopped.
- **No `pyproject.toml`.** It prints `⚠️ pyproject.toml not found.` and stops only the product's own stack.

## Requirements

- A selected product (`SPLENT_APP`).
- Docker running, checked before anything stops.
