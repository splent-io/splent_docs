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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:create` scaffolds a new product in the workspace, tied to an SPL model. The product has no features yet, and nothing is installed or running.

```bash
splent product:create my_first_app --spl sample_splent_spl
```

```
✅ Product 'my_first_app' created successfully in /workspace/my_first_app
```

The name must be unique in the workspace, with lowercase letters, digits and underscores, not starting with a digit. It becomes the package under `src/`.

Then choose its features and start it. You can also add features one by one with [`feature:attach`](/cli/feature/attach) or [`feature:add`](/cli/feature/add).

```bash
splent product:select my_first_app
splent product:configure
splent product:resolve
splent product:derive --dev
```

---

## Options

| Option | Description |
|--------|-------------|
| `--spl NAME` | The SPL model to derive from. Without it, the command lists the models the workspace knows and asks |
| `--spl-doi DOI` | The DOI of a model this workspace has never seen, as in `--spl notes_spl --spl-doi <doi>` |
| `--no-select` | Create it while another product is selected, and leave that one selected |
| `--force` | Replace an existing product |
| `--features-file PATH` | Accepted and ignored |

The list has the working copies, the cache, the models other products pin and the sample line `sample_splent_spl`. A model that is not on disk is downloaded from UVLHub, and its pin goes to `[tool.splent.spl_model]`. With a `--spl-doi` other than the one the workspace knows, the pin holds only that DOI and the mirror.

Without `--no-select`, the command refuses to run while a product is selected. Run `splent product:deselect` first, or `SPLENT_APP= splent product:create <product_name>` to run it detached once.

`--force` deletes the old product once the new one is written. If the creation fails, the old one is put back.

{: .note }
> When the model cannot be downloaded, the product is created with a warning. Fetch the model before you derive. When no DOI is known, the product only derives on a machine that has the model on disk, so publish it with `spl:publish` and run `spl:pin`.

---

## What it writes

```
<workspace>/
└── <product_name>/
    ├── .forgejo/workflows/   ← splent-validate.yml, splent-upgrade.yml
    ├── docker/               ← compose files, Dockerfiles, .env.*.example
    ├── entrypoints/          ← entrypoint.dev.sh, entrypoint.prod.sh
    ├── scripts/              ← the numbered startup scripts
    ├── src/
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

The files belong to the owner of the workspace folder.

The ports come from `crc32(<product_name>) % 1000` (see [Port offset](/foundations/port-offset)). The web server gets `5000+offset`, the database `33060+offset` and Locust `8089+offset`. The command warns when another product of the workspace already uses one.

### `pyproject.toml`

