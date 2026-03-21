---
layout: default
title: Pyproject.toml - Single source of truth
nav_order: 4
permalink: /pyproject
---

# Pyproject.toml — Single source of truth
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

SPLENT does not use separate config files for versioning, feature declarations, deployment metadata, or UVL configuration. Everything lives in `pyproject.toml`. This means:

- There is no version drift between what is declared and what is installed.
- The CLI, the framework, and the cache all read from the same file.
- A product's entire composition — which features, at which version — is readable in one place.

---

## In a product

A product's `pyproject.toml` is the authoritative definition of what that product is and what it is made of.

```toml
[project]
name = "sample_splent_app"
version = "0.0.1"

[project.optional-dependencies]
features = [
    "splent_feature_auth@v1.1.0",
    "splent_feature_redis@v1.1.0",
    "splent_feature_mail@v1.1.0",
]

[tool.splent.uvl]
mirror = "uvlhub.io"
doi    = "10.5281/zenodo.18873372"
file   = "sample_splent_app.uvl"
```

**Who reads this:**

| Consumer | What it reads | Why |
|----------|--------------|-----|
| `splent_framework` | `[project.optional-dependencies].features` | Discovers and loads features at runtime |
| `product:sync` | `[project.optional-dependencies].features` | Clones and links all declared features |
| `cache:orphans`, `cache:usage`, `cache:outdated` | `[project.optional-dependencies].features` | Determines which cache entries are referenced |
| `version` | `[project].version` | Displays the product version in the workspace snapshot |
| `doctor` | `[project].dependencies`, `.features`, `[tool.splent.uvl]` | Validates the full product configuration |
| `uvl:*` | `[tool.splent.uvl]` | Resolves the UVL model location |

---

## In a feature

Each feature is its own Python package with its own `pyproject.toml`.

```toml
[project]
name = "splent_feature_auth"
version = "1.1.0"

[tool.setuptools]
package-dir = { "" = "src" }
```

**Who reads this:**

| Consumer | What it reads | Why |
|----------|--------------|-----|
| `feature:release` | `[project].version` | Bumps the version before tagging and publishing |
| `feature_installer` | `[project].name` | Confirms the package name before editable install |
| `doctor` | `[project].version`, structure | Validates the feature cache entry is well-formed |
| `cache:size`, `cache:status` | presence of the file | Health indicator for each cache entry |

---

## In splent_cli and splent_framework

The CLI and the framework themselves are also Python packages with their own `pyproject.toml` files inside the workspace.

```toml
[project]
name = "splent_cli"
version = "1.1.1"
```

**Who reads this:**

| Consumer | What it reads | Why |
|----------|--------------|-----|
| `version` | `[project].version` | Reads the version directly from source — never from stale installed metadata |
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
| `[project].dependencies` | `doctor` | Runtime dependency validation |
| `[project.optional-dependencies].features` | framework, `product:sync`, cache commands | Feature composition |
| `[project.optional-dependencies].dev` | pip | Development dependencies |
| `[tool.splent.uvl]` | `uvl:*`, `doctor` | UVL model location and metadata |
| `[tool.setuptools]` | pip | Package discovery (`src/` layout) |
