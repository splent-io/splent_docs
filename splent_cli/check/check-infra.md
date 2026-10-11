---
layout: default
title: "check:infra"
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/infra
nav_order: 8
---

# check:infra
{: .no_toc }

Checks the Docker declarations of the active product and its features without starting a container. Every compose file, the product's and each declared feature's for the current `SPLENT_ENV`, is read through the product's merged `.env`, so the ports and names it checks are the ones Docker would use.

---

## Example

```bash
splent check:infra
```

```
  Infrastructure check

  Ports
  [OK] No port conflicts (4 ports declared)
  [OK] No conflicts with running containers

  Services
  [OK] No service name collisions (4 services)
  [OK] No container name collisions (0 named containers)

  Isolation
  [OK] 3 feature stack(s) isolate per product

  Networks
  [OK] Network 'splent_network' exists

  Build contexts
  [OK] my_first_app/web: Dockerfile found

  Health checks
  [OK] 2 service(s) with health checks

  Volumes
  [WARN] Volume 'redis_data' declared by multiple features: redis, session_redis

  All passed with 1 warning(s) (8 checks OK).
```

Any failure exits 1. Warnings alone do not.

---

## What it checks

| Section | Finding | Level |
|---------|---------|-------|
| Compose files | A compose file `docker compose` cannot read (no docker CLI, invalid YAML, a required variable with no value), as `[FAIL] <label>: docker compose could not read <path>: <error>`. The section appears only then | Fail |
| Ports | Two services declare the same host port | Fail |
| Ports | A declared port held by a running container of another stack. The product's own containers and its feature stacks' are not conflicts | Warn |
| Services | Two features define a service with the same name | Warn |
| Services | Two features use the same `container_name` | Fail |
| Isolation | A feature's compose file breaks a one-stack-per-product rule (below) | Fail or warn |
| Networks | A network declared `external: true` does not exist. It prints the `docker network create` command | Fail |
| Build contexts | A service with `build:` points to a `Dockerfile` that does not exist | Fail |
| Health checks | A service `depends_on` another with `condition: service_healthy`, and that one defines no `healthcheck` | Fail |
| Volumes | Two features declare the same named volume | Warn |

### Isolation

Breaking these rules goes unnoticed with one product, and breaks the day a second product of the same line runs beside it.

| Finding | Level |
|---------|-------|
| `container_name` set, which Compose does not prefix | Fail |
| A host port published literally instead of through a `${..._HOST_PORT}` variable. The suggested variable comes from the short feature name without its version, `${ELASTICSEARCH_HOST_PORT}` for `splent_feature_elasticsearch@v1.2.3` | Fail |
| A port variable that does not end in `_HOST_PORT`, so [`product:env`](/cli/product/env) does not offset it | Warn |
| A port variable with no default in `docker/.env.example`, or no `docker/.env.example` at all | Fail |
| A writable bind mount to a host path, or a named volume not declared under top-level `volumes:` | Warn |
| An external network pinned to one name instead of `name: ${SPLENT_NETWORK:-splent_network}` | Fail |

## Special cases

- **No compose file could be read.** The sections that depend on them print `Not checked, no compose file could be read`, and the run exits 1.
- **Docker cannot be queried.** The running-container check warns with `[WARN] Could not query docker for running containers: <error>`. The network check warns with `[WARN] Could not query docker for networks: <error>` and reports no network as missing.
- **The product is up.** Every declared port is held by the container meant to hold it, so nothing conflicts. [`product:derive`](/cli/product/derive) runs its own port pre-flight with the same rule.

## Requirements

- An active product.

## See also

- [check:docker](/cli/check/docker). Docker daemon and Compose availability
- [splent doctor](/cli/doctor). Runs this check in its Environment section
