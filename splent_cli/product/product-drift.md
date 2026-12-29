---
layout: default
title: product:drift
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/drift
nav_order: 8
---

# product:drift
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:drift` shows which files SPLENT owns in a product differ from the current templates. It changes nothing. [`product:sync-template`](/cli/product/sync-template) applies the changes and creates the files that show as `missing`.

```bash
splent product:drift myapp
```

```
  Drift report for myapp   (generated with CLI v1.0.0, current CLI v1.2.1)
  ────────────────────────────────────────────────────────────────────────────

  scripts/  [SPLENT-owned, safe to update]
    00_core_requirements_dev.sh                        ✔  up to date
    00_install_features.sh                             ⚠  4 line(s) changed
    ...

  docker/  [SPLENT-owned, safe to update]
    Dockerfile.myapp.dev                               ⚠  2 line(s) changed
    Dockerfile.myapp.dev.dockerignore                  ⚠  missing
    ...

  Run 'splent product:sync-template' to apply changes.
```

| You want | Add |
|----------|-----|
| See the full diff of every changed file | `--verbose` or `-v` |
| Exit 1 when a file drifted, is missing or could not be compared | `--check` |

Without a name, it inspects the active product (`SPLENT_APP`). Without `--check` it exits 0.

---

## Failing a CI job on drift

```bash
splent product:drift myapp --check
```

---

## What it compares

| Group | Files |
|-------|-------|
| `scripts/` | The 10 numbered startup scripts |
| `entrypoints/` | `entrypoint.dev.sh`, `entrypoint.prod.sh` |
| `docker/` | `Dockerfile.{name}.dev`, `Dockerfile.{name}.prod`, their `.dockerignore` files, `.env.dev.example`, `.env.prod.example` |
| CI | `splent-validate.yml` and `splent-upgrade.yml`, or `splent.yml` on GitLab, where [the host of the product](/foundations/continuous-delivery#ci-on-each-host) reads them |

Never inspected, because they are yours: `src/{name}/`, `pyproject.toml` and `docker-compose.*.yml`.

The templates are rendered with the product's ports, its `[tool.splent.ci]`, the servers its features run and the forge host. A change to any of them shows as changed lines.

`splent-validate.yml` needs every feature's compose files. While a feature is missing it is not compared, and its row says what brings the feature in, `splent product:resolve` or, for an editable one, `splent feature:install <namespace>/<feature> --editable`.

```
    splent-validate.yml                                ⚠  run splent product:resolve to compare
  ...
  The other SPLENT-owned files are up to date.
  splent-validate.yml was not compared, because splent_feature_cache is not in the workspace. Run splent product:resolve, then splent product:drift myapp again.
```

---

## Errors

`<product_name>` must name a product directly under the workspace.

| Message | Meaning |
|---------|---------|
| `'<name>' is not a valid product name.` | Use lowercase letters, digits and underscores |
| `Product '<name>' not found.` | No such directory in the workspace |
| `'<name>' does not resolve to a directory directly under the workspace` | Paths are refused |
| `'<name>' is the name of a SPLENT repository, not a product.` | The framework, the CLI, the docs, features and SPLs are refused |
| `'<name>' is not a SPLENT product: <reason>.` | Its `pyproject.toml` is missing, unreadable, has no `[tool.splent]`, or declares `[tool.splent.contract]` |
