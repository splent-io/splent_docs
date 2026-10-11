---
layout: default
title: product:port
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/port
nav_order: 8
---

# product:port
{: .no_toc }

Prints the URL and port where the active product is running, read from the port Docker actually published.

---

## Example

```bash
splent product:port
splent product:port --env prod
```

## Options

| Option | Description |
|--------|-------------|
| `--env dev\|prod` | The environment to inspect. Without it, `SPLENT_ENV` in `<product>/docker/.env`, and `dev` when unset. Both are normalised, so `production` is `prod`. |

---

## What it does

1. Loads `<product>/docker/.env` and resolves the environment.
2. Reads `docker-compose.<env>.yml`, or `docker-compose.yml` when there is none.
3. Finds the web service, `<product>_web` (or `<product>_web_deploy` in a production compose file), or else the first service whose name contains the product name.
4. Reads the published ports with `docker ps`, matching the container by its exact name, so a deployment running next to the dev stack does not report its port. With several ports it takes the one mapped to `5000`, the app port.
5. Prints the URL. The host is `10.10.10.10` when the workspace has a `.vagrant` directory, and `localhost` otherwise.

## Requirements

- A selected product (`SPLENT_APP`), with `<product>/docker/.env`.
- The product running, with published ports.
