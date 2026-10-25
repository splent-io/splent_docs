---
layout: default
title: Products Overview
parent: SPLENT CLI
permalink: /cli/product
nav_order: 7
---

# Working with products

A **product** is a Flask application made of features. It declares them in `pyproject.toml`, has its own Docker setup, database and deployment, and can be derived from a UVL variability model.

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

Features are not copied into the product. Pinned features are symlinked from `.splent_cache/features/`, editable ones from the workspace root, and both are installed as editable pip packages. The UVL model is not in the product either. `[tool.splent].spl` names the SPL and `[tool.splent.spl_model]` pins its DOI on UVLHub (see [`spl:pin`](/cli/spl/pin)).

---

## Declaring features

Declare features in `[tool.splent].features`.

```toml
[tool.splent]
features = [
    "splent-io/splent_feature_notes@v1.2.7",
    "splent-io/splent_feature_cache@v1.2.7",
    "splent-io/splent_feature_mailer@v1.2.7",
]
```

Features for one environment go in `features_dev` and `features_prod`. [`product:resolve`](/cli/product/resolve) clones the missing ones from the forge and links them.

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

`product:derive --dev` runs these setup steps for you, and you can run them one by one.

```
product:resolve                     →  clone and link all declared features
product:env --generate --all --dev  →  generate the .env files
product:env --merge --dev           →  merge them into the product .env
product:up --dev                    →  start Docker Compose services
product:run --dev                   →  execute the entrypoint inside the container
```

Every command above works on the selected product and stops with `SPLENT_APP not set` without one. `SPLENT_APP=<name> splent <command>` runs one command on another product and leaves the selection alone (see [Another product for one command](/cli/product/select#another-product-for-one-command)). Detached mode (`product:deselect`) is only for `product:create` and the `spl:*` commands, except `spl:pin`, which works on the selected product, and `spl:publish`, which runs either way.

---

## Environments

Most product commands accept `--dev` or `--prod`. Without either they use `SPLENT_ENV`, and `dev` when that is unset too. `product:env` and `product:derive` require `--dev` or `--prod`, and `product:up` requires one of them or `SPLENT_ENV`. Each environment has its own Compose file.

```
docker/docker-compose.dev.yml
docker/docker-compose.prod.yml
```

Most commands read `SPLENT_ENV` as the framework does. Case and surrounding spaces do not matter, and `development`, `production` and `testing` mean `dev`, `prod` and `test`. `product:validate`, `product:test`, `product:config` and `product:routes` read it literally, so use `dev`, `prod` or `test` with them.

In production a product runs as a deployment (`product:build` plus `product:deploy`, Compose project `<product>_deploy`). `product:up --prod` starts another stack, `<product>_prod`, from `docker-compose.prod.yml`, with the same container names. `product:down --prod` stops both. `product:shell --prod` and `product:restart --prod` look in `<product>_prod` first, then in the deployment's `<product>_web_deploy` container.

---

## Command sections

| Section | Description |
|---------|-------------|
| [Product Setup](/cli/product/setup) | Create, select, configure, and derive products |
| [Product Runtime](/cli/product/runtime) | Start, stop, monitor, and interact with a live product |
| [Product Inspection](/cli/product/inspection) | Understand config, routes, signals, validation, and health |
| [Product Release & Deploy](/cli/product/releasing) | Build, deploy, and release products |
