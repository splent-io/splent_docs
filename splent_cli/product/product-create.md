---
layout: default
title: product:create
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/create
nav_order: 4
---

# product:create
{: .no_toc }

Scaffold a new product inside the workspace.
{: .fs-4 .fw-300 }

{: .warning }
> **`product:create` does NOT build a runnable product. It only generates the scaffolding.**
> It writes the directory skeleton (Docker files, scripts, `src/`, `pyproject.toml` with the SPL pin) with **zero features** selected and **nothing built**. There are no installed dependencies, no database, no containers, and no running server at this point.
>
> Turning the scaffold into a working application is a separate, later sequence.
> 1. `product:select`. Make it the active product
> 2. `product:configure`. Choose its features
> 3. `product:resolve`. Link the selected features
> 4. `product:derive --dev`. The command that actually **builds and launches** the product (Docker images, DB, migrations, server)

---

## Usage

```
splent product:create <product_name> [--spl <name>] [--spl-doi <doi>] [--force]
```

| Option | Description |
|--------|-------------|
| `--spl <name>` | SPL model to derive from. Without it, the command lists the models the workspace knows and asks you to pick one. |
| `--spl-doi <doi>` | DOI of the SPL model, when this workspace has never seen it before. Recorded in the product's `[tool.splent.spl_model]`. A DOI different from the one the workspace knows records only that DOI and the mirror. No version, file or concept DOI is inherited from another deposit. |
| `--force` | Replace an existing product. The directory must be a product (a `pyproject.toml` with `[tool.splent]` and no `[tool.splent.contract]`), and the names of SPLENT repositories (`splent_framework`, `splent_cli`, `splent_docs`, `splent_feature_*`, `splent_spl_*`) are refused. The old tree is moved aside and deleted only once the new one has been written, so a failure puts it back. |
| `--features-file <path>` | Accepted for compatibility; currently not used. |

The command runs in detached mode only. Deselect the active product first (`splent product:deselect`).

Without `--force`, an existing directory stops the command with `The product '<name>' already exists at <path>. Use --force to overwrite it.` With `--force`, anything that is not a product is left untouched and the command stops with one of these errors.

```
Error: '<name>' is the name of a SPLENT repository, not a product. --force only replaces an existing product.
Error: <path> is not a SPLENT product: <reason>. --force only replaces an existing product, so nothing was changed.
```

The reason is one of `it has no pyproject.toml`, `its pyproject.toml cannot be read`, `its pyproject.toml has no [tool.splent] table` or `its pyproject.toml declares [tool.splent.contract], so it is a feature`.

---

## Example

```
splent product:create sample_splent_app
```

{: .important }
The product name must be unique inside the workspace and must be a lowercase Python identifier (letters, digits and underscores, not starting with a digit). The command checks it and refuses any other name, because the name becomes the Python package under `src/`.

{: .warning }
Ports are derived from `crc32(<product_name>) % 1000` (web `5000+offset`, database `33060+offset`, Locust `8089+offset`). If one of them collides with a port in another product's `docker/docker-compose.dev.yml`, a warning is displayed. Review the generated Docker files and adjust ports if needed.

---

## Description

Generates a fully scaffolded product from official Jinja templates. No manual setup is required.

The generated Compose files attach to an external network declared as `splent_network`, whose real name is `${SPLENT_NETWORK:-splent_network}`. The merged product `.env` sets `SPLENT_NETWORK` to a network of the product's own, so two products never share one. The deploy bundle that [`product:build`](/cli/product/build) writes drops that external network and runs on its own Compose project network, so a host needs to create nothing.

During creation, the command prompts you to select one of the SPL models the workspace knows (working copies, cache entries, the models other products in the workspace pin in their `pyproject.toml`, and the sample line `sample_splent_spl`, whose DOI ships with the CLI). If the model is not on disk it is fetched from UVLHub, and the pin (mirror, DOI, concept DOI, version and file name) is recorded in the new product under `[tool.splent.spl_model]` so any clone can resolve it. If the download fails, the product is still created and a warning tells you to fetch the model before deriving. If no DOI is known, the command says so and suggests `spl:publish` followed by `spl:pin`. Pass `--spl <name> --spl-doi <doi>` to name a model this workspace has never seen.

After creation, the product has **no features**. Configure them with `product:configure`, or add them individually with `feature:attach` or `feature:add`.

---

## Generated structure

