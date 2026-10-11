---
layout: default
title: product:build
parent: Product Release & Deploy
grand_parent: SPLENT CLI
permalink: /cli/product/build
nav_order: 1
---

# product:build
{: .no_toc }

Write the product's deploy bundle, `deploy/`, and the files its production image is built from, then build the image. Everything it writes is versioned with the product, so a clone of the repository deploys with `docker compose` alone and builds the same image.

{: .note }
> [Build, deploy and release](/foundations/build-deploy-release) tells this command apart from `product:deploy` and `product:release` and shows how the three fit together.

{: .warning }
> **Heavy command.** Unless you pass `--no-image`, this builds a multi-stage production Docker image (installs the framework, the CLI and the pinned features from PyPI, or a feature from its git tag on the forge when its version is not on PyPI, and compiles frontend assets with Webpack). Expect several minutes on a first run.

---

## Usage

```
splent product:build [--no-image]
```

## Options

| Option | Description |
|--------|-------------|
| `--no-image` | Skip building the Docker image. Every file described below is still written. |


---

## The pinned releases on disk

The build reads every feature's env file, compose file and `[tool.splent.config]` from the release the product pins, which is the work of [`product:resolve`](/cli/product/resolve). So before anything else `product:build` checks that every pinned feature of the prod selection is in `.splent_cache` and linked in `<product>/features/` at that version. When one is not, it writes nothing and stops.

```
  The build reads the releases pyproject.toml pins, and these are not resolved in this workspace.
    splent_feature_apikeys@v0.2.1       not in .splent_cache
    splent_feature_spl_registry@v0.3.0  not linked in my_product/features/

  Run splent product:resolve and build again.
```

Editable features are not checked here. Feature readiness rejects them in the pre-flight. [`product:derive --prod`](/cli/product/derive) runs `product:resolve` before the build, so it never stops here.

Before 1.28.2 the build carried on with a warning per feature and read the settings of whatever checkout of the feature sat at the workspace root, usually an older one. The deploy template then lacked every setting the old checkout did not declare, the next `product:deploy` removed those settings from the operator's env file, and the image carried links naming the old versions, which the framework reported at boot as `Using available version`.

## Pre-flight checks

Before generating any artifacts, `product:build` runs a 4-phase pre-flight sequence.

