---
layout: default
title: product:containers
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/containers
nav_order: 9
---

# product:containers
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:containers` lists the containers of your product and its features, with their state, their ports and the URLs to open.

```bash
splent product:containers
```

```
my_first_app  [dev]

  SOURCE                             SERVICE                        STATUS         PORTS
  ──────────────────────────────────────────────────────────────────────────────────────────
  splent_feature_cache@v1.5.6        splent_feature_cache           running 6971→6379
  splent_feature_proxy@v1.0.0        splent_feature_proxy           running 671→80
  splent_feature_mailcatcher@v1.0.7  splent_feature_mailcatcher     running 1616→1025, 8616→8025
  my_first_app                       my_first_app_db                running 33651→3306
  my_first_app                       my_first_app_web               running 5591→5000

  Accessible services:
  ──────────────────────────────────────────────────────────────────────────────────────────
    splent_feature_proxy@v1.0.0   http://localhost:671
    Mailhog                       http://localhost:8616
    App                           http://localhost:5591

  Connection endpoints:
  ──────────────────────────────────────────────────────────────────────────────────────────
    Redis                         localhost:6971
    Mailhog SMTP                  localhost:1616
    MariaDB                       localhost:33651

  Port offset: +591
  crc32("my_first_app") % 1000 = 591

    SERVICE                    BASE  OFFSET    HOST  CONTAINER
    ─────────────────────────────────────────────────────────────
    splent_feature_cache       6380    +591    6971  → 6379
    ...
    my_first_app_web           5000    +591    5591  → 5000
```

| Section | Shows |
|---------|-------|
| Table | Each container, and the feature or product it comes from. Green is running or healthy, yellow starting or restarting, red exited or unhealthy |
| Accessible services | What you can open in a browser. `App` is Flask on 5000. Other services on 80, 443, 8080, 3000 or 4000 show under their own name or their source |
| Connection endpoints | Redis, MariaDB, PostgreSQL, MongoDB and SMTP, for a client on your machine |
| Port offset | How the product's [port offset](/foundations/port-offset) shifted each port. A dash marks a port that was not shifted |

---

## Listing a deployment

```bash
splent product:containers --prod
```

This lists `<product>_deploy`, from `deploy/docker-compose.yml` and `deploy/.env`. A product without that file is listed per stack, from the `prod` compose files.

---

## Reference

| Option | Description |
|--------|-------------|
| `--dev` | List the development stacks |
| `--prod` | List the deployment |

Without either, it reads `SPLENT_ENV` in the running `<product>_web` container, and takes `dev` when it gets no answer. It never detects a deployment by itself, so pass `--prod`. It needs a selected product (`SPLENT_APP`).

| Message | Meaning |
|---------|---------|
| `No containers found for <product> (<env>). Is it up?` | Nothing is running. Start it with [`product:up`](/cli/product/up) |
| `docker did not answer within 30s (...)` | The Docker daemon is stuck. Exits 1 |
| `docker not found. Install Docker and make sure it is on your PATH.` | No Docker here. Exits 1 |