```
<workspace>/
└── <product_name>/
    ├── .forgejo/
    │   └── workflows/
    │       ├── splent-validate.yml
    │       └── splent-upgrade.yml
    ├── docker/
    │   ├── .env.dev.example
    │   ├── .env.prod.example
    │   ├── docker-compose.dev.yml
    │   ├── docker-compose.prod.yml
    │   ├── Dockerfile.<product_name>.dev
    │   ├── Dockerfile.<product_name>.dev.dockerignore
    │   ├── Dockerfile.<product_name>.prod
    │   └── Dockerfile.<product_name>.prod.dockerignore
    ├── entrypoints/
    │   ├── entrypoint.dev.sh
    │   └── entrypoint.prod.sh
    ├── scripts/
    │   ├── 00_core_requirements_dev.sh
    │   ├── 00_install_features.sh
    │   ├── 01_compile_assets.sh
    │   ├── 02_0_db_wait_connection.sh
    │   ├── 02_1_db_create_db_test.sh
    │   ├── 02_2_db_create_splent_migrations.sh
    │   ├── 03_initialize_migrations.sh
    │   ├── 04_handle_migrations.sh
    │   ├── 05_0_start_app_dev.sh
    │   └── 05_1_start_app_prod.sh
    ├── src/
    │   ├── __init__.py
    │   └── <product_name>/
    │       ├── __init__.py
    │       ├── config.py
    │       ├── errors.py
    │       ├── logging.py
    │       ├── static/          ← css/, js/, favicon.svg
    │       └── templates/       ← base_template.html, 400.html, 401.html
    ├── pyproject.toml
    ├── package.json
    ├── .gitignore
    └── README.md
```

---

## Key generated files

### `pyproject.toml` (product metadata)

```toml
[project]
name = "<product_name>"
version = "0.0.1"
requires-python = ">=3.13"

[tool.splent]
cli_version = "<cli version>"
features = []
features_dev = []
features_prod = []
spl = "<spl_name>"

[tool.splent.spl_model]
mirror = "uvlhub.io"
doi = "<doi>"
concept_doi = "<concept doi>"
version = "<version>"
file = "<file>.uvl"

[tool.splent.runtime]
splent_framework = "<framework version>"
splent_cli = "<cli version>"
gunicorn = ">=23,<24"
```

