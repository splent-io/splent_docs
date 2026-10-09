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

Build deployment artifacts (`.env.deploy.example` and `docker-compose.deploy.yml`) by merging the product and its features.

{: .note }
> [Build, deploy and release](/foundations/build-deploy-release) tells this command apart from `product:deploy` and `product:release` and shows how the three fit together.

{: .warning }
> **Heavy command.** Unless you pass `--no-image`, this builds a multi-stage production Docker image (installs pinned features from PyPI, or from their git tag on the forge when a version is not on PyPI, compiles frontend assets with Webpack). Expect several minutes on a first run.

---

## Usage

```
splent product:build [--no-image]
```

## Options

| Option | Description |
|--------|-------------|
| `--no-image` | Skip building the Docker image. Only generate the compose, env and `splent.contracts.json` files. |


---

## Pre-flight checks

Before generating any artifacts, `product:build` runs a 4-phase pre-flight sequence.

| Phase | Name | What it validates | Runs when |
|-------|------|-------------------|-----------|
| 0 | **pyproject sanity** | Fails when one feature appears twice across `features`, `features_dev` and `features_prod` (same name, whatever the namespace or version), or when `[tool.splent].spl` names an SPL whose model is not available. Inconsistent namespaces (`splent_io` vs `splent-io`) only print a warning. The legacy `[tool.splent.uvl]` key is not checked here. Phase 1 resolves it. | Always |
| 1 | **SAT** | The prod feature selection (base list plus `features_prod`) is satisfiable under the UVL variability model, whatever `SPLENT_ENV` is set to. | Always |
| 2 | **Contracts** | No ERROR-level conflicts between the contracts of the declared features (route or blueprint name collisions). | Always |
| 3 | **Feature readiness** | Every prod feature is versioned, and each version is on PyPI or tagged on the forge (the image then installs the git tag, and a warning names those features). A feature declared **without** a version fails this phase. The production image would install it as a bare package name, and pip serves whatever PyPI already has under that name, which is not your local checkout. | Build mode only |

Phase 0 aborts early if it fails, and later phases are skipped. If any other phase fails, the build is also aborted. A hidden `--skip-preflight` flag bypasses the whole pre-flight; `product:derive --prod` uses it because it has just run phases 0 to 2 itself.

---

## Description

