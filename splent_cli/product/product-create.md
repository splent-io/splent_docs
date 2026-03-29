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

{: .warning }
If the CRC32-based port generation produces ports that collide with an existing product in the workspace, a warning is displayed. Review the generated Docker files and adjust ports if needed.

---

## Description

Generates a fully scaffolded product from official Jinja templates. No manual setup is required.

The template context includes a `network_name` variable (default: `splent_network`) used in generated Compose files.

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

[tool.splent]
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
        //     auth {org 'splent-io', package 'splent_feature_auth'}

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
splent feature:attach splent-io/splent_feature_auth v1.2.7
# ... attach more features ...
# edit uvl/<product_name>.uvl
splent uvl:fetch
splent product:validate
splent feature:order
splent product:sync
splent product:run --dev
```

See the [Getting started](/getting-started) guide for the complete walkthrough.
