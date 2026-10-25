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

Scaffolds a new product in the workspace, with its Docker files, scripts, `src/` and a `pyproject.toml` pinned to an SPL model. The product has **no features** yet, and nothing is installed, built or running.

{: .warning }
> `product:create` only writes the scaffold. To get a running product, run these next.
> 1. `product:select` makes it the active product, or `SPLENT_APP=<product_name> splent <command>` names it for each command and leaves the selection alone (see [Another product for one command](/cli/product/select#another-product-for-one-command)).
> 2. `product:configure` chooses its features.
> 3. `product:resolve` links them.
> 4. `product:derive --dev` builds and starts it (images, database, migrations, server).

---

## Example

```bash
splent product:create sample_splent_app
```

The name must be unique in the workspace and a lowercase Python identifier (letters, digits and underscores, not starting with a digit), because it becomes the package under `src/`. Any other name is refused.

## Options

| Option | Description |
|--------|-------------|
| `--spl NAME` | The SPL model to derive from. Without it, the command lists the models the workspace knows and asks. |
| `--spl-doi DOI` | The DOI of a model this workspace has never seen, recorded in `[tool.splent.spl_model]`. A DOI other than the one the workspace knows records only that DOI and the mirror, and inherits no version, file or concept DOI from another deposit. |
| `--force` | Replace an existing product. The old tree is moved aside and deleted only once the new one is written, so a failure puts it back. See [Special cases](#special-cases). |
| `--no-select` | Create the product while another one is selected, and leave that one selected. The workspace `.env` is not written. |
| `--features-file PATH` | Accepted and ignored. |

---

## What it does

1. Picks the SPL model. It offers the working copies, the cache, the models other products of the workspace pin, and the sample line `sample_splent_spl`, whose DOI ships with the CLI.
2. Fetches the model from UVLHub when it is not on disk, and records the pin (mirror, DOI, concept DOI, version and file name) under `[tool.splent.spl_model]`, so any clone can resolve it.
3. Renders the templates into `<workspace>/<product_name>/`.
4. Derives the ports from `crc32(<product_name>) % 1000` (see [Port offset](/foundations/port-offset)), web `5000+offset`, database `33060+offset` and Locust `8089+offset`, and warns when one collides with a port in another product's `docker/docker-compose.dev.yml`.

Add features afterwards with [`product:configure`](/cli/product/configure), or one by one with [`feature:attach`](/cli/feature/attach) or [`feature:add`](/cli/feature/add).

## What it writes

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

### `pyproject.toml`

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

`spl` names the SPL model, which is never stored in the product. It is resolved from the working copy `splent_spl_<name>/`, then `.splent_cache/spls/`, then downloaded from UVLHub by the DOI in `[tool.splent.spl_model]`. `[tool.splent.runtime]` is what the production image installs besides the features, and [`product:build`](/cli/product/build#toolsplentruntime-in-pyprojecttoml) keeps the framework and the CLI current. The file also declares the layout hooks of `base_template.html` under `[tool.splent.layout]`.

### Startup scripts

They run in numbered order. The dev entrypoint runs `00` to `05_0`. The prod entrypoint skips `00`, `01` and `02_1` and ends with `05_1`.

| Script | Purpose |
|--------|---------|
| `00_core_requirements_dev.sh` | Install the workspace's framework and CLI editable, again when a new version or dependency of theirs was released since |
| `00_install_features.sh` | Pip-install every declared feature (state `installed`) |
| `01_compile_assets.sh` | Build the frontend assets with Webpack, as the workspace's owner |
| `02_0_db_wait_connection.sh` | Wait for MariaDB |
| `02_1_db_create_db_test.sh` | Create the test database |
| `02_2_db_create_splent_migrations.sh` | Create the `splent_migrations` table |
| `03_initialize_migrations.sh` | Run `splent db:upgrade` once, under a lock of the database server (state `migrated`), recording whether the database was fresh. `SPLENT_MIGRATE_ON_START=check` migrates nothing and refuses to start on a schema that is not at head, `off` does neither ([Startup script integration](/framework/database#startup-script-integration)) |
| `04_handle_migrations.sh` | On a fresh database with `RUN_DB_SEED=true`, outside production, `splent db:seed -y` |
| `05_0_start_app_dev.sh` | Start the Flask dev server, as the workspace's owner. Features reach `active` when the framework loads them, not in this script |
| `05_1_start_app_prod.sh` | Start the production server |

`RUN_DB_SEED` is `true` in `.env.dev.example` and `false` in `.env.prod.example`, so a development product seeds itself the first time it starts on an empty database, and never after. Run [`db:seed`](/cli/database/seed) to seed by hand.

The development container runs as root, which pip needs to install into the image. What it wrote into the working copies stayed root's, and the owner's next release could not rewrite it: the egg-info of each install, the bundles webpack built, the bytecode and uploads of the app, and the session store under `/tmp` the tests, run as the owner, could not write to. Since CLI 1.45 the scripts give what pip wrote back to whoever owns the workspace, and run webpack and the app as that user (with `setpriv`), after giving back what root left in the product, the uploads and `/tmp`. The web container writes bytecode under `/tmp/splent-pycache`, away from the working copies, whoever runs Python there. A workspace root owns keeps root.

The dev server reloads on a change to the code it runs, and nothing else. Flask's reloader watches every directory on `sys.path` and the product's whole folder for `*.py`, `*.pyc` and `*.zip`, so a zip the app wrote under `src/instance` restarted it in the middle of the request writing it, and test runs or edits to the CLI restarted every product. `instance` and `uploads` directories, `node_modules`, bytecode, zips and the CLI's checkout no longer count.

A product created with an older CLI gets these scripts with [`product:sync-template`](/cli/product/sync-template), and they take effect when its web container restarts.

### Docker files

| File | What it does |
|------|--------------|
| `Dockerfile.<product_name>.dev` | Installs the workspace's `splent_framework` (with its `dev` extra, which brings `pytest`) and `splent_cli` in editable mode, then the product |
| `Dockerfile.<product_name>.prod` | Builds with the product as its only context, installs the framework and CLI pinned in `[tool.splent.runtime]`, and copies the SPL model `product:build` stages in `docker/spl/` (see [the SPL model in the image](/cli/product/build#the-spl-model-in-the-image)) |
| `docker-compose.dev.yml`, `docker-compose.prod.yml` | Attach to the external network `${SPLENT_NETWORK:-splent_network}`. The merged product `.env` sets `SPLENT_NETWORK` to a network of the product's own, so two products never share one. The development web container has an init (`init: true`) that reaps the processes `docker exec` leaves behind, which otherwise pile up as zombies until the container can start no process |

`docker-compose.prod.yml` gives the web and database services `restart: unless-stopped`, and the web service a healthcheck and the image `${SPLENT_IMAGE:-<product_name>:latest}`, the local build unless `deploy/.env` names a [published image](/cli/product/deploy#running-a-published-image). It reads `../deploy/.env` and publishes `${SPLENT_WEB_PORT:-<web port>}` and `${SPLENT_DB_PORT:-<db port>}`, the database on loopback unless `SPLENT_DB_BIND_HOST` says otherwise. `.env.prod.example` sets `SPLENT_TRUSTED_PROXIES=1` (marked `# user-tunable`) and explains `GUNICORN_WORKERS`, `GUNICORN_TIMEOUT`, `SPLENT_COOKIE_SECURE` and `MAX_CONTENT_LENGTH`, commented out. See [Environment files](/foundations/sources-of-truth/env-files#what-the-production-template-carries). The deploy bundle that [`product:build`](/cli/product/build) writes runs on its own Compose network instead, so a host needs to create nothing.

The `.gitignore` keeps every real env file out of git, `deploy/.env` included, and keeps in what `product:build` writes for a clean clone, `deploy/`, `docker/requirements.lock`, `splent.contracts.json` and `docker/spl/`. Commit them when a build changes them.

### Error pages

`templates/400.html` and `401.html` are the pages the framework's default handlers render for those statuses. Each links the scaffold's `favicon.svg`, asks search engines not to index it, and has a translated title followed by `SITE_NAME` (or the product name). The 404 and the 500 come from the theme (`errors/404.html`, `errors/500.html`), through `handle_404` and `handle_500` in the scaffolded `errors.py`, so they wear the product's skin.

`base_template.html` is an [application shell](/framework/menus-and-shells#what-the-application-shell-provides): it draws the menu registry, `menu_sections()` in the sidebar and `user_menu_sections()` in the account menu, so the entries features register appear in a new product, and the menu slots features filled before the registry only while the registry has nothing for the account, never both. It opens the widget slots and blocks every application shell provides. It loads no font from a third party: the font stack falls back to the system's sans-serif where Inter is not installed, and a product that wants Inter ships it with its static files. Up to CLI 1.44 it drew the slots alone and loaded Inter from Google Fonts.

There is no `403.html`, so the framework draws the [403 page](/framework/application-initialization#forbidden-page) inside the product's `base_template.html`, and an account that cannot open a screen keeps its sidebar. A product that wants another page adds `templates/403.html`. [`check:product`](/cli/check/product#static-links) warns about any template link to a file of `static/` that does not exist.

### Continuous integration
{: #continuous-integration }

`.forgejo/workflows/` holds two Forgejo Actions workflows, which run once the product's repository is on the forge. Each job checks the product out into a directory of its own name, installs `splent_cli` and `splent_framework` from PyPI on Python 3.13, and points `SPLENT_FORGE_HOST` at the forge.

| Workflow | Runs | What it does |
|----------|------|--------------|
| `splent-validate.yml` (`SPLENT validate`) | On every push to `main`, every pull request, and by hand | Checks the product as a configuration of its line. [`product:resolve --prod --strict`](/cli/product/resolve) resolves the pinned releases, [`product:validate`](/cli/product/validate) checks the selection against the UVL model and the features' contracts, refiners and dependencies, and [`product:build --no-image`](/cli/product/build) writes the deploy artifacts as a server would. Then the features of development are resolved too and [`check:vendor`](/cli/check/vendor) fails on Keenthemes code in the product or any feature it pins. A second job lints the product's own code with [`splent lint --target app`](/cli/testing/linter), and a third runs the features' tests in this configuration once the first passes, then the product's own tests (see [The features' tests](/foundations/continuous-delivery#the-features-tests)) |
| `splent-upgrade.yml` (`SPLENT feature upgrades`) | On the `upgrade_schedule` cron, Mondays at 06:00 UTC by default, and by hand | Runs [`feature:upgrade --yes`](/cli/feature/upgrade), which pins the newest releases that install together, keep every migration history continuous and still validate. When `pyproject.toml` changed, it force pushes the branch `splent/feature-upgrades` and opens a pull request against `main`, `Upgrade the pinned features`, whose body is the upgrade log. Otherwise it prints `Every feature is at its newest compatible release.` A failed upgrade opens no pull request |

Features are cloned anonymously, so they must be readable without a token. Both jobs set `SPLENT_FORGE_TOKEN` and `GITHUB_TOKEN` to empty, because Forgejo's job token is scoped to the product's repository and would make the other repositories look missing. The upgrade workflow uses that token only to push its branch and open the pull request. When it cannot open one it says `The branch is pushed. A pull request for it is already open, or the token cannot open one.`

Neither workflow releases or deploys. Merging the pull request and running [`splent product:release`](/cli/product/release) stay a person's decision.

The schedule is a cron expression in `pyproject.toml`, `0 6 * * 1` when unset, read when the workflow is written. The tests job runs the servers the features declare in their compose files, and is left out when one of them is a server it cannot run (see [The servers the features need](/foundations/continuous-delivery#the-servers-the-features-need)). `tests = false` leaves it out in any case, and `tests = true` keeps it in.

```toml
[tool.splent.ci]
upgrade_schedule = "0 3 * * *"   # every day at 03:00 UTC
tests = false                    # no tests job
```

After changing either, run `splent product:sync-template <product> --ci` to write it into the workflows (see [`product:sync-template`](/cli/product/sync-template#continuous-integration)).

A new product has no features yet, so its tests job starts with the database alone. Each workflow's first line, `# splent-generated sha256 <hash>`, marks it as written by SPLENT, and while it stays as written the commands that change the features ([`product:configure`](/cli/product/configure), [`product:resolve`](/cli/product/resolve), `feature:add` and the others) write it again when the servers change. An edited workflow is left alone (see [Keeping the workflows in step](/foundations/continuous-delivery#keeping-the-workflows-in-step)).

### License

`product:create` chooses no license, and nothing it writes carries one, so add the `LICENSE` you choose. The framework and the features of the SPLENT catalog are LGPL-3.0-or-later, which lets a product built on them carry any license, a closed one included.

---

## Special cases

- **A product is selected.** Without `--no-select` the command stops, so a product is not created by mistake while you work on another, and nothing is written.
  ```
    A product is currently selected: <product>
    Run: splent product:deselect
    Or pass --no-select to create it and leave the selection as it is.
  ```
- **The directory exists.** Without `--force` the command stops with `The product '<name>' already exists at <path>. Use --force to overwrite it.`
- **`--force` on something that is not a product.** Only a directory whose `pyproject.toml` has `[tool.splent]` and no `[tool.splent.contract]` is replaced, and the names of SPLENT repositories (`splent_framework`, `splent_cli`, `splent_docs`, `splent_feature_*`, `splent_spl_*`) are refused. Nothing is changed.
  ```
  Error: '<name>' is the name of a SPLENT repository, not a product. --force only replaces an existing product.
  Error: <path> is not a SPLENT product: <reason>. --force only replaces an existing product, so nothing was changed.
  ```
  The reason is one of `it has no pyproject.toml`, `its pyproject.toml cannot be read`, `its pyproject.toml has no [tool.splent] table` or `its pyproject.toml declares [tool.splent.contract], so it is a feature`.
- **The model cannot be downloaded.** The product is still created, with a warning to fetch the model before deriving.
- **No DOI is known for the model.** The command says so and suggests `spl:publish` followed by `spl:pin`. Pass `--spl <name> --spl-doi <doi>` for a model this workspace has never seen.

## Requirements

- **Detached mode, or `--no-select`.** The command never selects the product it creates. Without `--no-select` no product may be selected, so run `splent product:deselect` first, or `SPLENT_APP= splent product:create <product_name>` to run it detached once.

## See also

- The [Tutorials](/tutorials) walk through a product from creation to deployment.
