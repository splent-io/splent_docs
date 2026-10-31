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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`check:infra` checks the Docker declarations of your selected product and its features, without starting a container. Run it when ports clash, a service will not start, or before a second product of the same line runs beside the first.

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
  [WARN] Volume 'redis_data' declared by multiple features: cache, sessions_in_cache

  All passed with 1 warning(s) (8 checks OK).
```

Any failure exits 1. Warnings alone do not. [`splent doctor`](/cli/doctor) runs it in its Environment section.

---

## What it reads

It reads the product's compose file and each declared feature's for the current `SPLENT_ENV`, through `docker compose config` with the product's merged `.env`. So the ports and names it checks are the ones Docker would use.

A compose file Compose cannot read fails under **Compose files**, with Compose's own error. When no file can be read, the other sections print `Not checked, no compose file could be read`.

---

## Keeping one stack per product
{: #isolation }

Each feature that brings containers gets one stack per product. The **Isolation** section checks each feature's compose file as written, before Compose substitutes anything. These rules pass with one product and break the day a second product of the same line runs beside it.

| Finding | Level | What to do |
|---------|-------|------------|
| `container_name` is set | Fail | Remove it and let Compose name the container |
| A host port written literally | Fail | Publish it through `${<FEATURE>_HOST_PORT}`, such as `${INDEXER_HOST_PORT}` for `splent_feature_indexer@v1.2.3` |
| A port variable that does not end in `_HOST_PORT` | Warn | Rename it, so [`product:env`](/cli/product/env) offsets it per product |
| A port variable with no default in `docker/.env.example`, or no such file | Fail | Give it a default there |
| A writable bind mount to a host path | Warn | Use a named volume, or mount it read-only |
| A named volume missing from the top-level `volumes:` | Warn | Declare it |
| An external network pinned to one name | Fail | Write `name: ${SPLENT_NETWORK:-splent_network}` |

---

## When Docker cannot answer

The running-container check warns `Could not query docker for running containers: <error>`. The network check warns `Could not query docker for networks: <error>` and reports no network as missing.

With your product up, every declared port is held by the container meant to hold it, so nothing conflicts. [`product:derive`](/cli/product/derive) runs its own port check with the same rule.

---

## Reference

| Section | Finding | Level |
|---------|---------|-------|
| Ports | Two services declare the same host port | Fail |
| Ports | A declared port held by a running container of another stack | Warn |
| Services | Two features define a service with the same name | Warn |
| Services | Two features use the same `container_name` | Fail |
| Networks | An `external: true` network does not exist. It prints the `docker network create` command | Fail |
| Build contexts | A service's `build:` points to a `Dockerfile` that does not exist | Fail |
| Health checks | A service waits for another with `condition: service_healthy`, and that one has no `healthcheck` | Fail |
| Volumes | Two features declare the same named volume | Warn |

It needs a selected product (`SPLENT_APP`). See [`check:docker`](/cli/check/docker) for Docker itself.
