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
product:select <name>  →  set the active product
product:configure      →  choose the features (optional)
product:derive --dev   →  validate, resolve, generate env, start and run
product:logs           →  follow container output
product:shell          →  open a shell in the main container
product:down           →  stop all services
```

`product:derive --dev` runs the setup steps for you. You can also run them one by one.

```
product:resolve                     →  clone and link all declared features
product:env --generate --all --dev  →  generate the .env files
product:env --merge --dev           →  merge them into the product .env
product:up --dev                    →  start Docker Compose services
product:run --dev                   →  execute the entrypoint inside the container
```

Every command above works on the selected product. Do not run `product:deselect` in the middle of this workflow. Without a selected product these commands stop with `SPLENT_APP not set`. You need detached mode (`product:deselect`) only before `product:create` and the `spl:*` commands, except `spl:pin`, which works on the selected product.

---

## Environments

Most product commands accept `--dev` or `--prod`. If neither is provided, `SPLENT_ENV` is used, and `dev` when it is not set either. Three commands do not fall back to `dev`. `product:env` and `product:derive` require `--dev` or `--prod`, and `product:up` requires one of them or `SPLENT_ENV`. Each environment maps to a separate Docker Compose file.

```
docker/docker-compose.dev.yml
docker/docker-compose.prod.yml
```

Most commands read `SPLENT_ENV` the way the framework reads it. Case and surrounding spaces do not matter, and `development`, `production` and `testing` mean `dev`, `prod` and `test`. `product:validate`, `product:test`, `product:config` and `product:routes` still read it literally, so use `dev`, `prod` or `test` with them.

In production a product runs as a deployment (`product:build` plus `product:deploy`, Compose project `<product>_deploy`). `--prod` on `product:up` starts a different stack, `<product>_prod`, from `docker-compose.prod.yml`, with the same container names. `product:down --prod` stops both. `product:shell --prod` and `product:restart --prod` look in `<product>_prod` first and then fall back to the deployment's `<product>_web_deploy` container.

---

## Command sections

| Section | Description |
|---------|-------------|
| [Product Setup](/cli/product/setup) | Create, select, configure, and derive products |
| [Product Runtime](/cli/product/runtime) | Start, stop, monitor, and interact with a live product |
| [Product Inspection](/cli/product/inspection) | Understand config, routes, signals, validation, and health |
| [Product Release & Deploy](/cli/product/releasing) | Build, deploy, and release products |
