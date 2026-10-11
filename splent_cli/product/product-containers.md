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

Shows the containers of the active product **and of all its features**, with their state, their ports, the URLs you can open and how the [port offset](/foundations/port-offset) shifted each port.

---

## Example

```bash
splent product:containers
```

```
my_first_app  [dev]

  SOURCE                             SERVICE                        STATUS         PORTS
  ──────────────────────────────────────────────────────────────────────────────────────────
  splent_feature_redis@v1.5.6        splent_feature_redis           running 6971→6379
  splent_feature_nginx@v1.0.0        splent_feature_nginx           running 671→80
  splent_feature_phpmyadmin@v1.0.0   splent_feature_phpmyadmin      running 8672→80
  splent_feature_mailhog@v1.0.7      splent_feature_mailhog         running 1616→1025, 8616→8025
  my_first_app                       my_first_app_db                running 33651→3306
  my_first_app                       my_first_app_web               running 5591→5000

  Accessible services:
  ──────────────────────────────────────────────────────────────────────────────────────────
    Nginx                         http://localhost:671
    phpMyAdmin                    http://localhost:8672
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
    splent_feature_redis       6380    +591    6971  → 6379
    splent_feature_nginx         80    +591     671  → 80
    splent_feature_phpmyadmin  8081    +591    8672  → 80
    splent_feature_mailhog     1025    +591    1616  → 1025
    splent_feature_mailhog     8025    +591    8616  → 8025
    my_first_app_db           33060    +591   33651  → 3306
    my_first_app_web           5000    +591    5591  → 5000
```

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Use the development Compose files. |
| `--prod` | List the deployment. |

Without either, it asks the running dev web container (`docker exec <product>_web printenv SPLENT_ENV`, normalised, so `production` is `prod`). It takes `dev` when that container is not running, does not answer in 3 seconds, or gives neither `dev` nor `prod`. The probe never looks at a deployment's `<product>_web_deploy`, so pass `--prod` to list one.

---

## What it does

1. Checks that Docker is running.
2. Finds the containers. In dev each feature is its own Compose project, so it runs `docker compose ps` on each feature's compose file, then on the product's. With `--prod` it reads the deploy bundle's `deploy/docker-compose.yml` (project `<product>_deploy`, env file `deploy/.env`), or `docker/docker-compose.deploy.yml` when the product has that file instead, and labels a service that starts with `splent_feature_` with that name and any other with the product name. With neither file it looks per stack, as in dev, with the `prod` compose files.
3. Prints the table, then the URLs and endpoints, then the port offset.

| Section | Shows |
|---------|-------|
| Table | `SOURCE` (the feature or the product), `SERVICE`, `STATUS` in green (running, healthy), yellow (starting, restarting) or red (exited, unhealthy), and `PORTS`, each mapping once even when Docker reports it for IPv4 and IPv6 |
| Accessible services | HTTP services you can open in a browser (Flask on 5000, Mailhog's UI on 8025, Nginx and phpMyAdmin on 80) as `http://localhost:PORT` |
| Connection endpoints | Other services (Redis, MariaDB, SMTP) as `localhost:PORT`, for database clients and the like |
| Port offset | `crc32(<product>) % 1000`, and for each port `BASE` (the host port minus the offset), `OFFSET`, `HOST` and `CONTAINER`. `OFFSET` is `—` when the host port is not larger than the offset, since it cannot have been shifted |

## Special cases

- **Docker does not answer.** Each `docker compose ps` has 30 seconds. Past that it exits 1 with `docker did not answer within 30s ('docker compose ps' for <project>). Is the Docker daemon stuck?`
- **No Docker.** `docker not found. Install Docker and make sure it is on your PATH.`
- **Nothing running.** `No containers found for <product> (<env>). Is it up?`

## See also

- [`product:up`](/cli/product/up) and [`product:down`](/cli/product/down) start and stop the containers.
- [`product:logs`](/cli/product/logs) follows their logs.
- [`product:port`](/cli/product/port) shows the product's URL.
