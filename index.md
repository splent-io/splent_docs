---
layout: default
title: Home
nav_order: 1
description: "SPLENT is a modular ecosystem for Software Product Line development, deployment, and automation in Python."
permalink: /
---

# SPLENT
{: .fs-9 }

From feature model to running product, in one command.
{: .fs-5 .fw-300 }

[Get started](getting-started){: .btn .btn-primary .fs-5 .mb-4 .mb-md-0 .mr-2 }
[Source](https://git.splent.io/splent-io){: .btn .fs-5 .mb-4 .mb-md-0 }

---

## What is SPLENT

**SPLENT** (**S**oftware **P**roduct **L**ine **En**gineering **T**oolkit) is a modular ecosystem for building web applications in Python using Software Product Line (SPL) principles. It connects a **formal variability model** (what features exist and how they can be combined) with **executable infrastructure** (Docker containers, databases, migrations, deployments), so that deriving a product from a feature selection is automated, validated, and reproducible.

A product in SPLENT is a thin shell that declares which features it includes. Each feature is an independently versioned Python package with its own routes, models, migrations, templates, assets, tests, and optional infrastructure (Redis, Nginx, mail, etc.). SPLENT handles composition, validation, and deployment.

---

## The problem

Building software that must exist in multiple variants (different clients, plans, or research configurations) forces teams into one of three paths.

- **Copy and diverge.** Fork the codebase per variant. Changes drift. Bugs get fixed in one fork but not the others.
- **Feature flags everywhere.** One codebase, hundreds of conditionals. Every deploy ships everything. Testing the matrix is impractical.
- **Microservices.** Each capability is a service. Operational complexity explodes, and each service needs its own pipeline, database, deploy, and monitoring.

SPL research solves the variability problem formally (feature models, UVL, constraint satisfaction), but stops at the model. DevOps tooling solves the deployment problem practically (Docker, CI/CD), but treats the application as a monolith.

SPLENT connects both worlds. The variability model drives the infrastructure.

---

## How it works

```
# Create a product from an SPL and make it the active one
splent product:create my_app
splent product:select my_app

# Pick its features, checked against the UVL model as you go
splent product:configure

# Validate, build, and launch in one command
splent product:derive --dev
```

[Tutorial 1](/tutorials/first-product) walks through these commands one by one. To add a feature to a product later, use [`feature:install`](/cli/feature/install).

`product:derive` runs a full pipeline.

1. **Validates** the feature selection against the UVL model (satisfiability) and feature contracts (no route or model collisions).
2. **Syncs** all declared features. Pinned versions are cloned from the git forge into the cache the first time, and editable ones are linked from the workspace. PyPI is only used when building the production image.
3. **Generates** the environment files and merges in the variables each feature declares.
4. **Starts** each feature's own stack (Redis, for example) and the product containers, applies database migrations in dependency order, and launches the application.

For production, use the `--prod` flag.

```
splent product:derive --prod
```

This builds a multi-stage Docker image, merges feature infrastructure into a single deploy-ready compose file, and launches production containers, with health checks, pinned image versions, and credential prompts. It is [`product:build`](/cli/product/build) followed by [`product:deploy`](/cli/product/deploy). [Build, deploy and release](/foundations/build-deploy-release) tells the three production commands apart.

---

## What SPLENT validates before anything runs

Every `product:derive` and `product:build` runs pre-flight checks.

| Phase | What it catches |
|-------|-----------------|
| pyproject sanity | Duplicate features, inconsistent namespaces, an SPL model that cannot be found (no working copy, no cache entry, no DOI pin to fetch) |
| UVL satisfiability | Mandatory features missing, unsatisfied constraints, invalid combinations |
| Contract compatibility | Route collisions, blueprint name conflicts, missing dependencies |
| Feature availability (build only) | Unpinned features, versions neither on PyPI nor tagged on the forge |

Problems are caught before Docker starts, not after a failed deploy.

---

## Components

**{% include splent_framework.html %}**
The runtime core. Discovers, composes, and orchestrates features inside a Flask application. Handles configuration layering, template resolution, per-feature migration tracking, and production fallback to PyPI-installed packages.

**{% include splent_cli.html %}**
The command-line interface. Manages the full lifecycle, covering feature scaffolding, versioning, cache management, Docker orchestration, database migrations, testing (unit / integration / functional / e2e / load), and deployment to development and production environments.

**{% include splent_cache.html %}**
Local storage for pinned feature versions, organised by namespace. Read-only by design. Editable features live at the workspace root.

---

## Sources of truth

SPLENT keeps configuration minimal and centralised. Four artefacts define the full state of a product.

| Source | What it governs |
|--------|-----------------|
| [`pyproject.toml`](/foundations/sources-of-truth/pyproject) | Identity, versions, feature list, contracts |
| [UVL feature model](/foundations/sources-of-truth/uvl) | Variability structure, constraints between features (resolved from its own repository, the cache, or UVLHub by DOI) |
| [`splent.manifest.json`](/foundations/sources-of-truth/feature-state) | Lifecycle state of every feature |
| [Environment files](/foundations/sources-of-truth/env-files) | Runtime configuration (hostnames, ports, credentials) |

The first three define **what** a product is. Environment files define **how it runs**.

---

## License

The framework, the CLI and the features of the catalog are free software under the GNU Lesser General Public License, version 3 or later (LGPL-3.0-or-later). A product built with them can carry any license, a closed one included, and what the CLI generates for it belongs to the product. Changes to SPLENT itself stay under the LGPL.

---

## Project

SPLENT is developed by [DiversoLab](https://diverso-lab.github.io) at the University of Seville.

The code lives in [splent_cli](https://git.splent.io/splent-io/splent_cli) · [splent_framework](https://git.splent.io/splent-io/splent_framework) · [splent_docs](https://git.splent.io/splent-io/splent_docs)

[getting-started]: {% link getting-started.md %}