```toml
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

`spl` names the model, which is read from the working copy `splent_spl_<name>/`, then `.splent_cache/spls/`, then downloaded by its DOI. `[tool.splent.runtime]` is what the production image installs besides the features, and [`product:build`](/cli/product/build#toolsplentruntime-in-pyprojecttoml) keeps it current.

### Startup scripts

The dev entrypoint runs `00` to `05_0` in order. The prod entrypoint skips `00`, `01` and `02_1` and ends with `05_1`.

| Script | Purpose |
|--------|---------|
| `00_core_requirements_dev.sh` | Installs the workspace's framework and CLI editable |
| `00_install_features.sh` | Installs every declared feature (state `installed`) |
| `01_compile_assets.sh` | Builds the frontend assets with Webpack |
| `02_0_db_wait_connection.sh` | Waits for MariaDB |
| `02_1_db_create_db_test.sh` | Creates the test database |
| `02_2_db_create_splent_migrations.sh` | Creates the `splent_migrations` table |
| `03_initialize_migrations.sh` | Runs `splent db:upgrade` once, under a lock of the database server (state `migrated`). See [Startup script integration](/framework/database#startup-script-integration) for `SPLENT_MIGRATE_ON_START` |
| `04_handle_migrations.sh` | Seeds a fresh database with `splent db:seed -y` when `RUN_DB_SEED=true`, outside production |
| `05_0_start_app_dev.sh` | Starts the Flask dev server |
| `05_1_start_app_prod.sh` | Starts the production server |

`RUN_DB_SEED` is `true` in `.env.dev.example` and `false` in `.env.prod.example`. A development product seeds itself only the first time it starts on an empty database. Run [`db:seed`](/cli/database/seed) to seed by hand.

To bring these scripts into an existing product, run [`product:sync-template`](/cli/product/sync-template).

### Docker files

The dev Dockerfile installs the workspace's framework and CLI editable. The prod one installs the versions of `[tool.splent.runtime]` and copies the SPL model from `docker/spl/` (see [the SPL model in the image](/cli/product/build#the-spl-model-in-the-image)).

The production compose file runs `${SPLENT_IMAGE:-<product_name>:latest}`, the local build unless `deploy/.env` names a [published image](/cli/product/deploy#running-a-published-image). See [Environment files](/foundations/sources-of-truth/env-files#what-the-production-template-carries) for `.env.prod.example`.

The `.gitignore` leaves out every real env file. Commit what `product:build` writes (`deploy/`, `docker/requirements.lock`, `splent.contracts.json` and `docker/spl/`).

### Error pages

| Status | Page |
|--------|------|
| 400, 401 | The product's `templates/400.html` and `401.html` |
| 404, 500 | The theme's, through `errors.py` |
| 403 | The framework's [403 page](/framework/application-initialization#forbidden-page), inside `base_template.html`, an [application shell](/framework/menus-and-shells#what-the-application-shell-provides) |

[`check:product`](/cli/check/product#static-links) warns about any link to a file of `static/` that does not exist.

### License

`product:create` writes no license, so add the `LICENSE` you choose. The framework and the features of the SPLENT catalog are LGPL-3.0-or-later, which lets your product carry any license, a closed one included.

---

## Continuous integration
{: #continuous-integration }

`product:create` writes the CI files of your default host, two workflows in `.forgejo/workflows/` on git.splent.io. They run once the product's repository is there. Neither releases nor deploys.

If you push the product to GitHub or GitLab, run `splent product:sync-template <product> --ci` after adding the remote. It writes the files [that host reads](/foundations/continuous-delivery#ci-on-each-host).

| Workflow | Runs | What it does |
|----------|------|--------------|
| `splent-validate.yml` | On every push to `main` (or the `branch` you set) and every pull request, unless only the product's `README.md` changed, and by hand | Resolves and [validates](/cli/product/validate) the product, checks the committed deploy artifacts match [`product:build --no-image`](/cli/product/build), audits the bundles and runs [`check:images`](/cli/check/images) and [`check:vendor`](/cli/check/vendor). Other jobs run [`splent lint --target app`](/cli/testing/linter) and the [tests](/foundations/continuous-delivery#the-features-tests) |
| `splent-upgrade.yml` | On the `upgrade_schedule` cron (every day at 06:00 UTC by default), and by hand | Runs [`feature:upgrade --yes`](/cli/feature/upgrade). When `pyproject.toml` changed, it pushes the branch `splent/feature-upgrades` and opens a pull request against `main` |

Features are cloned anonymously, so they must be readable without a token.

Tune both workflows in `pyproject.toml`, then run `splent product:sync-template <product> --ci` to write the change into them (see [`product:sync-template`](/cli/product/sync-template#continuous-integration)).

```toml
[tool.splent.ci]
upgrade_schedule = "0 3 * * *"   # every day at 03:00 UTC
tests = false                    # no tests job
branch = "master"                # pushes to master are validated, not main
```

Without `tests`, the tests job is left out when it cannot run a server the features need (see [The servers the features need](/foundations/continuous-delivery#the-servers-the-features-need)).

The commands that change the features also update the workflows, unless you edited them (see [Keeping the workflows in step](/foundations/continuous-delivery#keeping-the-workflows-in-step)).

---

## Errors

| Message | What to do |
|---------|------------|
| `A product is currently selected: <product>` | Run `splent product:deselect`, or pass `--no-select` |
| `'<name>' is not a valid product name` | Use lowercase letters, digits and underscores, starting with a letter or underscore |
| `The product '<name>' already exists at <path>` | Pick another name, or pass `--force` |
| `'<name>' is the name of a SPLENT repository, not a product` | Pick another name. `--force` never replaces `splent_framework`, `splent_cli`, `splent_docs`, a `splent_feature_*` or a `splent_spl_*` |
| `<path> is not a SPLENT product: <reason>` | `--force` only replaces a directory whose `pyproject.toml` has `[tool.splent]` and no `[tool.splent.contract]`. Nothing was changed |
| `This workspace knows no SPL models.` | Start one with `splent spl:create <name>`, or pass `--spl <name> --spl-doi <doi>` |