This command generates two deployment-oriented files inside the product `docker/` directory. It also writes `<product>/splent.contracts.json`, described [below](#refinement-metadata-splentcontractsjson).

1. `.env.deploy.example`  
   Merges environment variables in four layers, weakest first.
   - every feature's env file, from its docker directory (`.env.prod.example` preferred, otherwise `.env.example`)
   - every feature's `[tool.splent.config]`, from its own `pyproject.toml`
   - the product's `[tool.splent.config]`
   - the product's env file (`docker/.env.prod.example` preferred, otherwise `docker/.env.example`)

   Within each of the two feature layers the feature declared later wins. So any feature's `pyproject.toml` beats every feature's env file. The product's own file is configuration and a feature's file is a default, so the product always wins. `product:env --merge` uses the same function, so dev and the deploy template agree.

   Additional processing.
   - **Removes `FEATURE_HOST_DIR` variables**. These reference host paths that do not exist in production (templates are baked into images or copied into `docker/features/`).
   - **Forces `SPLENT_ENV=prod`** in the output.
   - **Resolves `__PRODUCT__`** placeholders to the actual product name (`__PRODUCT___web` becomes `<product>_web_deploy`, the production web container).
   - **Applies port offset** to feature port variables only (same logic as `product:env --merge`).
   - **Sets `SPLENT_NETWORK`** to the product's own Docker network.
   - Keeps the `# user-tunable` markers, so `product:deploy` knows which values belong to the operator.

2. `docker-compose.deploy.yml`
   Merges Compose definitions from these sources.
   - the product (`docker-compose.prod.yml` preferred, otherwise `docker-compose.yml`)
   - all feature docker directories (`docker-compose.prod.yml` preferred, otherwise `docker-compose.yml`)

   When merging, the following rules apply.
   - `services`. Features are merged on top of the product, so a feature service replaces a same-named product service (or one from an earlier feature). **A warning names the feature that overrides the service** (`Service '<name>' overridden by: <feature>`).
   - `networks` and `volumes`. Dictionaries are merged
   - **Port conflicts**. The command warns if two services expose the same host port in the merged compose file.

### Feature Dockerfiles and supporting assets

Before merging compose files, `product:build` processes each feature's `docker/` directory.

`docker/features/` is emptied at the start of every build and filled again from each feature's `docker/` directory. An upgraded feature therefore ships its current files, and a removed feature leaves nothing behind. Files added by hand under `docker/features/` are removed on the next build, so extra snippets (for example nginx locations) belong in the feature's own `docker/` directory. A symlink in place of `docker/features/` is removed and never followed. The rebuilt tree belongs to the owner of `docker/`.

1. **Copies Dockerfiles**. For features with `build:` directives, the Dockerfile (and any supporting files in the feature's `docker/` directory, excluding compose and `.env` files) is copied to `<product>/docker/features/<service>/`.
2. **Copies supporting assets**. For all features with a `docker/` directory (even those without a custom Dockerfile), supporting files such as config templates and scripts are copied to `docker/features/<service>/`. This ensures files needed by bind mounts (e.g., nginx templates) are available in the deploy artifact.
3. **Rewrites bind mounts**. Volume mounts that reference `${*FEATURE_HOST_DIR}` are rewritten to `${SPLENT_HOST_DOCKER_DIR:-.}/features/<service>/<path>`, the copy made in step 2. The artifact never carries an absolute path of the machine that built it, because it is versioned and cloned onto other hosts. With the variable unset, Compose resolves `.` against the compose file, which is right on any host that runs Compose natively. The CLI sets `SPLENT_HOST_DOCKER_DIR` only when it runs the deploy compose from inside its own container (`product:deploy` and `product:down`), because there the compose file lives under `/workspace/` while the Docker daemon mounts host paths.
4. **Rewrites `build:` directives**. The build context is updated to point to the copied location in `docker/features/`.
5. **Injects the `.env.deploy` volume mount**. The web service (`<product>_web_deploy`, or `<product>_web` in a compose file generated before that name existed) gets a read-only bind mount of `.env.deploy`, so the entrypoint copies it over the image's `docker/.env`. The variables themselves reach the container through `env_file`, so a change to `.env.deploy` takes effect when `product:deploy` recreates the container. When the compose file has no such service, the build warns `No <product>_web_deploy service in the deploy compose, so .env.deploy is not mounted into the app container.`

The result is a single deploy-ready compose file and a single deploy-ready env template.

### Refinement metadata (`splent.contracts.json`)

The production image installs features with pip, without their `pyproject.toml`. The build therefore writes `<product>/splent.contracts.json` before it builds the image (also with `--no-image`). The framework reads each feature's `[tool.splent.refinement]` and `[tool.splent.contract.extensible]` from that file. Every feature of the build (base plus `features_prod`) is listed, even one that declares neither. A feature whose `pyproject.toml` cannot be found is left out with this warning.

```
  No pyproject.toml found for <features>, so their refinement metadata is not in splent.contracts.json.
  Run 'splent product:resolve' and build again.
```

### Docker image

Unless `--no-image` is given, the command builds `docker/Dockerfile.<product>.prod` with the workspace as build context and tags it `<product>:<version>` (from `[project].version`) and `<product>:latest`. When that Dockerfile does not exist, the build prints a warning that says to run `splent product:sync-template`, skips the image and still finishes.

`SPLENT_FORGE_HOST`, `SPLENT_FORGE_SSH_HOST`, `SPLENT_FORGE_SSH_PORT` and `SPLENT_FORGE_API` are forwarded as build args when set, so features installed from their git tag come from the right forge. The forge token is never forwarded (build args are recorded in the image), so those repositories must be readable anonymously.

The Dockerfile copies `<product>/` and `splent_framework/` from the workspace and installs the framework from that checkout. The image therefore carries whatever commit of `splent_framework` is checked out in the workspace, released or not, and the build fails at the copy step when there is no checkout.

The build context is filtered by `docker/Dockerfile.<product>.prod.dockerignore`. BuildKit reads it instead of the workspace `.dockerignore`, so it repeats the workspace exclusions (git data, `node_modules`, caches, `.splent_cache`, `.release_venv`, SQL dumps, `archive`, `protected_uploads`, `uploads`, `migration`). It also excludes `docker/.env`, `docker/.env.deploy` and every `docker/.env.*` except the `*.example` templates. The builder stage deletes those files too, so the image carries no environment file whichever builder runs it. A product created with an older CLI gets the ignore file with `splent product:sync-template <product> --docker`. Frontend assets are compiled with `feature:compile --prod`, and a feature that fails to compile stops the build.

Before merging, the command also warns about features declared without a version and asks whether to continue. With the pre-flight on, phase 3 has already refused them, so this prompt is only reached when the pre-flight is skipped (`product:derive --prod`).

---

## Output files

Created under this directory.

```
<product>/docker/
```


Generated files.

- `.env.deploy.example`
- `docker-compose.deploy.yml`
- `features/`, rebuilt from the features' `docker/` directories

The build also writes `<product>/splent.contracts.json`, at the product root.

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- The product must include a `docker/` directory.
- To build the image, a `splent_framework` checkout must sit at the workspace root, at the version the image should ship. The Dockerfile installs the framework from it, not from PyPI.
- Features are read from `pyproject.toml` (not from filesystem glob). Only features declared in `[tool.splent].features` and `[tool.splent].features_prod` are included in the build.