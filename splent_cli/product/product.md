---
layout: default
title: Working with products
parent: SPLENT CLI
has_children: true
permalink: /cli/product
nav_order: 2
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
├── features/               ← symlinks to .splent_cache/features/
└── uvl/                    ← optional UVL variability model
```

Features are not copied into the product — they are symlinked from `.splent_cache/features/` and installed as editable pip packages.

---

## Declaring features

Features are declared in `[tool.splent].features`:

```toml
[tool.splent]
features = [
    "splent_feature_auth@v1.2.7",
    "splent_feature_redis@v1.2.7",
    "splent_feature_mail@v1.2.7",
]
```

Run `product:sync` to clone any missing features and create their symlinks.

---

## Typical development workflow

```
product:select   →  set the active product
product:deselect →  enter detached mode
product:sync     →  clone & link all declared features
product:env      →  generate and merge .env files
product:up       →  start Docker Compose services
product:run      →  execute the entrypoint inside the container
product:logs     →  follow container output
product:shell    →  open a shell in the main container
product:down     →  stop all services
```

---

## Environments

Most product commands accept `--dev` or `--prod`. If neither is provided, `SPLENT_ENV` is used (defaults to `dev`). Each environment maps to a separate Docker Compose file:

```
docker/docker-compose.dev.yml
docker/docker-compose.prod.yml
```

---

## Command reference

| Command | Description |
|---------|-------------|
| `product:list` | List all products in the workspace |
| `product:select` | Set the active product (`SPLENT_APP`) |
| `product:deselect` | Enter detached mode (clear `SPLENT_APP`) |
| `product:create` | Scaffold a new product |
| `product:sync` | Clone and link all declared features |
| `product:env` | Generate and merge `.env` files |
| `product:up` | Start product and features with Docker Compose |
| `product:down` | Stop all services |
| `product:run` | Execute the entrypoint inside the main container |
| `product:restart` | Restart Flask app without recreating containers |
| `product:logs` | Stream logs from Docker Compose services |
| `product:shell` | Open a shell inside the main container |
| `product:status` | Show Docker container status |
| `product:port` | Show the product URL and port |
| `product:build` | Build deployment configuration |
| `product:deploy` | Deploy using the production Compose file |
| `product:release` | Bump version, tag, publish to GitHub/PyPI/DockerHub |
| `product:derive` | Full SPL derivation pipeline (sync → env → up → run) |
| `product:configure` | Interactive feature configurator with constraint propagation |
| `product:validate` | Validate product configuration against the SPL |
| `product:missing` | List features required by UVL but not declared |
| `product:complete` | Add missing required features to pyproject |
| `product:test` | Batch test all features (detached mode) |
| [`product:drift`](/cli/product/drift) | Show which SPLENT-owned files have drifted from the current templates |
| [`product:sync-template`](/cli/product/sync-template) | Apply template updates to SPLENT-owned product files |
