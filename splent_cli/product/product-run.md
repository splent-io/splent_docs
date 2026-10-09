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

Execute the product entrypoint inside the main container.

---

# Development environment

## Run (dev)

```
splent product:run --dev
```

If no flag is provided, `SPLENT_ENV` is used, and **dev** when it is not set.

---

# Production environment

## Run (prod)

```
splent product:run --prod
```

---

# Description

This command executes the product entrypoint script inside the main Docker container of the active product.

The following entrypoint is executed.

```
<product>/entrypoints/entrypoint.<env>.sh
```


Where `<env>` is one of the following.

- `dev`
- `prod`

The command does the following.

1. Checks that the entrypoint exists. Otherwise it prints `Entrypoint not found: <path>` and exits 1.
2. Lists the running containers of the product's Compose project, `<product>_<env>` (Docker must be installed and running). If `docker compose ps` fails, it prints `Failed to query running containers via 'docker compose ps'.` and exits with its code.
3. Picks the product's web container. That is the one whose Compose service is `<product>_web` (dev) or `<product>_web_deploy` (prod), otherwise the one that mounts `/workspace`. It never falls back to the first container of the project, which could be the database. If containers are running but none of them is the web one, it prints `No web container found for <product> (<env>) among its running containers.` and exits 1.
4. Executes the entrypoint inside that container using the following command.

```
docker exec -i <container> bash -lc "bash <entrypoint>"
```


In dev, after the entrypoint returns, the command waits for the web server to answer HTTP on port 5000 inside the container, polling once per second for up to 120 seconds. The dev entrypoint starts Flask in the background and returns at once, and the first start imports every feature, hence the generous limit. Any HTTP status counts as an answer, a 500 included. While waiting it prints `waiting for the web server to answer...`. If the server has not answered when the limit is reached, the command prints the error `The web server did not answer within 120s. Last lines of /var/log/entrypoint.log:` followed by the last 20 lines of that file, and exits 1. Flask writes to that file and not to the container's stdout, so `product:logs` would not show the cause.

When the entrypoint fails, the command prints `Entrypoint failed (exit N).` and exits with that code, without waiting for the server, so `product:derive` stops there too. The same applies when the entrypoint runs locally.

If no container is running, the entrypoint is executed **locally** (`No containers found, running locally (<env>)`).

`--prod` looks only at `<product>_prod`, the stack `product:up --prod` starts. A deployment started with [`product:deploy`](/cli/product/deploy) runs under `<product>_deploy`, which this lookup does not see. Its web container already runs `entrypoint.prod.sh` as its command, so restart it with [`product:restart --prod`](/cli/product/restart) instead.

---

# Compose file resolution

Compose files are resolved in this order.

1. `docker-compose.<env>.yml`
2. `docker-compose.yml`


---

# Requirements

- A product must be selected.

```
splent product:select <product>
```

- The product must provide the following.

```
entrypoints/entrypoint.dev.sh
entrypoints/entrypoint.prod.sh
```

inside the product directory.