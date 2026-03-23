---
layout: default
title: feature:release
parent: Working with features
grand_parent: SPLENT CLI
permalink: /cli/feature/release
nav_order: 8
---

# feature:release
{: .no_toc }

Release a feature: auto-infer its contract, bump version, tag, publish to GitHub and PyPI, and create a versioned cache snapshot.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent feature:release <namespace>/<feature_name> <version> [--attach]
```

---

## Examples

```
splent feature:release splent-io/splent_feature_auth v1.2.0
```

Release and automatically attach to the current product:

```
splent feature:release splent-io/splent_feature_auth v1.2.0 --attach
```

---

## Description

Performs a full release pipeline:

1. **Infers the feature contract** from source code (see below).
2. Writes the inferred contract to `[tool.splent.contract]` in the feature's `pyproject.toml`.
3. Updates `[project].version` to `<version>`.
4. Commits and pushes the changes.
5. Creates and pushes a Git tag.
6. Creates a GitHub Release.
7. Builds and uploads the package to PyPI.
8. Creates a versioned snapshot in `.splent_cache`.
9. Optionally attaches the released version to the active product (`--attach`).

---

## Automatic contract inference

Before any versioning step, `feature:release` scans the feature's source code and rewrites `[tool.splent.contract]` in `pyproject.toml`:

```toml
[tool.splent.contract]
description = "Authentication feature"   # ← preserved if already set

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

**What is scanned:**

| Field | Source file | What is detected |
|-------|-------------|-----------------|
| `provides.routes` | `routes.py` | `@<bp>.route(...)` decorator paths |
| `provides.blueprints` | `__init__.py` | `BaseBlueprint` / `Blueprint` variable names |
| `provides.models` | `models.py` | `class <Name>(db.Model)` definitions |
| `provides.commands` | — | Always `[]` (reserved for future CLI commands) |
| `provides.hooks` | `hooks.py` | `register_template_hook("slot", func)` slot names |
| `provides.services` | `services.py` | `class <Name>(BaseService)` definitions |
| `provides.docker` | feature root | `docker-compose*.yml` / `docker-compose*.yaml` files |
| `requires.features` | all `.py` files | Imports of other `splent_feature_*` packages |
| `requires.env_vars` | all `.py` files | `os.getenv(...)` and `os.environ[...]` calls |

The developer's `description` field is preserved across releases. Everything else is regenerated from source.

{: .important }
Run `splent feature:release` after every meaningful change to keep the contract accurate. Other products and `uvl:check` rely on this data.

---

## Options

| Option | Description |
|--------|-------------|
| `--attach` | After release, attach the new version to the active product. |

---

## Requirements

Environment variables:

| Variable | Purpose |
|----------|---------|
| `SPLENT_APP` | Active product (required for `--attach`) |
| `TWINE_USERNAME` / `PYPI_USERNAME` | PyPI authentication |
| `TWINE_PASSWORD` / `PYPI_PASSWORD` | PyPI authentication |
| `GITHUB_TOKEN` | Required for creating GitHub Releases |

---

## Result

After a successful release:

- The feature contract in `pyproject.toml` is up to date.
- A Git tag is pushed.
- A GitHub Release is created.
- The package is published to PyPI.
- A versioned snapshot exists in:

```
<workspace>/.splent_cache/features/<namespace>/<feature_name>@<version>/
```

If `--attach` is used, the feature version is also linked to the active product and recorded in `splent.manifest.json` with state `declared`.

---

## Notes

- The feature must be in editable (non-versioned) state in the cache.
- Versioned snapshots (`feature@v1.0.0`) cannot be released — use `feature:edit` first to convert to editable.

---

## See also

- [`feature:attach`](/cli/feature/attach) — pin a released version to a product
- [`feature:diff`](/cli/feature/diff) — compare two feature contracts before releasing
- [`feature:status`](/cli/feature/status) — verify state after attaching
- [Feature contract](/pyproject#in-a-feature) — contract format reference
