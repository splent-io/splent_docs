---
layout: default
title: product:up
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/up
nav_order: 1
---

# product:up
{: .no_toc }

Start the active product and all its declared features using Docker Compose.

---

# Development environment

## Start (dev)

```
splent product:up --dev
```

Uses these compose files, in order.

- `docker-compose.dev.yml` (preferred)
- `docker-compose.yml` (fallback)

---

# Production environment

## Start (prod)

```
splent product:up --prod
```


Uses these compose files, in order.

- `docker-compose.prod.yml` (preferred)
- `docker-compose.yml` (fallback)

`product:up --prod` runs the production image under a Compose project of its own, `<product>_prod`, from the product's `docker/docker-compose.prod.yml`. That is not the deployment. `product:build` plus `product:deploy` runs `<product>_deploy`, from the deploy bundle in `deploy/`. Both stacks use the same container names (`<product>_web_deploy`, `<product>_db_deploy`), so only one of them can run at a time. `splent product:down --prod` stops both.

---

# Description

This command does the following.

- Requires `--dev`, `--prod` or `SPLENT_ENV`. Only `dev` and `prod` are accepted (`SPLENT_ENV=production` counts as `prod`). Any other value exits 1 with `Unknown environment '<env>'. Use --dev or --prod, or set SPLENT_ENV to dev or prod.`
- Checks that Docker is installed and running, and that the product has a Docker Compose file. Without one it exits 1 with `No Docker Compose file found for <product> (<env>). Expected <product>/docker/docker-compose.<env>.yml or <product>/docker/docker-compose.yml.`
- Reads the declared features of the environment from the active product `pyproject.toml` (`features` plus `features_<env>`).
- Resolves the load order for all declared features, from the UVL constraints and the refinements (a refiner after its base), the order [`feature:order`](/cli/feature/order) shows. Without a UVL model the refinements still order the features. If the order cannot be resolved, the command prints `Could not resolve the feature load order:` (or `Could not resolve UVL load order from <uvl>:` when a model was found) with the reason, and starts the stacks in declared order.
- Launches each feature's Docker Compose stack **in that order** from the feature's `docker/` directory.
  - `<workspace>/<feature>/docker/` for an editable feature at the workspace root
  - `<workspace>/.splent_cache/features/<org>/<feature>@<version>/docker/` for a pinned feature (`name@version`). A pinned feature always resolves to the cache, even when a checkout of the same feature sits at the workspace root. Only when the cache entry is missing is the checkout used, with the warning `<feature>@<version> is not in .splent_cache, so the workspace checkout <feature> is used instead and may not match that version.` followed by `Run: splent product:resolve`.
- After each feature launch, **waits for its health checks to pass** (up to 60 seconds, then prints `timeout` and moves on) before starting the next feature. This ensures that dependent services (e.g., a mail feature that depends on redis) only start once their dependencies are healthy.
- Once every feature stack is up, writes the resolved environment into `<product>/docker/.env` as `SPLENT_ENV` (when that file exists), so a product that was deployed before returns cleanly to dev. This happens right before the product's own stack starts. A run that fails earlier, for example on a missing `pyproject.toml` (`pyproject.toml not found in product path.`), a missing compose file or a feature that fails to start, leaves the previous value untouched. The file is replaced atomically.
- Launches the product Docker Compose stack last from this directory.
  - `<workspace>/<product>/docker/`

Each stack is started with `docker compose up -d` under a compose project name of its own. For the product's own stack that name comes from the product and the environment; for a feature's stack it also carries the product, so two products of one line each get their own containers and their own volumes rather than sharing one set. Every stack, the product's and each feature's, is handed the product's merged env file (`docker/.env` in dev, `deploy/.env` in prod, or `docker/.env.deploy` for a deployment made before the deploy bundle that has not been moved yet). In prod that is how Compose interpolates the bind hosts and paths set in `deploy/.env`. Each feature stack also joins the product's network. The network is created here if it does not exist yet. The env file is not. When it is missing, the command prints a notice before starting anything, and the product and its feature stacks start without the product's values.

```
  docker/.env does not exist, so the product and its feature stacks start without this product's values: host ports fall back to whatever is free.
  Run: splent product:env --merge --dev
```

In prod the notice names `deploy/.env` and suggests `--merge --prod`. Run `splent product:env --merge --dev` (or `--merge --prod`) first. See [Features that run a server]({{ site.baseurl }}/foundations/feature-docker-services).

If a service does not define a health check, it is considered ready immediately after container creation.

Progress is shown per stack as it launches. A feature is shown by its package name, followed by `@<version>` when it is pinned. The product is shown by its name. `waiting...` appears for a feature that declares a health check.

```
    ⏳ splent_feature_redis@v1.5.6 waiting... ✓
    ⏳ splent_feature_nginx ✓
    ⏳ my_first_app ✓
```

A `✓` means the stack started (and is healthy, if it declares a health check). A `✗` means the stack failed to start, and the error details are printed under it. The remaining features are still launched, but the product is not. The command then prints `N service(s) failed to start: <names>` with `The product was not launched. Fix the failing services and retry.` and exits 1.

---

# Requirements

- A product must be selected (`SPLENT_APP` set).
- The product must contain `pyproject.toml`.
- Docker installed and its daemon running.
- The product must provide a Docker Compose file under its `docker/` directory (`docker-compose.<env>.yml` or `docker-compose.yml`). Without one the command exits 1. A feature only needs one when it brings a container of its own; features without a compose file are skipped.