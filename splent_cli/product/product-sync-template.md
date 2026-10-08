---
layout: default
title: product:sync-template
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/sync-template
nav_order: 9
---

# product:sync-template
{: .no_toc }

Apply template updates to SPLENT-owned product files without touching developer code.

---

## Usage

```
splent product:sync-template [<product_name>] [--scripts] [--entrypoints] [--docker] [--dry-run] [--yes]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<product_name>` | Optional. Product to update. Defaults to the active product (`SPLENT_APP`). |
| `--scripts` | Update only `scripts/`. |
| `--entrypoints` | Update only `entrypoints/`. |
| `--docker` | Update only `docker/` files. |
| `--dry-run` | Show what would change without writing any files. |
| `--yes` | Skip the confirmation prompt. |

---

## Examples

Update all SPLENT-owned files (with confirmation).

```
splent product:sync-template myapp
```

Preview changes without applying them.

```
splent product:sync-template myapp --dry-run
```

Update only shell scripts.

```
splent product:sync-template myapp --scripts
```

Non-interactive (CI/scripts).

```
splent product:sync-template myapp --yes
```

### Example output

```
  Files to update (3):

    scripts/00_install_features.sh  (4 line(s) changed)
    scripts/04_handle_migrations.sh  (1 line(s) changed)
    docker/Dockerfile.myapp.dev  (2 line(s) changed)

  Proceed with update? [y/N]: y

  ✔  scripts/00_install_features.sh
  ✔  scripts/04_handle_migrations.sh
  ✔  docker/Dockerfile.myapp.dev

  Done.
```

---

## Description

Re-renders the current templates and overwrites only the files that have changed. A SPLENT-owned file that a newer CLI introduced and the product does not have yet is created, and listed as `(new file)`. It never touches developer-owned files.

**Files that can be updated**.

| Group | Files | Flag |
|-------|-------|------|
| `scripts/` | 10 numbered setup/startup scripts | `--scripts` |
| `entrypoints/` | `entrypoint.dev.sh`, `entrypoint.prod.sh` | `--entrypoints` |
| `docker/` | `Dockerfile.{name}.dev/prod`, `Dockerfile.{name}.dev.dockerignore`, `.env.*.example` | `--docker` |

**Never touched**.
- `src/{name}/config.py`, `errors.py`, `logging.py`
- `src/{name}/templates/`, `src/{name}/static/`
- `pyproject.toml`, `docker-compose.*.yml`

---

{: .note }
> Products created with an older CLI keep their old scripts and Dockerfiles until they are synced. Three recent fixes only reach an existing product this way. Automatic seeding of a fresh development database (`scripts/03_initialize_migrations.sh` and `scripts/04_handle_migrations.sh`), `pytest` in the dev image (`docker/Dockerfile.<name>.dev` installs `splent_framework[dev]`), and a dev image that is not rebuilt on every derive (`docker/Dockerfile.<name>.dev` copies only the `pyproject.toml` files, and `scripts/00_install_features.sh` installs every feature in one pip call). Run `splent product:sync-template <product> --scripts --docker`, then rebuild the containers with `product:derive --dev`.

## Pairs well with

- `product:drift`. Inspect what has drifted before syncing.
- `feature:sync-template`. Same workflow for individual features.
