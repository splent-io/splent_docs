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

Shows which SPLENT-owned files of a product differ from the current templates. It is read-only, and [`product:sync-template`](/cli/product/sync-template) applies the changes.

---

## Example

```bash
splent product:drift
splent product:drift myapp --verbose
```

```
  Drift report for myapp   (generated with CLI v1.0.0, current CLI v1.2.1)
  ────────────────────────────────────────────────────────────────────────────

  scripts/  [SPLENT-owned — safe to update]
    00_core_requirements_dev.sh                        ✔  up to date
    00_install_features.sh                             ⚠  4 line(s) changed
    01_compile_assets.sh                               ✔  up to date
    02_0_db_wait_connection.sh                         ✔  up to date
    02_1_db_create_db_test.sh                          ✔  up to date
    02_2_db_create_splent_migrations.sh                ✔  up to date
    03_initialize_migrations.sh                        ✔  up to date
    04_handle_migrations.sh                            ⚠  1 line(s) changed
    05_0_start_app_dev.sh                              ✔  up to date
    05_1_start_app_prod.sh                             ✔  up to date

  entrypoints/  [SPLENT-owned — safe to update]
    entrypoint.dev.sh                                  ✔  up to date
    entrypoint.prod.sh                                 ✔  up to date

  docker/  [SPLENT-owned — safe to update]
    Dockerfile.myapp.dev                               ⚠  2 line(s) changed
    Dockerfile.myapp.dev.dockerignore                  ⚠  missing
    Dockerfile.myapp.prod                              ✔  up to date
    Dockerfile.myapp.prod.dockerignore                 ⚠  missing
    .env.dev.example                                   ✔  up to date
    .env.prod.example                                  ✔  up to date

  Run 'splent product:sync-template' to apply changes.
```

`(generated with unknown CLI version)` replaces the first parenthesis when the product does not record the CLI that created it.

## Options

| Option | Description |
|--------|-------------|
| `<product_name>` | The product to inspect. Default, the active product (`SPLENT_APP`). |
| `--verbose`, `-v` | Show the full unified diff of every changed file. |

---

## What it does

It renders the current templates with the product's variables, derived again from its name, and compares them with the files on disk. A file the templates have and the product lacks is `missing`, and `product:sync-template` creates it. The ports (`web_port`, `db_port`, `redis_port`) come from `CRC32(product_name) % 1000`, as at creation.

| Group | Files checked |
|-------|---------------|
| `scripts/` | The 10 numbered setup and startup scripts |
| `entrypoints/` | `entrypoint.dev.sh`, `entrypoint.prod.sh` |
| `docker/` | `Dockerfile.{name}.dev`, `Dockerfile.{name}.dev.dockerignore`, `Dockerfile.{name}.prod`, `Dockerfile.{name}.prod.dockerignore`, `.env.dev.example`, `.env.prod.example` |
| `.forgejo/workflows/` | `splent-validate.yml`, `splent-upgrade.yml`, the [CI workflows](/cli/product/create#continuous-integration) |

The workflows group comes last. A product without them shows both as `missing`, and `splent product:sync-template <product> --ci` writes them. They are rendered with the product's `upgrade_schedule`, `tests` and `services`, the servers its features' compose files run, and the CLI's forge host, so a change to any of them shows here as changed lines.

While a feature is not in the workspace, the servers of the tests job are not known, so `splent-validate.yml` is not compared. Its row names what brings the feature in, `⚠  run splent product:resolve to compare` for a pinned one and `⚠  run splent feature:install <namespace>/<feature> --editable to compare` for an editable one, which `product:resolve` only links from the workspace root. The report then does not end with `All SPLENT-owned files are up to date`, but says what was not compared.

```
  The other SPLENT-owned files are up to date.
  splent-validate.yml was not compared, because splent_feature_redis is not in the workspace. Run splent product:resolve, then splent product:drift myapp again.
```

The exit code is 0 whether files drifted, were not compared or are up to date.

Files the developer owns are never inspected. These are `src/{name}/config.py`, `errors.py`, `logging.py`, `src/{name}/templates/`, `src/{name}/static/`, the user sections of `pyproject.toml`, and `docker-compose.*.yml`.

## Errors

`<product_name>` must be a lowercase identifier naming a directory directly under the workspace whose `pyproject.toml` has `[tool.splent]` and no `[tool.splent.contract]`. Paths, SPLENT repositories and other directories are refused.

```
Error: '<name>' is not a valid product name. Use lowercase letters, digits and underscores, starting with a letter or underscore, for example my_shop.
Error: Product '<name>' not found.
Error: '<name>' does not resolve to a directory directly under the workspace (<workspace>).
Error: '<name>' is the name of a SPLENT repository, not a product.
Error: '<name>' is not a SPLENT product: <reason>.
```

The reason is one of `it has no pyproject.toml`, `its pyproject.toml cannot be read`, `its pyproject.toml has no [tool.splent] table` or `its pyproject.toml declares [tool.splent.contract], so it is a feature`.
