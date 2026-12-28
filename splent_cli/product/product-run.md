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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:run` runs your product's entrypoint in its web container. The entrypoint installs the features, applies the migrations and starts the server. [`product:derive`](/cli/product/derive) runs it for you after `product:up`.

```bash
splent product:run --dev
```

```
  ...
  ok [05_0_start_app_dev] (0s)

  entrypoint finished
  waiting for the web server to answer...
```

In development it waits up to 120 seconds for the server to answer on port 5000 in the container. Any HTTP status counts, a 500 included.

---

## When the server does not come up

```
  The web server did not answer within 120s. Last lines of /var/log/entrypoint.log:
```

The last 20 lines of that log follow, and the command exits 1. Look there for the cause, since `product:logs` does not show it.

When the entrypoint itself fails, for example in a migration, the command prints `Entrypoint failed (exit N).` and exits with that code.

---

## Reference

| Option | Description |
|--------|-------------|
| `--dev` | Run `entrypoints/entrypoint.dev.sh` |
| `--prod` | Run `entrypoints/entrypoint.prod.sh` in the stack `product:up --prod` started |

Without either, it uses `SPLENT_ENV`, and `dev` when that is unset. A deployment of [`product:deploy`](/cli/product/deploy) runs the production entrypoint by itself. Restart it with [`product:restart --prod`](/cli/product/restart).

It needs a selected product (`SPLENT_APP`) and Docker running.

| Message | Meaning |
|---------|---------|
| `Entrypoint not found: <path>` | The product has no entrypoint for that environment |
| `No web container found for <product> (<env>) among its running containers.` | Start it with `splent product:up` |
| `No containers found, running locally (<env>)` | Nothing runs, so the entrypoint runs where the CLI is |
| `Failed to query running containers via 'docker compose ps'.` | Exits with Compose's code |

The web container is the service `<product>_web` (dev) or `<product>_web_deploy` (prod), or else the one that mounts `/workspace`.