The `spl` field names the SPL model; it is resolved from the working copy `splent_spl_<name>/`, then `.splent_cache/spls/`, then downloaded from UVLHub with the DOI in `[tool.splent.spl_model]`. The model itself is never stored in the product. Features are populated via `product:configure` or manually with `feature:attach` / `feature:add`. `[tool.splent.runtime]` is what the production image installs besides the features, the framework the workspace develops against, the CLI that created the product and gunicorn. [`product:build`](/cli/product/build#toolsplentruntime-in-pyprojecttoml) keeps the framework and the CLI current. The generated file also declares the layout hooks of `base_template.html` under `[tool.splent.layout]`.

### Startup scripts

The startup pipeline runs in numbered order.

| Script | Purpose |
|--------|---------|
| `00_core_requirements_dev.sh` | Install core Python dependencies |
| `00_install_features.sh` | Pip-install all declared features (state becomes `installed`) |
| `01_compile_assets.sh` | Build frontend assets (Webpack) |
| `02_0_db_wait_connection.sh` | Wait for MariaDB to be ready |
| `02_1_db_create_db_test.sh` | Create the test database |
| `02_2_db_create_splent_migrations.sh` | Create the `splent_migrations` tracking table |
| `03_initialize_migrations.sh` | Record whether the database is fresh (no tables besides `splent_migrations`), then run `splent db:upgrade` |
| `04_handle_migrations.sh` | Run `splent db:upgrade` (state becomes `migrated`); on a fresh database with `RUN_DB_SEED=true`, run `splent db:seed -y` |
| `05_0_start_app_dev.sh` | Start Flask dev server. The features reach the `active` state when the framework loads them at Flask startup, not in this script |
| `05_1_start_app_prod.sh` | Start the production server |

The dev entrypoint runs `00` to `05_0`; the prod entrypoint skips `00`, `01` and `02_1` and ends with `05_1`.

**Seeding.** `RUN_DB_SEED` is `true` in `.env.dev.example` and `false` in `.env.prod.example`, so a development product seeds itself the first time it starts on an empty database (the first `product:derive --dev`, or after its volumes are removed) and never again after that. Run [`db:seed`](/cli/database/seed) to seed by hand.

**Production files.** `docker-compose.prod.yml` gives the web and database services `restart: unless-stopped` and the web service a healthcheck and the image `${SPLENT_IMAGE:-<product_name>:latest}`, the local build unless `deploy/.env` names a [published image](/cli/product/deploy#running-a-published-image), reads its settings from `../deploy/.env` (the deploy bundle's env file), publishes the host ports `${SPLENT_WEB_PORT:-<web port>}` and `${SPLENT_DB_PORT:-<db port>}` and the database on loopback unless `SPLENT_DB_BIND_HOST` says otherwise, and `.env.prod.example` sets `SPLENT_TRUSTED_PROXIES=1` (marked `# user-tunable`) with `GUNICORN_WORKERS`, `GUNICORN_TIMEOUT`, `SPLENT_COOKIE_SECURE` and `MAX_CONTENT_LENGTH` commented out and explained. `Dockerfile.<product_name>.prod` builds with the product as its only context. It installs the framework and the CLI pinned in `[tool.splent.runtime]` of `pyproject.toml`, and copies the SPL model that `product:build` stages in `docker/spl/` into the image. See [Environment files](/foundations/sources-of-truth/env-files#what-the-production-template-carries) and [`product:build`](/cli/product/build#the-spl-model-in-the-image).

**Versioned build output.** The `.gitignore` keeps every real env file out of git, `deploy/.env` included, and leaves in what `product:build` writes for a clean clone, the deploy bundle `deploy/`, `docker/requirements.lock`, `splent.contracts.json` and `docker/spl/`. Commit them when a build changes them. See [What it writes](/cli/product/build#what-it-writes).

**Dev image.** `Dockerfile.<product_name>.dev` installs the workspace `splent_framework` (with its `dev` extra, which brings `pytest` for `feature:test` and `product:test`) and `splent_cli` in editable mode, then the product itself.

### Error pages

`templates/` holds `400.html` and `401.html`, the pages the framework's default handlers render for those two statuses. Each links the scaffold's `favicon.svg`, tells search engines not to index it, and has a translated title followed by `SITE_NAME` (or the product name). The 404 and the 500 come from the theme (`errors/404.html`, `errors/500.html`), through the `handle_404` and `handle_500` of the scaffolded `errors.py`, so they wear the product's skin.

There is no `403.html`. Without one the framework draws the [403 page](/framework/application-initialization#forbidden-page) inside the product's `base_template.html`, so an account that cannot open a screen keeps its sidebar and everything it can still do. A product that wants another page adds `templates/403.html`, which then wins.

Products created before CLI 1.28.0 have error pages that link `img/icons/icon-250x250.png`, a file the scaffold never shipped. [`check:product`](/cli/check/product#static-links) names each such line and gives the replacement.

### Continuous integration
{: #continuous-integration }

`.forgejo/workflows/` holds two Forgejo Actions workflows, which run on the forge once the product's repository is there. Each job checks the product out into a directory of its own name, installs `splent_cli` and `splent_framework` from PyPI on Python 3.13, and points `SPLENT_FORGE_HOST` at the forge.

| Workflow | Runs | What it does |
|----------|------|--------------|
| `splent-validate.yml` (`SPLENT validate`) | On every push to `main`, on every pull request, and by hand | Checks the product as a configuration of its product line. [`product:resolve --prod --strict`](/cli/product/resolve) resolves the pinned features at their releases, [`product:validate`](/cli/product/validate) checks the selection against the line's UVL model and the contracts, refiners and dependencies of the features, and [`product:build --no-image`](/cli/product/build) generates the deploy artifacts as a server would. A product that fails here is not a valid product of its line, whatever its own tests say |
| `splent-upgrade.yml` (`SPLENT feature upgrades`) | On the `upgrade_schedule` cron, Mondays at 06:00 UTC by default, and by hand | Resolves the pinned features and runs [`feature:upgrade --yes`](/cli/feature/upgrade), which pins the newest releases that install together, keep every migration history continuous and still validate. When `pyproject.toml` changed, it commits the new pins to the branch `splent/feature-upgrades`, force pushes it and opens a pull request against `main`, titled `Upgrade the pinned features`, whose body is the upgrade log with every version that changes and the migrations it brings. When nothing changed it prints `Every feature is at its newest compatible release.` A failed upgrade opens no pull request |

The features are cloned anonymously. Both jobs set `SPLENT_FORGE_TOKEN` and `GITHUB_TOKEN` to empty, because the token Forgejo puts in every job is scoped to the product's repository alone, and with it the other repositories of the organization would look missing. The features must therefore be readable without a token. The upgrade workflow uses that job token only to push its branch and open the pull request. When the pull request cannot be opened it says `The branch is pushed. A pull request for it is already open, or the token cannot open one.`

Neither workflow releases or deploys anything. Merging the upgrade pull request, and running [`splent product:release`](/cli/product/release), stays a person's decision.

The schedule is a cron expression in the product's `pyproject.toml`, read when the workflow is written.

```toml
[tool.splent.ci]
upgrade_schedule = "0 3 * * *"   # every day at 03:00 UTC
```

Without it the schedule is `0 6 * * 1`. After changing it, run `splent product:sync-template <product> --ci` to write it into the workflow. A product created with an older CLI gets both workflows the same way (see [`product:sync-template`](/cli/product/sync-template#continuous-integration)).

### License

The product is yours, and `product:create` chooses no license for it. Nothing it writes carries one, so add the `LICENSE` you choose. The framework and the features of the SPLENT catalog are LGPL-3.0-or-later, which lets a product built on them carry any license, a closed one included. Products created with an older CLI got a GPL v3 `LICENSE` and a CC BY 4.0 header on every script. Both came from the template, not from a choice of yours. `splent product:sync-template <product> --scripts --entrypoints` writes the scripts again without the header, and the `LICENSE` is yours to keep, replace or delete.

---

## Requirements

- A valid workspace must exist.
- The command must be executed inside the SPLENT CLI environment.

---

## Next steps after creation

```bash
splent product:select <product_name>
splent product:configure
splent product:derive --dev
```

See the [Tutorials](/tutorials) for the complete walkthrough.
