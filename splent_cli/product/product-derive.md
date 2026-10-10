---
layout: default
title: product:derive
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/derive
nav_order: 7
---

# product:derive
{: .no_toc }

Full SPL product derivation pipeline. Validates the product configuration, then syncs, configures, builds and launches it in one command.
{: .fs-4 .fw-300 }

{: .warning }
> **Heavy command. Expect several minutes on a first run.** `product:derive` builds the web Docker image, pulls the database image (`mariadb`, it is not built), installs every feature, runs migrations and starts the server. The first derivation (cold Docker cache, base images to download) is slow; subsequent runs reuse cached layers and are much faster.

---

## Usage

```
splent product:derive --dev
```

---

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Derive in development mode. |
| `--prod` | Derive in production mode. Runs `product:resolve --prod`, `product:build` and `product:deploy --image <product>:latest`. |

---

## Description

`product:derive` is the super-command for product derivation in the SPLENT Software Product Line methodology.

Before running the derivation pipeline, the command executes **pre-flight checks**. If any check fails, the pipeline is aborted. A product that is not configuration-valid is never derived.

For both `--dev` and `--prod`, the pre-flight phase includes a **port conflict check**. If a port is already in use by another container, the command lists the blocking containers, tags each as `dev` or `prod`, suggests a fix (e.g., `run 'splent product:down --prod' to stop the production deployment first`) and offers to stop and remove them. Declining aborts the derivation.

In `--dev` mode the product's own stacks (the `<product>_dev` project and its per-product feature projects) are not conflicts. Compose reuses them, so re-deriving a product that is already up, or one whose previous derive was interrupted halfway, does not stop on its own containers. In `--prod` mode the ports of `deploy/docker-compose.yml` (or `docker/docker-compose.prod.yml` before the first build) are read with `deploy/.env` and checked against every running container except the product's own deployment (the `<product>_deploy` project), which Compose replaces on a redeploy. When neither compose file exists yet, the check prints `ports    no compose file yet, product:build will generate it` and moves on.

### Pre-flight checks

`product:derive` runs a 4-phase pre-flight sequence. Phase 0 aborts early if it fails, and later phases are skipped.

| Phase | Name | What it validates | Runs when |
|-------|------|-------------------|-----------|
| 0 | **pyproject sanity** | Duplicate features across `features`/`features_dev`/`features_prod`, inconsistent namespaces (`splent_io` vs `splent-io`), and SPL existence (`[tool.splent].spl` or legacy `[tool.splent.uvl]`). | Always |
| 1 | **SAT** | The selection of the mode being derived (base plus `features_dev` for `--dev`, base plus `features_prod` for `--prod`) is satisfiable under the UVL variability model (resolved from the working copy, the cache, or UVLHub by the DOI in `[tool.splent.spl_model]`, with legacy fallback). | Always |
| 2 | **Contracts and refiners** | No ERROR-level conflicts exist between the contracts of the declared features (route or blueprint name collisions). Then the product part of the [refinement phase](/cli/product/validate#phase-4-refinement) of `product:validate`, for the selection of the mode being derived. Refiners that collide with each other or with their bases would stop the product at boot, so they stop the derivation here. | Always |
| 3 | **Feature readiness** | Every prod feature is versioned, and each version is on PyPI or tagged on the forge (the production image falls back to the git tag). | `--prod` and `product:build` |

{: .note }
`product:derive --prod` runs all four phases, including feature readiness. It then invokes [`product:build`](/cli/product/build) with its pre-flight skipped, since the derive has just run them. `product:derive --dev` does not run Phase 3.

{: .warning }
`product:derive` will **not** proceed if any pre-flight phase fails. Warnings and info findings do not block derivation.

### Derivation pipeline

| Step | Command | Description |
|------|---------|-------------|
| 1 | `product:resolve --dev --strict` | Link the base and `features_dev` features, cloning any pinned feature that is not cached yet. |
| 2 | `product:env --generate --all --dev` | Generate `.env` files for the product and all its features. |
| 3 | `product:env --merge --dev` | Merge feature environment variables into the product `.env`. |
| 4 | `product:up --dev` | Start all Docker Compose stacks (features + product). |
| 5 | `product:run --dev` | Run the product entrypoint inside its main container. |
| 6 | `product:port` | Display the running service ports and URLs. |

If any pipeline step fails, the pipeline stops at that point, prints `Derivation stopped: <command> failed.` (for example `Derivation stopped: product:resolve failed.`) and exits with that step's code. `product:resolve` fails when a pinned feature cannot be cloned or an editable feature is not found.

---

## Example output

```
  Deriving my_first_app (dev)

  validate UVL configuration is satisfiable
  contract no conflicts detected
  refiners no collisions detected (0 refiners)
  ports    no conflicts detected

  sync     resolving feature symlinks...
  ...
  env      generating .env files
  env      merging .env files
  up       starting containers
  run      launching application
  ...

  Product:  my_first_app
  Env:      dev
  Port:     5591 -> 5000

  URL: http://localhost:5591

  my_first_app (dev) derived successfully.
```

If a pre-flight check fails, the output looks like this.

```
  validate UVL configuration is NOT satisfiable
           run 'splent product:validate' to inspect

  Pre-flight checks failed. Fix the issues above before deriving.
```

Colliding refiners print one line per conflict, with its code.

```
  refiners [attribute-twice] splent_feature_editions and splent_feature_seasons both add edition_id to the model Event of splent_feature_events. Rename it in one of the mixins, or declare them incompatible in the UVL with !(editions & seasons).
           run 'splent product:validate' to inspect
```

A refinement declaration the boot would reject prints `  refiners <error>` the same way. A feature with no local copy is not checked and is named in `  refiners not checked, no local copy of <names>`, which does not stop the derivation. If the check itself fails, the line is `  refiners check crashed: <error>` and the derivation stops.

---

## Requirements

- `SPLENT_APP` must be set.
- Docker must be available.
- The product must contain `pyproject.toml` and a `docker/` directory.
- The product's SPL model must be available. That is a working copy (`splent_spl_<name>/`), a cache entry (`.splent_cache/spls/`), or a DOI pinned in `[tool.splent.spl_model]`, from which the pre-flight downloads it from UVLHub (see [`spl:pin`](/cli/spl/pin)). The legacy `[tool.splent.uvl]` location still works.

---

## Notes

- In `--prod` mode, the pipeline runs `product:resolve --prod --strict` (clone the pinned releases into the cache and link them), then `product:build` (write the deploy bundle and build the Docker image) and `product:deploy --image <product>:latest` (start production containers) instead of the dev-oriented steps. The `--image` makes the deploy run the image the build just made, even when the bundle names a published one, so a derive rehearses what the workspace has before any release (see [Running a published image](/cli/product/deploy#running-a-published-image)). The build [refuses releases that are not resolved](/cli/product/build#the-pinned-releases-on-disk), so the resolve comes first, as in dev. All four pre-flight phases, feature readiness included, and the port check run first.
- Individual steps can always be run separately if you need finer control.
- To inspect pre-flight results without running the pipeline use `splent product:validate` directly.

---

## See also

- [`product:validate`](/cli/product/validate). Validate the feature selection against the UVL model, and compare feature contracts for conflicts
- [`product:resolve`](/cli/product/resolve). Step 1 of the pipeline, run independently
