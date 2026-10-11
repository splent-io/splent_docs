---
layout: default
title: feature:create
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/create
nav_order: 1
---

# feature:create
{: .no_toc }

Scaffold a new feature at the workspace root.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent feature:create <namespace>/<feature_name> [--type TYPE] [--docker]
```

| Option | Description |
|--------|-------------|
| `--type` | `full` (default), `light`, `config` or `service`. See below. |
| `--docker` | Also scaffold `docker/` for a feature that runs a server of its own. Independent of the type. |

---

## Feature types

Not every feature needs models, migrations, and a full UI. Use `--type` to scaffold only what you need.

| Type | When to use | What you get |
|------|-------------|-------------|
| **`full`** (default) | Domain features with CRUD, UI, and database | Everything (models, routes, services, repositories, hooks, signals, seeders, commands, templates, assets, migrations, full test suite) |
| **`light`** | UI features without their own database tables | Routes, hooks, templates, and functional tests, but no models, migrations, or seeders |
| **`config`** | Infrastructure (Redis, session backends, mail providers) | Only `config.py` with `inject_config()` and unit tests, but no routes, services, or UI |
| **`service`** | Backend services without UI (queues, integrations, APIs) | Services, config, commands, signals, and unit tests, but no routes or templates |

---

## Examples

```bash
# Full domain feature (default)
splent feature:create splent-io/splent_feature_billing

# Infrastructure — just config and maybe docker-compose
splent feature:create splent-io/splent_feature_redis --type config

# Lightweight UI — no models or migrations
splent feature:create splent-io/splent_feature_sidebar --type light

# Backend service — no UI, has commands and signals
splent feature:create splent-io/splent_feature_email_queue --type service

# A service that runs a server of its own (e.g. a broker)
splent feature:create splent-io/splent_feature_rabbitmq --type service --docker
```

---

## Generated structure

### full (default)

```
splent_feature_billing/
├── pyproject.toml
├── README.md               ← What the feature is; how to add, test and release it
├── MANIFEST.in
├── COPYING.LESSER          ← LGPL-3.0-or-later, the license it starts with
├── COPYING                 ← the GNU GPL the LGPL builds on
├── .gitignore
├── src/<namespace>/splent_feature_billing/
│   ├── __init__.py          ← Blueprint + register_service
│   ├── models.py            ← SQLAlchemy model
│   ├── repositories.py      ← Data access layer
│   ├── services.py          ← Business logic
│   ├── routes.py            ← Flask routes
│   ├── forms.py             ← WTForms
│   ├── hooks.py             ← Template hook registration
│   ├── signals.py           ← Signal definitions
│   ├── commands.py          ← CLI commands (feature:billing ...)
│   ├── config.py            ← Environment variable injection
│   ├── seeders.py           ← Dev/test data
│   ├── templates/billing/
│   │   └── index.html
│   ├── assets/js/
│   │   ├── scripts.js
│   │   └── webpack.config.js
│   ├── migrations/
│   │   ├── env.py
│   │   ├── alembic.ini
│   │   ├── script.py.mako
│   │   └── versions/
│   ├── translations/
│   └── tests/
│       ├── conftest.py
│       ├── unit/test_services.py
│       ├── integration/test_repositories.py
│       ├── functional/test_routes.py
│       ├── e2e/test_browser.py
│       └── load/locustfile.py
```

### light

```
splent_feature_sidebar/
├── pyproject.toml
├── README.md
├── MANIFEST.in
├── COPYING.LESSER
├── COPYING
├── .gitignore
├── src/<namespace>/splent_feature_sidebar/
│   ├── __init__.py          ← Blueprint only
│   ├── routes.py
│   ├── hooks.py
│   ├── templates/sidebar/
│   │   └── index.html
│   └── tests/
│       ├── conftest.py
│       ├── unit/test_services.py
│       └── functional/test_routes.py
```

### config

```
splent_feature_redis/
├── pyproject.toml
├── README.md
├── MANIFEST.in
├── COPYING.LESSER
├── COPYING
├── .gitignore
├── src/<namespace>/splent_feature_redis/
│   ├── __init__.py          ← inject_config on init
│   ├── config.py            ← inject_config(app)
│   └── tests/
│       ├── conftest.py
│       └── unit/test_services.py
```

### service

```
splent_feature_email_queue/
├── pyproject.toml
├── README.md
├── MANIFEST.in
├── COPYING.LESSER
├── COPYING
├── .gitignore
├── src/<namespace>/splent_feature_email_queue/
│   ├── __init__.py          ← register_service
│   ├── services.py          ← Business logic
│   ├── config.py            ← Environment variables
│   ├── signals.py           ← Signal definitions
│   ├── commands.py          ← CLI commands
│   └── tests/
│       ├── conftest.py
│       └── unit/test_services.py
```

### With `--docker`

Any type can add a Docker stack of its own. `--docker` adds three files next to `pyproject.toml`, always together.

```
docker/
├── docker-compose.dev.yml
├── docker-compose.prod.yml
└── .env.example            ← the defaults product:env offsets per product
```

Every product that installs the feature gets its own instance of that stack. The command reminds you to replace every `CHANGEME` and then run [`check:infra`](/cli/check/infra). See [Feature Docker services](/foundations/feature-docker-services).

### License

A new feature starts under LGPL-3.0-or-later, the license of every feature in the SPLENT catalog. `COPYING.LESSER` and `COPYING` hold the texts of the GNU Lesser General Public License and of the GNU General Public License it builds on, copied verbatim, and `pyproject.toml` declares them, so a release takes them to PyPI.

```toml
[project]
license = "LGPL-3.0-or-later"
license-files = ["COPYING", "COPYING.LESSER"]
```

A product that uses the feature can carry any license of its own, and changes to the feature itself stay under the LGPL. The feature is yours, though. To publish it under another license, replace both files and those two lines before the first release.

---

## What happens next

The feature is created locally and is **not** automatically added to any product. Typical next steps.

```bash
splent feature:add splent-io/splent_feature_billing    # Link to product, symlink, pip install -e, reload
```

---

## Requirements

- The `<namespace>/<feature_name>` format is mandatory.
- The namespace uses letters, digits, `-` and `_` and starts with a letter or digit. The name is `splent_feature_<name>`, where `<name>` starts with a lowercase letter and holds only lowercase letters, digits and `_` (no hyphens, `@`, `/` or `..`). Anything else is refused before a file is written, with `Invalid namespace '...'` or `Invalid feature name '...'`.
- The feature must not already exist at the workspace root.

---

## See also

- [`feature:add`](/cli/feature/add). Link the new feature to the active product
- [`feature:release`](/cli/feature/release). Publish the feature and auto-update its contract
- [Feature anatomy](/foundations/feature-anatomy). Full directory structure reference
- [Feature archetypes](/foundations/feature-anatomy/archetypes). When to use each type
