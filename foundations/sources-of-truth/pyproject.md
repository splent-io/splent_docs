---
layout: default
title: pyproject.toml
parent: Sources of truth
grand_parent: Foundations
permalink: /foundations/sources-of-truth/pyproject
nav_order: 1
---

# pyproject.toml
{: .no_toc }

Every moving part of SPLENT reads from `pyproject.toml`. It is the only place where you declare what something is, what version it is, and what it depends on.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Why it matters

SPLENT does not use separate config files for versioning, feature declarations, deployment metadata, UVL configuration, or feature contracts. Everything lives in `pyproject.toml`. This means:

- There is no version drift between what is declared and what is installed.
- The CLI, the framework, and the cache all read from the same file.
- A product's entire composition — which features, at which version — is readable in one place.
- A feature's public interface (routes, blueprints, models, dependencies) is declared alongside its version.

---

## In a product

A product's `pyproject.toml` is the authoritative definition of what that product is and what it is made of.

```toml
[project]
name = "sample_splent_app"
version = "0.0.1"
requires-python = ">=3.13"

[project.optional-dependencies]
features = [
    "splent_feature_redis@v1.2.0",
    "splent_feature_public@v1.2.0",
    "splent_feature_mail@v1.2.0",
    "splent_feature_confirmemail@v1.2.0",
    "splent_feature_auth@v1.2.0",
    "splent_feature_profile@v1.2.0",
    "splent_feature_reset@v1.2.0",
]

[tool.splent.uvl]
mirror = "uvlhub.io"
doi    = "10.5281/zenodo.19219696"
file   = "sample_splent_app.uvl"
```

**Who reads this:**

| Consumer | What it reads | Why |
|----------|--------------|-----|
| `splent_framework` | `[project.optional-dependencies].features` | Discovers and loads features at runtime (in topological order) |
| `product:sync` | `[project.optional-dependencies].features` | Clones and installs all declared features |
| `feature:order` | `[project.optional-dependencies].features` + UVL | Resolves and displays the topological load order |
| `db:seed` | `[project.optional-dependencies].features` + UVL | Runs seeders in topological order |
| `cache:orphans`, `cache:usage`, `cache:outdated` | `[project.optional-dependencies].features` | Determines which cache entries are referenced |
| `uvl:*` | `[tool.splent.uvl]` | Resolves the UVL model location and DOI |
| `doctor` | `[project].dependencies`, `.features`, `[tool.splent.uvl]` | Validates the full product configuration |

---

## In a feature

Each feature is its own Python package with its own `pyproject.toml`. It contains the package metadata and the **feature contract** — a machine-readable declaration of what the feature provides and requires.

```toml
[project]
name = "splent_feature_auth"
version = "1.1.1"
requires-python = ">=3.13"

[tool.setuptools]
package-dir = { "" = "src" }

[tool.setuptools.packages.find]
where = ["src"]

# ── Feature Contract ──────────────────────────────────────────────────────────
[tool.splent.contract]
description = "Authentication feature: JWT sessions, login, register, password reset."

[tool.splent.contract.provides]
routes     = ["/auth/login", "/auth/logout", "/auth/register"]
blueprints = ["auth_bp"]
models     = ["User"]
commands   = []
hooks      = ["layout.anonymous_sidebar", "layout.authenticated_sidebar"]
services   = ["AuthService"]
docker     = []

[tool.splent.contract.requires]
features  = []
env_vars  = ["SECRET_KEY", "MAIL_SERVER"]
```

### The feature contract

The `[tool.splent.contract]` section is **auto-generated and kept up to date by `splent feature:release`**. You do not need to maintain it manually.

Before every release, `feature:release` scans the feature source and rewrites the contract:

| Field | Inferred from |
|-------|--------------|
| `provides.routes` | `@<bp>.route(...)` decorators in `routes.py` |
| `provides.blueprints` | Blueprint variable names in `__init__.py` |
| `provides.models` | `class <Name>(db.Model)` in `models.py` |
| `provides.hooks` | `register_template_hook("slot", func)` calls in `hooks.py` |
| `provides.services` | `class <Name>(BaseService)` definitions in `services.py` |
| `provides.docker` | `docker-compose*.yml` / `docker-compose*.yaml` files at feature root |
| `requires.features` | Imports of other `splent_feature_*` packages |
| `requires.env_vars` | `os.getenv(...)` and `os.environ[...]` calls |

The `description` field is preserved across releases — set it once and it stays.

**Who reads the contract:**

| Consumer | What it reads | Why |
|----------|--------------|-----|
| `feature:remove` / `feature:detach` | `requires.features` | Blocks removal if another installed feature depends on this one |
| `feature:order` | `requires.features` | Populates the `Requires` column in the load order table |
| `uvl:check` | (indirect, via UVL) | Validates overall product configuration consistency |

**Who reads the rest:**

| Consumer | What it reads | Why |
|----------|--------------|-----|
| `feature:release` | `[project].version` | Bumps the version before tagging and publishing |
| `feature_installer` | `[project].name` | Confirms the package name before editable install |
| `doctor` | `[project].version`, structure | Validates the feature cache entry is well-formed |
| `cache:size`, `cache:status` | presence of the file | Health indicator for each cache entry |

---

## In splent_cli and splent_framework

The CLI and the framework are themselves Python packages with their own `pyproject.toml` files inside the workspace.

```toml
[project]
name = "splent_cli"
version = "1.1.1"
```

**Who reads this:**

| Consumer | What it reads | Why |
|----------|--------------|-----|
| `version` | `[project].version` | Reads directly from source — never from stale installed metadata |
| `doctor` | `[project].version` | Cross-checks CLI and framework major versions for compatibility |
| `release:cli`, `release:framework` | `[project].version` | Bumps the version before tagging and publishing |

{: .important }
The `version` command reads CLI and framework versions directly from their `pyproject.toml` files in the workspace, not from `importlib.metadata`. This ensures the version shown is always current, even if the editable install has not been refreshed since the last version bump.

---

## Key sections reference

| Section | Used by | Purpose |
|---------|---------|---------|
| `[project].name` | pip, framework, CLI | Package identity |
| `[project].version` | `version`, `doctor`, release commands | Current version |
| `[project].requires-python` | pip | Python version constraint |
| `[project].dependencies` | `doctor` | Runtime dependency validation |
| `[project.optional-dependencies].features` | framework, `product:sync`, cache commands, `feature:order`, `db:seed` | Feature composition and load order |
| `[project.optional-dependencies].dev` | pip | Development dependencies |
| `[tool.splent.uvl]` | `uvl:*`, `doctor`, `feature:order` | UVL model location and metadata |
| `[tool.splent.contract]` | `feature:remove`, `feature:detach`, `feature:order` | Feature public interface declaration |
| `[tool.setuptools]` | pip | Package discovery (`src/` layout) |
