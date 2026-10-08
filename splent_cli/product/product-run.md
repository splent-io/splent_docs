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

1. Detects the Docker Compose project for the selected product.
2. Locates the container belonging to that project.
3. Identifies the container that mounts `/workspace` (preferred; otherwise the first container of the project).
4. Executes the entrypoint inside that container using the following command.

```
docker exec
```


In dev, after the entrypoint returns, the command waits for the web server to answer HTTP on port 5000 inside the container, polling once per second for up to 120 seconds. The dev entrypoint starts Flask in the background and returns at once, and the first start imports every feature, hence the generous limit. Any HTTP status counts as an answer, a 500 included. While waiting it prints `waiting for the web server to answer...`. If the server has not answered when the limit is reached, the command prints `The web server did not answer within 120s. Last lines of /var/log/entrypoint.log:` followed by the last 20 lines of that file, because Flask writes there and not to the container's stdout, so `product:logs` would not show the cause.

If no container is running, the entrypoint is executed **locally** (`No containers found, running locally (<env>)`).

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