---
layout: default
title: product:status
parent: Working with products
grand_parent: SPLENT CLI
permalink: /cli/product/status
nav_order: 11
---

# product:status
{: .no_toc }

Show Docker container status for the active product **and all its features**.

---

## Usage

```
splent product:status [--dev] [--prod]
```

## Example output

```
sample_splent_app  [dev]

  SOURCE                        SERVICE                        STATUS         PORTS
  ─────────────────────────────────────────────────────────────────────────────────────────
  splent_feature_redis@v1.2.7   splent_feature_redis           running        6380→6379
  splent_feature_mail@v1.2.7    splent_feature_mail_mailhog    running        1025→1025, 8025→8025
  sample_splent_app             sample_splent_app_db           running        33329→3306
  sample_splent_app             sample_splent_app_web          running        5269→5000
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

---

## See also

- [product:up](/cli/product/up) — Start containers
- [product:down](/cli/product/down) — Stop containers
- [product:logs](/cli/product/logs) — Tail container logs
- [product:port](/cli/product/port) — Show product URL and port
