---
layout: default
title: product:build
parent: Product Release & Deploy
grand_parent: SPLENT CLI
permalink: /cli/product/build
nav_order: 1
---

# product:build
{: .no_toc }

Build deployment artifacts (`.env.deploy.example` and `docker-compose.deploy.yml`) by merging the product and its features.

---

## Usage

```
splent product:build [--no-image]
```

## Options

| Option | Description |
|--------|-------------|
| `--no-image` | Skip building the Docker image. Only generate the compose and env files. |


---

## Pre-flight checks

Before generating any artifacts, `product:build` runs the same validation checks as `product:derive`:

1. **product:validate** — verifies the feature selection is satisfiable under the UVL model.
2. **feature:diff** — verifies no ERROR-level conflicts between feature contracts.

If any check fails, the build is aborted. Use `--skip-preflight` (internal flag, used by `product:derive` to avoid double-checking) to bypass.

---

## Description

This command generates two deployment-oriented files inside the product `docker/` directory:

1. `.env.deploy.example`  
   Merges environment variables from:
   - the product (`.env.prod.example` preferred, otherwise `.env.example`)
   - all feature docker directories (`.env.prod.example` preferred, otherwise `.env.example`)

   When merging, later values override earlier ones (features can override product keys).

2. `docker-compose.deploy.yml`
   Merges Compose definitions from:
   - the product (`docker-compose.prod.yml` preferred, otherwise `docker-compose.yml`)
   - all feature docker directories (`docker-compose.prod.yml` preferred, otherwise `docker-compose.yml`)

   When merging:
   - `services`: product overrides same-named feature services. **A warning is shown when a feature service name collides with an existing one.**
   - `networks` and `volumes`: dictionaries are merged
   - **Port conflicts**: the command warns if two services expose the same host port in the merged compose file.

The result is a single deploy-ready compose file and a single deploy-ready env template.

---

## Output files

Created under:

```
<product>/docker/
```


Files:

- `.env.deploy.example`
- `docker-compose.deploy.yml`

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- The product must include a `docker/` directory.
- Features are read from `pyproject.toml` (not from filesystem glob). Only features declared in `[tool.splent].features` are included in the build.