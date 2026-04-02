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

Show Docker container status for the active product **and all its features**.

---

## Usage

```
splent product:containers [--dev] [--prod]
```

## Example output

```
my_first_app  [dev]

  SOURCE                   SERVICE                        STATUS         PORTS
  ────────────────────────────────────────────────────────────────────────────────
  splent_feature_redis     splent_feature_redis           running        6971→6379
  splent_feature_mailhog   splent_feature_mailhog         running        1616→1025, 8616→8025
  my_first_app             my_first_app_db                running        33651→3306
  my_first_app             my_first_app_web               running        5591→5000

  Accessible services:
  ────────────────────────────────────────────────────────────────────────────────
    Mailhog              http://localhost:8616
    App                  http://localhost:5591
```

---

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Use the development Docker Compose file. |
| `--prod` | Use the production Docker Compose file. |

If neither flag is provided, `SPLENT_ENV` is used (defaults to `dev`).

---

## Description

Collects container status from **all Docker Compose projects** in the product:

1. **Feature containers** — reads `[tool.splent].features` (+ env-specific) from `pyproject.toml`, resolves each feature's `docker/docker-compose.yml`, and queries its containers.
2. **Product containers** — queries the product's own `docker/docker-compose.{env}.yml`.

Each container is shown with:

| Column | Description |
|--------|-------------|
| **SOURCE** | Which feature or the product name — tells you where the container comes from |
| **SERVICE** | Docker Compose service name |
| **STATUS** | Container state, colour-coded |
| **PORTS** | Host→container port mappings |

### Status colours

- **Green** — running / healthy
- **Yellow** — starting / restarting
- **Red** — exited / stopped / unhealthy

### Accessible services

At the bottom, the command lists services that are accessible via a web browser. It detects HTTP ports (Flask on 5000, Mailhog UI on 8025, etc.) and shows their `http://localhost:PORT` URLs. Non-HTTP services (databases, Redis, SMTP) are excluded.

---

## See also

- [product:up](/cli/product/up) — Start containers
- [product:down](/cli/product/down) — Stop containers
- [product:logs](/cli/product/logs) — Tail container logs
- [product:port](/cli/product/port) — Show product URL and port
