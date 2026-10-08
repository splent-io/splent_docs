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
| `--no-image` | Skip building the Docker image. Only generate the compose and env files. |


---

## Pre-flight checks

Before generating any artifacts, `product:build` runs a 4-phase pre-flight sequence.

| Phase | Name | What it validates | Runs when |
|-------|------|-------------------|-----------|
| 0 | **pyproject sanity** | Duplicate features across `features`/`features_dev`/`features_prod`, inconsistent namespaces (`splent_io` vs `splent-io`), and SPL existence (`[tool.splent].spl` or legacy `[tool.splent.uvl]`). | Always |
| 1 | **SAT** | The feature selection is satisfiable under the UVL variability model. | Always |
| 2 | **Contracts** | No ERROR-level conflicts between the contracts of the declared features (route or blueprint name collisions). | Always |
| 3 | **Feature readiness** | Every prod feature is versioned, and each version is on PyPI or tagged on the forge (the image then installs the git tag, and a warning names those features). A feature declared **without** a version fails this phase: the production image would install it as a bare package name, and pip serves whatever PyPI already has under that name, which is not your local checkout. | Build mode only |

Phase 0 aborts early if it fails, and later phases are skipped. If any other phase fails, the build is also aborted. A hidden `--skip-preflight` flag bypasses the whole pre-flight; `product:derive --prod` uses it because it has just run phases 0 to 2 itself.

---

## Description

This command generates two deployment-oriented files inside the product `docker/` directory.

1. `.env.deploy.example`  
   Merges environment variables from these sources, lowest priority first.
   - each declared feature's docker directory (`.env.prod.example` preferred, otherwise `.env.example`), then the configuration the feature declares in its own `pyproject.toml`
   - the configuration the product declares for its features in its `pyproject.toml`
   - the product (`docker/.env.prod.example` preferred, otherwise `docker/.env.example`)

   The product's own file is configuration and a feature's file is a default, so the product always wins, exactly as in `product:env --merge`.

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

1. **Copies Dockerfiles**. For features with `build:` directives, the Dockerfile (and any supporting files in the feature's `docker/` directory, excluding compose and `.env` files) is copied to `<product>/docker/features/<service>/`.
2. **Copies supporting assets**. For all features with a `docker/` directory (even those without a custom Dockerfile), supporting files such as config templates and scripts are copied to `docker/features/<service>/`. This ensures files needed by bind mounts (e.g., nginx templates) are available in the deploy artifact.
3. **Rewrites bind mounts**. Volume mounts that reference `${*FEATURE_HOST_DIR}` are rewritten to `${SPLENT_HOST_DOCKER_DIR:-.}/features/<service>/<path>`, the copy made in step 2. The artifact never carries an absolute path of the machine that built it, because it is versioned and cloned onto other hosts. With the variable unset, Compose resolves `.` against the compose file, which is right on any host that runs Compose natively. The CLI sets `SPLENT_HOST_DOCKER_DIR` only when it runs the deploy compose from inside its own container (`product:deploy` and `product:down`), because there the compose file lives under `/workspace/` while the Docker daemon mounts host paths.
4. **Rewrites `build:` directives**. The build context is updated to point to the copied location in `docker/features/`.
5. **Injects `.env.deploy` volume mount**. The web service (`{product}_web`) receives a read-only bind mount for `.env.deploy` so the entrypoint can sync deploy variables.

The result is a single deploy-ready compose file and a single deploy-ready env template.

### Docker image

Unless `--no-image` is given, the command builds `docker/Dockerfile.<product>.prod` with the workspace as build context and tags it `<product>:<version>` (from `[project].version`) and `<product>:latest`. `SPLENT_FORGE_HOST`, `SPLENT_FORGE_SSH_HOST`, `SPLENT_FORGE_SSH_PORT` and `SPLENT_FORGE_API` are forwarded as build args when set, so features installed from their git tag come from the right forge. The forge token is never forwarded (build args are recorded in the image), so those repositories must be readable anonymously.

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

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- The product must include a `docker/` directory.
- Features are read from `pyproject.toml` (not from filesystem glob). Only features declared in `[tool.splent].features` and `[tool.splent].features_prod` are included in the build.