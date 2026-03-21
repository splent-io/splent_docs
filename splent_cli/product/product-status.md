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

Show the Docker container status for the active product.

---

## Usage

```
splent product:status [--dev] [--prod]
```

### Example output

```
sample_splent_app  [dev]

  SERVICE                              STATUS                   PORTS
  ────────────────────────────────────────────────────────────────────────
  web                                  running                  5000→5000
  db                                   running (healthy)        3306→3306
  redis                                running                  6379→6379
  worker                               exited (1)               —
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

Runs `docker compose ps` for the active product's Docker Compose project and displays each service with its current state. Status is colour-coded:

- Green — running / healthy
- Yellow — starting / restarting
- Red — exited / stopped / unhealthy

Use `product:logs` to inspect output from a specific service, or `product:up` to start stopped containers.
