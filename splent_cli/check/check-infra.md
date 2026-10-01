---
layout: default
title: "check:infra"
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/infra
nav_order: 8
---

# check:infra

Validate Docker infrastructure declarations across all features and the product without starting any containers.

## Usage

```bash
splent check:infra
```

Needs an active product. Every compose file (the product's and each
declared feature's, for the current `SPLENT_ENV`) is read through the
product's merged `.env`, so the ports and names checked are the ones
Docker would really use.

## What it checks

### Ports
- **Declaration conflicts**. Fails when two services declare the same host port.
- **Running containers**. Warns if a declared port is already held by a
  running container of **another** stack. The product's own containers,
  and those of its feature stacks, are not conflicts: with the product up,
  every declared port is held by exactly the container meant to hold it.

### Services
- **Service name collisions**. Warns when multiple features define a service with the same name.
- **Container name collisions**. Fails if multiple features use the same `container_name`.

### Isolation
Checks each feature's compose file against the one-stack-per-product
rules, which never fail with one product and always fail the day a second
product of the same line runs beside it.

- `container_name` set (fail). Compose does not prefix it.
- A host port published literally instead of through a `${..._HOST_PORT}`
  variable (fail).
- A port variable that does not end in `_HOST_PORT`, so
  [`product:env`](/cli/product/env) will not offset it (warn), or one with
  no default in `docker/.env.example` (fail), or no `docker/.env.example`
  at all (fail).
- A writable bind mount to a host path (warn), or a named volume not
  declared under top-level `volumes:` (warn).
- An external network pinned to one name instead of
  `name: ${SPLENT_NETWORK:-splent_network}` (fail).

### Networks
- **External network availability**. Fails when a network declared `external: true` does not exist in Docker, and prints the `docker network create` command.

### Build contexts
- **Dockerfile existence**. Every service with a `build:` directive must point to a `Dockerfile` that exists.

### Health checks
- **Health check coverage**. Fails when a service `depends_on` another with `condition: service_healthy` and that one defines no `healthcheck`.

### Volumes
- **Volume name conflicts**. Warns when multiple features declare the same named volume.

## Output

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

Exit code is `1` when any check fails, warnings alone do not fail.

## Integration

- Part of [`splent doctor`](/cli/doctor) (Environment section).
- [`product:derive`](/cli/product/derive) runs its own port pre-flight
  with the same rule about the product's own containers.
- Can be run standalone at any time.

## See also

- [check:docker](/cli/check/docker). Docker daemon and Compose availability
- [check:features](/cli/check/features). Feature cache, symlinks, install state
- [product:derive](/cli/product/derive). Full derivation pipeline with pre-flight checks
