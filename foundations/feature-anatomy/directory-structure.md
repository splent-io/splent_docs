---
layout: default
title: Directory structure
parent: Feature anatomy
grand_parent: Foundations
permalink: /foundations/feature-anatomy/directory-structure
nav_order: 2
---

# Directory structure
{: .no_toc }

The file tree of a full feature, its Docker infrastructure, and where features live on disk.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Full feature tree

```
splent_feature_notes/
├── pyproject.toml              # Package metadata + feature contract
├── MANIFEST.in                 # Files to include in distribution
├── .gitignore
│
├── src/
│   └── splent_io/
│       └── splent_feature_notes/
│           ├── __init__.py     # Blueprint + init_feature() + inject_context_vars()
│           ├── config.py       # inject_config(app), env vars into app.config
│           ├── commands.py     # CLI commands for `splent feature:<name>`
│           ├── models.py       # SQLAlchemy models
│           ├── repositories.py # Data access (BaseRepository)
│           ├── services.py     # Business logic (BaseService)
│           ├── routes.py       # Flask routes
│           ├── forms.py        # WTForms
│           ├── decorators.py   # Feature-specific decorators
│           ├── hooks.py        # Template hook registrations
│           ├── seeders.py      # Database seeder (BaseSeeder)
│           ├── signals.py      # Signal handlers
│           │
│           ├── translations/   # i18n (.po/.mo per locale)
│           ├── templates/      # Jinja2 templates
│           │   ├── notes/      # Namespaced by blueprint
│           │   └── hooks/      # Hook fragments
│           ├── assets/         # Frontend (js/, css/, dist/)
│           ├── migrations/     # Per-feature Alembic
│           └── tests/          # Layered tests
│               ├── unit/
│               ├── integration/
│               ├── functional/
│               ├── e2e/
│               └── load/
│
└── docker/                     # Optional: a server of its own (feature:create --docker)
    ├── docker-compose.dev.yml  # The stack in development
    ├── docker-compose.prod.yml # The stack in production
    ├── Dockerfile.prod         # Optional: custom prod image
    └── .env.example            # Defaults, one per variable
```

At start, only the features the product declares are put on `sys.path`, through the product's `features/<org>/` links. A sibling feature that is not declared cannot be imported, in development or in production, and the framework never writes into `.splent_cache`.

---

## Docker infrastructure

A feature that needs an external service ships its own Docker infrastructure.

```
splent_feature_proxy/
└── docker/
    ├── docker-compose.dev.yml      # Dev: bind mount for live config editing
    ├── docker-compose.prod.yml     # Prod: builds custom image with baked config
    ├── Dockerfile.prod             # Copies templates into the image
    ├── .env.example                # Ports, upstream host, server name
    └── nginx/
        └── templates/
            ├── default.dev.conf.template
            └── default.prod.conf.template
```

- `feature:create --docker` generates `docker-compose.dev.yml`, `docker-compose.prod.yml` and `.env.example`. The two compose files are alternatives, one per environment, not layers over a base file.
- `product:up` picks `docker-compose.<env>.yml`, and a plain `docker-compose.yml` when the feature has no file for the environment.
- `product:build` copies Dockerfiles and supporting files into the product's deploy bundle, `deploy/features/<service>/`, which a host builds and mounts from.
- Port variables use the `_HOST_PORT` suffix for the [port offset](/foundations/port-offset). [Features that run a server](/foundations/feature-docker-services) has the full rules.

---

## Where features live

| Mode | Location | Permissions |
|------|----------|-------------|
| **Editable** | The workspace root (`/workspace/splent_feature_notes/`) | Read-write |
| **Pinned** | The cache (`.splent_cache/features/splent_io/splent_feature_notes@v1.5.8/`) | Read-only |

Products reach features through relative symlinks in `<product>/features/<org>/`. See [Editable and pinned features](/foundations/editable-and-pinned).

---

## See also

- [Key files](/foundations/feature-anatomy/key-files). What each file does
- [Archetypes](/foundations/feature-anatomy/archetypes). Which files each type needs
