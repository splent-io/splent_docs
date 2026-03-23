---
layout: default
title: product:create
parent: Working with products
grand_parent: SPLENT CLI
permalink: /cli/product/create
nav_order: 3
---

# product:create
{: .no_toc }

Create a new product inside the workspace with a complete scaffold.
{: .fs-4 .fw-300 }

---

## Usage

```
splent product:create <product_name>
```

---

## Example

```
splent product:create sample_splent_app
```

{: .important }
The product name must be unique inside the workspace and must be a valid Python identifier (lowercase, underscores).

---

## Description

Generates a fully scaffolded product from official Jinja templates. No manual setup is required.

After creation, the product has **no features** — add them with `feature:attach` or `feature:add`.

---

## Generated structure

```
<workspace>/
└── <product_name>/
    ├── docker/
    │   ├── .env.dev.example
    │   ├── .env.prod.example
    │   ├── docker-compose.dev.yml
    │   ├── docker-compose.prod.yml
    │   ├── Dockerfile.<product_name>.dev
    │   └── Dockerfile.<product_name>.prod
    ├── entrypoints/
    │   ├── entrypoint.dev.sh
    │   └── entrypoint.prod.sh
    ├── scripts/
    │   ├── 00_core_requirements_dev.sh
    │   ├── 00_install_features.sh
    │   ├── 01_compile_assets.sh
    │   ├── 02_0_db_wait_connection.sh
    │   ├── 02_1_db_create_db_test.sh
    │   ├── 02_2_db_create_splent_migrations.sh
    │   ├── 03_initialize_migrations.sh
    │   ├── 04_handle_migrations.sh
    │   ├── 05_0_start_app_dev.sh
    │   └── 05_1_start_app_prod.sh
    ├── uvl/
    │   └── <product_name>.uvl          ← UVL variability model scaffold
    ├── src/
    │   └── <product_name>/
    │       ├── __init__.py
    │       ├── config.py
    │       ├── errors.py
    │       ├── logging.py
    │       ├── static/
    │       └── templates/
    ├── pyproject.toml
    ├── package.json
    ├── .gitignore
    ├── LICENSE
    └── README.md
```

---

## Key generated files

### `pyproject.toml` — empty feature registry

```toml
[project]
name = "<product_name>"
version = "0.0.1"
requires-python = ">=3.13"

[project.optional-dependencies]
features = []   ← add features with splent feature:attach / feature:add

[tool.splent.uvl]
mirror = "uvlhub.io"
doi    = ""
file   = "<product_name>.uvl"
```

Fill in `doi` after publishing your UVL model to UVLHub.

### `uvl/<product_name>.uvl` — variability model scaffold

```uvl
features
    <product_name>
        // Add your features here, e.g.:
        // mandatory
        //     auth {org 'splent-io', package 'splent_feature_auth', version 'v1_0_0'}

constraints
    // Add dependency constraints here, e.g.:
    // profile => auth
```

Edit this file to declare which features belong to your product and what constraints exist between them.

### Startup scripts

The startup pipeline runs in numbered order:

| Script | Purpose |
|--------|---------|
| `00_core_requirements_dev.sh` | Install core Python dependencies |
| `00_install_features.sh` | Pip-install all declared features → state: `installed` |
| `01_compile_assets.sh` | Build frontend assets (Webpack) |
| `02_0_db_wait_connection.sh` | Wait for MariaDB to be ready |
| `02_1_db_create_db_test.sh` | Create the test database |
| `02_2_db_create_splent_migrations.sh` | Create the `splent_migrations` tracking table |
| `03_initialize_migrations.sh` | Run `splent db:migrate` (generate migration files) |
| `04_handle_migrations.sh` | Run `splent db:upgrade` → state: `migrated` |
| `05_0_start_app_dev.sh` | Start Flask dev server → state: `active` |

---

## Requirements

- A valid workspace must exist.
- The command must be executed inside the SPLENT CLI environment.

---

## Next steps after creation

```bash
splent product:select <product_name>
splent feature:attach splent-io/splent_feature_auth v1.1.1
# ... attach more features ...
# edit uvl/<product_name>.uvl
splent uvl:fetch
splent uvl:check
splent feature:order
splent product:sync
splent product:run --dev
```

See the [Getting started](/getting-started) guide for the complete walkthrough.
