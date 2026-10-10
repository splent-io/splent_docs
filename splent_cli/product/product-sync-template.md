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
splent product:sync-template [<product_name>] [--scripts] [--entrypoints] [--docker] [--ci] [--dry-run] [--yes]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<product_name>` | Optional. Product to update. Defaults to the active product (`SPLENT_APP`). |
| `--scripts` | Update only `scripts/`. |
| `--entrypoints` | Update only `entrypoints/`. |
| `--docker` | Update only `docker/` files. |
| `--ci` | Update only the forge workflows in `.forgejo/workflows/`. |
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

Add or update only the CI workflows.

```
splent product:sync-template myapp --ci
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
| `docker/` | `Dockerfile.{name}.dev/prod`, `Dockerfile.{name}.dev.dockerignore`, `Dockerfile.{name}.prod.dockerignore`, `.env.*.example` | `--docker` |
| `.forgejo/workflows/` | `splent-validate.yml`, `splent-upgrade.yml` | `--ci` |

**Never touched**.
- `src/{name}/config.py`, `errors.py`, `logging.py`
- `src/{name}/templates/`, `src/{name}/static/`
- `pyproject.toml`, `docker-compose.*.yml`

Files are written atomically, so an interrupted sync never leaves a half-written file.

`<product_name>` must be a product name (a lowercase identifier) for a product directly under the workspace, whose `pyproject.toml` has `[tool.splent]` and no `[tool.splent.contract]`. Paths, names of SPLENT repositories and directories that are not products are refused with one of these errors.

```
Error: '<name>' is not a valid product name. Use lowercase letters, digits and underscores, starting with a letter or underscore, for example my_shop.
Error: Product '<name>' not found.
Error: '<name>' does not resolve to a directory directly under the workspace (<workspace>).
Error: '<name>' is the name of a SPLENT repository, not a product.
Error: '<name>' is not a SPLENT product: <reason>.
```

The reason is one of `it has no pyproject.toml`, `its pyproject.toml cannot be read`, `its pyproject.toml has no [tool.splent] table` or `its pyproject.toml declares [tool.splent.contract], so it is a feature`.

---

{: .note }
> Products created with an older CLI keep their old scripts and Dockerfiles until they are synced. Three recent fixes only reach an existing product this way. Automatic seeding of a fresh development database (`scripts/03_initialize_migrations.sh` and `scripts/04_handle_migrations.sh`), `pytest` in the dev image (`docker/Dockerfile.<name>.dev` installs `splent_framework[dev]`), and a dev image that is not rebuilt on every derive (`docker/Dockerfile.<name>.dev` copies only the `pyproject.toml` files, and `scripts/00_install_features.sh` installs every feature in one pip call). Run `splent product:sync-template <product> --scripts --docker`, then rebuild the containers with `product:derive --dev`.
>
> The production image has the same rule. The production dockerignore (`docker/Dockerfile.<name>.prod.dockerignore`, which keeps env files out of the released image), the `--prod` asset compile and the env-file delete in `docker/Dockerfile.<name>.prod` also reach an existing product only through `product:sync-template --docker`. Sync before the next `product:build` or `product:release`.

## Continuous integration
{: #continuous-integration }

`--ci` writes the two Forgejo Actions workflows that [`product:create`](/cli/product/create#continuous-integration) gives every new product, `.forgejo/workflows/splent-validate.yml` and `.forgejo/workflows/splent-upgrade.yml`. A product created with an older CLI has neither, so the first run lists both as `(new file)`. Commit and push them with the product.

```
splent product:sync-template myapp --ci
```

`splent-validate.yml` checks every push to `main` and every pull request as a configuration of the product line (`product:resolve --prod --strict`, `product:validate`, `product:build --no-image`). `splent-upgrade.yml` runs on a schedule and opens a pull request when newer feature releases install together and keep the product valid. Neither releases or deploys anything. Merging and running `splent product:release` stay a person's decision.

The workflows are rendered from the product's settings, so run `--ci` again after changing them. That covers `upgrade_schedule` under `[tool.splent.ci]` in `pyproject.toml` (a cron expression, `0 6 * * 1`, Mondays at 06:00 UTC, when unset) and the forge host, `SPLENT_FORGE_HOST` (git.splent.io by default), which the jobs use to clone the features anonymously and to open the pull request. A plain `product:sync-template` without flags updates the workflows together with the other groups.

## Pairs well with

- `product:drift`. Inspect what has drifted before syncing.
- `feature:sync-template`. Same workflow for individual features.