| Phase | Name | What it validates | Runs when |
|-------|------|-------------------|-----------|
| 0 | **pyproject sanity** | Fails when one feature appears twice across `features`, `features_dev` and `features_prod` (same name, whatever the namespace or version), or when `[tool.splent].spl` names an SPL whose model is not available. Inconsistent namespaces (`splent_io` vs `splent-io`) only print a warning. The legacy `[tool.splent.uvl]` key is not checked here. Phase 1 resolves it. | Always |
| 1 | **SAT** | The prod feature selection (base list plus `features_prod`) is satisfiable under the UVL variability model, whatever `SPLENT_ENV` is set to. | Always |
| 2 | **Contracts and refiners** | No ERROR-level conflicts between the contracts of the declared features (route or blueprint name collisions), and no collision between the refiners of the prod selection, the product part of the [refinement phase](/cli/product/validate#phase-4-refinement) of `product:validate`. | Always |
| 3 | **Feature readiness** | Every prod feature is versioned, and each version is on PyPI or tagged on the forge (the image then installs the git tag, and a warning names those features). A feature declared **without** a version fails this phase. The production image would install it as a bare package name, and pip serves whatever PyPI already has under that name, which is not your local checkout. | Build mode only |

Phase 0 aborts early if it fails, and later phases are skipped. If any other phase fails, the build is also aborted. A hidden `--skip-preflight` flag bypasses the whole pre-flight; `product:derive --prod` uses it because it has just run phases 0 to 2 itself.

---


## What it writes

Every path below is relative to the product. The build writes them in this order, from the releases the product pins, and `product:release` writes the same ones for the version it releases and commits them with it.

| Path | What it is | Why it is versioned |
|------|------------|---------------------|
| `deploy/.env.example` | Every production setting, merged from the product and its features. The secrets are empty and marked `# required` | A host copies it to `deploy/.env` and fills in the required values |
| `deploy/features/<service>/` | The Dockerfiles and supporting files of the features' own services | The compose file builds those services and mounts those files from here |
| `deploy/docker-compose.yml` | Every service of the product and its features, in one Compose project that runs with Docker alone | A host runs it after a `git clone`, with nothing else installed |
| `deploy/docker-compose.build.yml` | Only when the product's releases publish an image. An override that builds the web image from the repository instead of pulling it | A host that prefers to build finds it in the clone |
| `deploy/README.md` | How to run the bundle, which values are required and how to upgrade | For whoever runs the server |
| `pyproject.toml`, the `[tool.splent.runtime]` table | The framework, the CLI and gunicorn the image installs from PyPI, at pinned versions | The image is built from the repository alone, and installs what the table says |
| `docker/requirements.lock` | Every third-party package the image installs, at the version the last image build resolved | Two builds of one commit install the same set |
| `splent.contracts.json` | The refinement metadata of every feature | The framework in the image reads it, since the features installed with pip carry no `pyproject.toml` |
| `docker/spl/<spl>/` | The UVL model the product pins | The image copies it, so the features load in the order its constraints give |

Then, unless `--no-image` is given, it builds the image `<product>:<version>`, tagged `<product>:latest` too, on the local Docker daemon (see [Docker image](#docker-image)).

The real settings of a deployment, `deploy/.env` and the `deploy/.env.base` next to it, are written by [`product:deploy`](/cli/product/deploy) and never leave the host. The product's `.gitignore` keeps every `.env` and `.env.*` file out of git except the `*.example` templates.

A clean clone needs all the files in the table, so the build asks git whether the product's `.gitignore` leaves any of them out, and warns when it does. The rules of a product created before the bundle sometimes ignored `splent.contracts.json` or `docker/spl/`.

```
  .gitignore leaves out what a clean clone needs to deploy and build the image: splent.contracts.json, docker/spl.
  Remove the rules that match them from the product's .gitignore.
```

[`product:release`](/cli/product/release) refuses to run while that is so. When a build changes any of these files, commit the diff.

### Files from before the bundle

Earlier versions wrote the deploy files into `docker/`. The build removes what they generated there, `docker/docker-compose.deploy.yml`, `docker/.env.deploy.example` and `docker/features/`, and says so for each.

```
  removed  docker/docker-compose.deploy.yml, now in deploy/
```

Before CLI 1.33.0 the framework and the CLI were pinned in `docker/requirements.prod.txt`. The build writes them to [`[tool.splent.runtime]`](#toolsplentruntime-in-pyprojecttoml) instead, then removes the file and says so.

```
  removed  docker/requirements.prod.txt, now [tool.splent.runtime]
```

It never touches `docker/.env.deploy`, the operator's settings of an older deployment. [`product:deploy`](/cli/product/deploy#a-deployment-made-before-the-bundle) moves that file to `deploy/.env` with every value in it.

---

## The deploy bundle

### `deploy/.env.example`

Merges environment variables in four layers, weakest first.

- every feature's env file, from its docker directory (`.env.prod.example` preferred, otherwise `.env.example`)
- every feature's `[tool.splent.config]`, from its own `pyproject.toml`
- the product's `[tool.splent.config]`
- the product's env file (`docker/.env.prod.example` preferred, otherwise `docker/.env.example`)

Within each of the two feature layers the feature declared later wins. So any feature's `pyproject.toml` beats every feature's env file. The product's own file is configuration and a feature's file is a default, so the product always wins. `product:env --merge` uses the same function, so dev and the deploy template agree.

Additional processing.

- **Removes `FEATURE_HOST_DIR` variables**. These reference host paths of the workspace, which a production host does not have. The files they pointed at are copied into `deploy/features/` (see [below](#feature-services-deployfeatures)) or baked into a feature's image.
- **Forces `SPLENT_ENV=prod`** in the output.
- **Resolves `__PRODUCT__`** placeholders to the actual product name (`__PRODUCT___web` becomes `<product>_web_deploy`, the production web container).
- **Applies port offset** to feature port variables only (same logic as `product:env --merge`).
- **Sets `SPLENT_NETWORK`** to the product's own Docker network, the one `product:up --prod` uses. The bundle itself runs on its own Compose project network.
- **Leaves the secrets empty and marks them required.** A value a template writes as `<SET>` has nothing sensible to default to. `MARIADB_DATABASE`, `MARIADB_USER` and `MARIADB_TEST_DATABASE` are the exception, and get `<product>_db`, `<product>_db_user` and `<product>_db_test`, since nobody needs to choose what the database is called. Every other one (`SECRET_KEY`, the database passwords, a feature's secret such as `AUTODEPLOY_SECRET`) is written empty, because a value committed in an example is no secret, below a marker comment. The compose file then [refuses to start](#deploydocker-composeyml) until each one is set.

  ```
  # required: docker compose up refuses to start until this is set. A long random string will do: openssl rand -hex 32
  SECRET_KEY=
  ```
- **Sets `SPLENT_IMAGE`** to the published image, as a live line marked `# user-tunable`, when the product's releases publish one (see [Web image](#deploydocker-composeyml)).
- Keeps the `# user-tunable` markers, so `product:deploy` knows which values belong to the operator.
- **Appends the optional settings** the file does not set (`SPLENT_TRUSTED_PROXIES`, `GUNICORN_WORKERS`, `GUNICORN_TIMEOUT`, `SPLENT_COOKIE_SECURE`, `SPLENT_IMAGE`, `SPLENT_WEB_PORT`, `SPLENT_DB_PORT`, `MAX_CONTENT_LENGTH`), commented out with their explanation, after a line `# Optional settings. Uncomment a line to use it.` See [Environment files](/foundations/sources-of-truth/env-files#optional-settings-in-deployenv).

### `deploy/docker-compose.yml`

Merges Compose definitions from these sources.

- the product (`docker/docker-compose.prod.yml` preferred, otherwise `docker/docker-compose.yml`)
- all feature docker directories (`docker-compose.prod.yml` preferred, otherwise `docker-compose.yml`)

When merging, the following rules apply.

- `services`. Features are merged on top of the product, so a feature service replaces a same-named product service (or one from an earlier feature). **A warning names the feature that overrides the service** (`Service '<name>' overridden by: <feature>`).
- `networks` and `volumes`. Dictionaries are merged
- **Port conflicts**. The command warns if two services expose the same host port in the merged compose file.
- **Restart policy**. Every service that does not say how it restarts gets `restart: unless-stopped`, the product's and every feature's alike. A host reboot, a Docker daemon restart or an out of memory kill no longer leaves the product down until somebody notices, and an operator's own `docker stop` (or `product:deploy --down`) still keeps it down. A service that sets `restart` itself, or a `deploy.restart_policy`, keeps its own.
- **Healthchecks**. The web service (`<product>_web_deploy`) gets a healthcheck unless it has one. It asks `http://127.0.0.1:5000/` with Python's `http.client` from inside the container, since Python is the one interpreter every production image has, and any answer below 500 counts as healthy. A product without a public home answers 302 or 404 at `/`, which still proves gunicorn and the app are serving. A refused connection, a timeout or a 5xx does not. It runs every 30 seconds, with a 5 second timeout and 3 retries, after a 180 second start period that covers a cold start, which runs every migration first. A MariaDB database service without a healthcheck gets the scaffold's `mariadb -e 'SELECT 1'` probe.

A feature service that runs once and exits, an init or migration job, must say `restart: "no"`, quoted. YAML reads a bare `no` as `false`, which Compose rejects, so the build writes a `false` back as `"no"` and the job still does not restart. Without any `restart`, the job would get `unless-stopped` and run again after every exit. See [Features that run a server](/foundations/feature-docker-services#restart-and-health-in-production).

Then the build makes the merged file run with nothing but Docker.

- **The project is named in the file**, `name: <product>_deploy`, so it is the same whichever directory Compose runs from, and so are the volume names. They are the ones the deployments made before the bundle used, since `product:deploy` ran those under the same project.
- **No external network.** Every SPLENT compose file joins the development network as an external one (`splent_network`, resolved through `SPLENT_NETWORK`), which somebody has to create first. The bundle drops every network declared `external`, and its services meet on the project's own network, `<product>_deploy_default`, which Compose creates.
- **Every `env_file` is `.env`**, the bundle's own `deploy/.env`. An entry that names any env file (`.env`, `.env.deploy`, `../deploy/.env` and the like) is rewritten to it. A bind mount of an `.env.deploy` file into a container is dropped, since the settings arrive through `env_file`.
- **The ports are settings.** A literal host port of the web service (`<product>_web_deploy`) becomes `${SPLENT_WEB_PORT:-<port>}`, and one of the database service (`<product>_db_deploy`) `${SPLENT_DB_PORT:-<port>}`, with the old number as the default. The web container reaches the database over the project network, so the published database port only serves tooling on the host, and a bind host of `${SPLENT_DB_BIND_HOST:-0.0.0.0}`, the default of older templates, becomes `${SPLENT_DB_BIND_HOST:-127.0.0.1}`, loopback unless `deploy/.env` says otherwise.
- **Web image.** The web service runs `${SPLENT_IMAGE:-<image>}`, whatever image the product's compose file named. When the product's releases publish an image, `<image>` is the `stable` tag of the first registry the product lists ([`product:release`](/cli/product/release#image-registries) publishes it), and the service has no `build:` entry. That needs a release tag (`v*`) in the product's repository and an `origin` remote whose organization the registry files the image under. Otherwise `<image>` is `<product>:<version>`, and the service gets a `build:` entry with `..` as context and `docker/Dockerfile.<product>.prod` as Dockerfile, so `docker compose up` builds it from the repository the bundle sits in, on the first run or whenever `--build` is given. See [Running a published image](/cli/product/deploy#running-a-published-image).
- **Required settings.** Every key `.env.example` marks `# required` is listed under `x-required`, an extension field at the top of the file, as `${KEY:?KEY is required, set it in .env}`. Compose fills in the whole file before it starts anything, extension fields included, so `docker compose up` refuses to start any service while one of them is unset or empty, and names it. The list only checks, and the web and database containers still take their settings from `env_file` alone, so a variable the shell happens to export cannot hand the web container one password and the database another.

```yaml
name: my_first_app_deploy
x-required:
  SECRET_KEY: ${SECRET_KEY:?SECRET_KEY is required, set it in .env}
  MARIADB_PASSWORD: ${MARIADB_PASSWORD:?MARIADB_PASSWORD is required, set it in .env}
  MARIADB_ROOT_PASSWORD: ${MARIADB_ROOT_PASSWORD:?MARIADB_ROOT_PASSWORD is required, set it in .env}
services:
  my_first_app_web_deploy:
    image: ${SPLENT_IMAGE:-git.splent.io/my-org/my_first_app:stable}
    container_name: my_first_app_web_deploy
    env_file:
    - .env
    ports:
    - ${SPLENT_WEB_BIND_HOST:-0.0.0.0}:${SPLENT_WEB_PORT:-5591}:5000
    # ...
  my_first_app_db_deploy:
    image: mariadb:11.4
    env_file:
    - .env
    ports:
    - ${SPLENT_DB_BIND_HOST:-127.0.0.1}:${SPLENT_DB_PORT:-33651}:3306
    # ...
```

Products created with CLI 1.28.0 or later carry the restart policy and the web healthcheck in their own `docker-compose.prod.yml` too, and those created with a CLI that writes the bundle also the port variables and the loopback database. An older product gets all of them on its next build, since they are applied to the merged file and its own compose file is left as it is.

### `deploy/docker-compose.build.yml`

Written only when the web service runs a published image, and removed when it does not. It points the web service back at the repository.

```yaml
services:
  my_first_app_web_deploy:
    image: my_first_app:1.0.4
    build:
      context: ..
      dockerfile: docker/Dockerfile.my_first_app.prod
```

A host that would rather build the image than pull it runs `docker compose -f docker-compose.yml -f docker-compose.build.yml up -d --build` in `deploy/`.

### `deploy/README.md`

How to run the bundle, written for whoever runs the server. It names the required settings, says which image the web service runs, and gives the commands to start and to upgrade, `git pull`, `docker compose pull` and `docker compose up -d` for a published image, or `git pull` and `docker compose up -d --build` when the bundle builds it. It ends by saying the directory is generated, so a change belongs in the product and a new `splent product:build`.

### Feature services, `deploy/features/`

Before merging compose files, `product:build` processes each feature's `docker/` directory.

`deploy/features/` is emptied at the start of every build and filled again from each feature's `docker/` directory. An upgraded feature therefore ships its current files, and a removed feature leaves nothing behind. Files added by hand under `deploy/features/` are removed on the next build, so extra snippets (for example nginx locations) belong in the feature's own `docker/` directory. A symlink in place of `deploy/features/` is removed and never followed. The rebuilt tree belongs to the owner of the product directory.

1. **Copies Dockerfiles**. For features with `build:` directives, the Dockerfile (and any supporting files in the feature's `docker/` directory, excluding compose and `.env` files) is copied to `<product>/deploy/features/<service>/`. Bytecode (`__pycache__`, `*.pyc`) in a copied directory is left out.
2. **Copies supporting assets**. For all features with a `docker/` directory (even those without a custom Dockerfile), supporting files such as config templates and scripts are copied to `deploy/features/<service>/`. This ensures files needed by bind mounts (e.g., nginx templates) are in the bundle.
3. **Rewrites bind mounts**. Volume mounts that reference `${*FEATURE_HOST_DIR}` are rewritten to `${SPLENT_HOST_DEPLOY_DIR:-.}/features/<service>/<path>`, the copy made in step 2. The bundle never carries an absolute path of the machine that built it, because it is versioned and cloned onto other hosts. With the variable unset, Compose resolves `.` against the compose file, which is `deploy/` on any host that runs Compose natively. The CLI sets `SPLENT_HOST_DEPLOY_DIR` to the host path of `<product>/deploy` only when it runs the bundle from inside its own container (`product:deploy` and `product:down`), because there the compose file lives under `/workspace/` while the Docker daemon mounts host paths.
4. **Rewrites `build:` directives**. The build context becomes `features/<service>`, the copied location inside `deploy/`, and the service gets the image name `splent/<service>:latest` unless it names one.

Earlier versions also mounted the env file into the web container. The bundle hands the container its settings through `env_file` only.

---

## The image's inputs

### `[tool.splent.runtime]` in `pyproject.toml`

What the production image installs from PyPI besides the features. It lives in the product's `pyproject.toml`, next to the features in `[tool.splent]`, so every version the image installs from SPLENT is in one file.

```toml
# What the production image installs besides the features. splent
# product:build keeps splent_framework and splent_cli at the versions this
# product is built with; a bare version means exactly that version.
[tool.splent.runtime]
splent_framework = "1.18.1"
splent_cli = "1.33.0"
gunicorn = ">=23,<24"
```

Each entry is a package and its version. A bare version (`"1.18.1"`) means exactly that one, and anything else is a pip specifier used as written (`">=23,<24"`, `"==23.0.0"`). [`product:create`](/cli/product/create) writes the table, and every build keeps two of its entries current.

- `splent_framework` is `[project].version` of the workspace's `splent_framework/pyproject.toml`, the framework development ran against, or the installed `splent_framework` package when the workspace has no checkout.
- `splent_cli` is the version of the CLI running the build.

Every other entry is the product's. The build leaves gunicorn's range, or a package the product added, as it is. It only writes `pyproject.toml` when a pin moves, keeping its comments and layout, and then says which.

```
✅ Pinned splent_framework 1.18.1, splent_cli 1.33.0, gunicorn >=23,<24 in pyproject.toml [tool.splent.runtime]
```

The framework and the CLI only move when they are released, so their pins are versions PyPI serves or is about to. The build then asks PyPI, and when PyPI says it does not serve one of them it warns and carries on, and the image build fails at that `pip install`.

```
  PyPI does not serve splent_framework==1.18.2, so the image cannot install it. Release it first.
```

When PyPI cannot be reached, nothing is said. Where the build only warns, [`product:release`](/cli/product/release#deployable-guard) refuses to run.

### `docker/requirements.lock`

Every third-party package the image installs (Flask, SQLAlchemy and the rest of what the framework, the CLI and the features depend on), each at an exact version. The Dockerfile applies it as a constraint on every `pip install`, so a clone of a commit builds the set that commit's image had, whenever it is built. SPLENT's own packages and the product are not in it, because their versions are pinned where they are chosen.

```
# Every third-party package the production image installs, at the version
# the last build resolved. Written by splent product:build and
# product:release from the image itself. Do not edit it.
alembic==1.20.0
babel==2.18.0
...
```

It is read back from the image itself with `pip freeze`. A build that makes the image resolves afresh, without the current lock, and writes what it installed (`✅ Pinned 45 third-party package(s) in docker/requirements.lock`), and [`product:release`](/cli/product/release) does the same before its commit, so every release picks up the fixes PyPI has and the tag pins exactly what its image runs. `--no-image` leaves the lock as it is, and a product that has none yet gets one with no pin, which constrains nothing until the first image build.

### Refinement metadata (`splent.contracts.json`)

The production image installs features with pip, without their `pyproject.toml`. The build therefore writes `<product>/splent.contracts.json` before it builds the image (also with `--no-image`). The framework reads each feature's `[tool.splent.refinement]` and `[tool.splent.contract.extensible]` from that file. Every feature of the build (base plus `features_prod`) is listed, even one that declares neither. A feature whose `pyproject.toml` cannot be found is left out with this warning.

```
  No pyproject.toml found for <features>, so their refinement metadata is not in splent.contracts.json.
  Run 'splent product:resolve' and build again.
```

### The SPL model in the image

The framework orders features, and so their migrations, by the constraints of the product's UVL model, and it looks for the model in the SPL's working copy or in `.splent_cache/spls/`. A production image has neither, since its build context is the product alone, and every boot used to warn that features load in `pyproject.toml` order. The build therefore stages the model inside the product, in `docker/spl/<spl>/`, as a cache entry (`<spl>.uvl` beside a `metadata.toml` that records the pin), and the production Dockerfile copies it to `.splent_cache/spls/` in the image, where the framework and the CLI find it through their ordinary lookup.

The image ships the model the product pins, never an unpublished working copy.

| Situation | What the image ships |
|-----------|----------------------|
| The working copy of the SPL matches the published model the product pins (from the cache, or fetched by its DOI) | that model |
| The working copy differs from the published model | the published model, with a warning to publish the model and pin the product to the new DOI to ship the edits |
| The published model cannot be had to compare (no network, no cache) | the working copy, recorded with no DOI or version, with a warning to run `splent spl:fetch <spl>` and build again |
| The pin has no DOI | the working copy, as is, since there is nothing published to compare with |
| No model anywhere | nothing, with a warning that features will load in `pyproject.toml` order. A copy an earlier build staged for the same pin is kept and shipped instead |

`docker/spl/` is rebuilt on every build, like `deploy/features/`, so a product that changed or dropped its SPL never ships the old model. It is staged once the deploy files are written and before the image is built, also with `--no-image`, and the build prints `✅ Staged the UVL model: <path>`. [`product:release`](/cli/product/release) stages it for the version it releases and commits it, so a clone of the release tag builds an image with the model. A product created with an older CLI needs the Dockerfile step that copies it, which `splent product:sync-template <product> --docker` adds.

### Docker image

Unless `--no-image` is given, the command builds the production image with the product's own repository as its only build context.

```
docker build -t <product>:<version> -t <product>:latest -f <product>/docker/Dockerfile.<product>.prod <product>
```

The version is `[project].version` of the product's `pyproject.toml`. When `docker/Dockerfile.<product>.prod` does not exist, the build prints a warning that says to run `splent product:sync-template`, skips the image and still finishes. [`product:release`](/cli/product/release) builds the image with the same command, and a host that builds from the bundle does the same through Compose, so all three build the same image from the same files.

The Dockerfile copies the product (`COPY . <product>/`), puts the staged model where the framework looks for it, installs what `[tool.splent.runtime]` pins (it stops with `[tool.splent.runtime] is missing from pyproject.toml. Run splent product:build.` when the table is not there), installs the product, installs every feature with `splent feature:pip-install`, from PyPI at its pinned version or from its git tag when PyPI does not serve it, and compiles the frontend assets with `feature:compile --prod`. A feature that fails to compile stops the build. Nothing comes from your working copies, and no framework checkout is needed. Node.js, which only the asset compilation needs, is copied from the official `node:22-trixie-slim` image into the build stage, never fetched by a script at build time, and the build stage deletes the product's `node_modules` and pip's `build/` tree once the assets are compiled. The runtime stage is a slim Python image that receives the installed packages and the product, and nothing of the toolchain. Both stages run on the same Debian release (`python:3.13-trixie` and `python:3.13-slim-trixie`), so the packages the build stage compiles run on the runtime's libraries. The Python patch release follows the image, which is how its security fixes arrive.

The app never runs as root. The image creates the user `splent` (uid 10001), which owns the product's files. The container starts as root for one thing only. The entrypoint finds every named volume mounted into it, hands whatever root owns there to `splent`, and then runs itself again as `splent` with `setpriv`, so the migrations and gunicorn run unprivileged. A deployment whose volumes an older image filled as root is handed over on its first start, with a line per volume (`handing what root owns in <path> to splent`), and a file a `docker exec` leaves as root later is handed over on the next start.

`SPLENT_FORGE_HOST`, `SPLENT_FORGE_SSH_HOST`, `SPLENT_FORGE_SSH_PORT` and `SPLENT_FORGE_API` are forwarded as build args when set, so features installed from their git tag come from the right forge. The forge token is never forwarded (build args are recorded in the image), so those repositories must be readable anonymously.

The runtime stage installs `mariadb-client`, which provides `mariadb` and `mariadb-dump` (and the older `mysql` and `mysqldump` names), so [`db:dump`](/cli/database/dump), [`db:restore`](/cli/database/restore) and [`db:console`](/cli/database/console) work inside the production container.

The build context is filtered by `docker/Dockerfile.<product>.prod.dockerignore`, which BuildKit reads next to the Dockerfile. Its paths are relative to the product. It leaves out git data, `node_modules`, caches and bytecode, `.forgejo` and `.github`, the development links in `features/`, the per-machine `.splent/` and `splent.manifest.json`, the deploy bundle `deploy/` (which runs the image and is not part of it), logs, `.bak` copies, SQL dumps and `.tar.gz` files, runtime data that lives on volumes (`archive`, `protected_uploads`, `src/*/static/uploads`), the source data of a content import (`migration`), and every `.env` and `.env.*` file except `docker/.env.example` and the `docker/.env.*.example` templates. The builder stage also deletes any `docker/.env*` file other than the templates, so the image carries no environment file whichever builder runs it. The container gets its settings from `deploy/.env` when it starts.

A product created with an older CLI has a Dockerfile this build cannot feed. Before CLI 1.31.0 it copied `splent_framework/` from the workspace, which the product's own context does not have, and before CLI 1.33.0 it installed `docker/requirements.prod.txt`, which the build no longer writes. The build recognises both and stops before the image, naming the command that fixes it, and [`product:release`](/cli/product/release#deployable-guard) refuses to run for the same reason.

```
❌ docker/Dockerfile.my_first_app.prod comes from an older CLI, it installs docker/requirements.prod.txt, which [tool.splent.runtime] in pyproject.toml replaces.
   Run 'splent product:sync-template my_first_app --docker' and build again.
```

`splent product:sync-template <product> --docker` brings the current Dockerfile and its ignore file.

Before writing anything, the command also warns about features declared without a version and asks whether to continue. With the pre-flight on, phase 3 has already refused them, so this prompt is only reached when the pre-flight is skipped (`product:derive --prod`).

---

## Output files

```
<product>/
├── deploy/
│   ├── .env.example
│   ├── docker-compose.yml
│   ├── docker-compose.build.yml   only when releases publish an image
│   ├── README.md
│   └── features/<service>/        rebuilt on every build
├── docker/
│   ├── requirements.lock          rewritten by every image build
│   └── spl/<spl>/                 rebuilt on every build
├── pyproject.toml                 [tool.splent.runtime] kept current
└── splent.contracts.json
```

All of them are versioned with the product. Unless `--no-image` is given, the image `<product>:<version>` (also tagged `<product>:latest`) is left on the local Docker daemon.

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- The product must include a `docker/` directory.
- To build the image, PyPI must serve the framework and the CLI versions `[tool.splent.runtime]` pins. No `splent_framework` checkout is needed, although when the workspace has one its version is the one pinned.
- Features are read from `pyproject.toml` (not from filesystem glob). Only features declared in `[tool.splent].features` and `[tool.splent].features_prod` are included in the build.
