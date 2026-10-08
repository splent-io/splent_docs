---
layout: default
title: Products Overview
parent: SPLENT CLI
permalink: /cli/product
nav_order: 7
---

# Working with products

In SPLENT, a **product** is a Flask application that composes one or more features. A product declares its features in `pyproject.toml`, manages its own Docker configuration, database, and deployment pipeline, and can be derived from a UVL variability model.

---

## Product structure

```
my_product/
├── pyproject.toml          ← declares features, version, metadata
├── src/my_product/         ← application source
├── docker/                 ← docker-compose files per environment
├── entrypoints/            ← entrypoint scripts (dev/prod)
└── features/               ← symlinks to the features it uses
```

Features are not copied into the product. Pinned features are symlinked from `.splent_cache/features/`, editable ones from the workspace root, and both are installed as editable pip packages. The UVL variability model is not stored in the product either. `[tool.splent].spl` names the SPL and `[tool.splent.spl_model]` pins its DOI on UVLHub (see [`spl:pin`](/cli/spl/pin)). Legacy products may still carry a `uvl/` directory.

---

## Declaring features

Features are declared in `[tool.splent].features`.

```toml
[tool.splent]
features = [
    "splent-io/splent_feature_auth@v1.2.7",
    "splent-io/splent_feature_redis@v1.2.7",
    "splent-io/splent_feature_mail@v1.2.7",
]
```

Environment-specific features go in `features_dev` and `features_prod`. Run `product:resolve` to clone any missing features from the forge and create their symlinks.

---

## Typical development workflow

```
product:select   →  set the active product
product:deselect →  enter detached mode
product:resolve  →  clone & link all declared features
product:env      →  generate and merge .env files
product:up       →  start Docker Compose services
product:run      →  execute the entrypoint inside the container
product:logs     →  follow container output
product:shell    →  open a shell in the main container
product:down     →  stop all services
```

---

## Environments

Most product commands accept `--dev` or `--prod`. If neither is provided, `SPLENT_ENV` is used, and `dev` when it is not set either. Three commands do not fall back to `dev`: `product:env` and `product:derive` require `--dev` or `--prod`, and `product:up` requires one of them or `SPLENT_ENV`. Each environment maps to a separate Docker Compose file.

```
docker/docker-compose.dev.yml
docker/docker-compose.prod.yml
```

---

## Command sections

| Section | Description |
|---------|-------------|
| [Product Setup](/cli/product/setup) | Create, select, configure, and derive products |
| [Product Runtime](/cli/product/runtime) | Start, stop, monitor, and interact with a live product |
| [Product Inspection](/cli/product/inspection) | Understand config, routes, signals, validation, and health |
| [Product Release & Deploy](/cli/product/releasing) | Build, deploy, and release products |
