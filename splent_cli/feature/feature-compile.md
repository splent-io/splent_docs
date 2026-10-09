---
layout: default
title: feature:compile
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/compile
nav_order: 4
---

# feature:compile
{: .no_toc }

Compile frontend assets (JS/CSS) for one or all features of the active product.

---

## Usage

```
splent feature:compile [<feature_name>] [--watch] [--dev | --prod]
```

### Examples

Compile all features.

```
splent feature:compile
```

Compile a specific feature.

```
splent feature:compile splent_feature_auth
```

Watch mode (recompile on change).

```
splent feature:compile --watch
```

Compile in production mode.

```
splent feature:compile --prod
```

---

## Options

| Option | Description |
|--------|-------------|
| `<feature_name>` | Optional. Compile only this feature's assets. If omitted, compiles all features declared in `pyproject.toml`. |
| `--watch` | Enable watch mode. Recompiles on file changes (development only). |
| `--dev` | Run the bundler in the product's development container (the default when `SPLENT_ENV` is unset). Does not change the webpack mode. |
| `--prod` | Force production environment (minified output, no source maps). |

---

## Description

This command runs the feature's asset bundler inside the active product's container, where `node_modules` is properly installed.

For each feature it does the following.

1. Locates the feature's build config file (`assets/js/webpack.config.js`) at the workspace root. Pinned (versioned) features are skipped with `<feature> is pinned (<version>), skipping.`, since their assets are pre-built.
2. Finds the running product web container (the `<product>_web` service, `<product>_web_deploy` in prod, or the one with `/workspace` mounted).
3. Executes the bundler inside that container via `docker exec`. When the command already runs inside the product container, as it does during the production image build, it runs the bundler there directly.

### From the host

The command also works from a terminal on the host, which is how [`feature:release`](/cli/feature/release) compiles when it is started there. The product's compose file is written for the CLI container and does not load on the host, so the web container is found by the labels compose puts on it (the project and the `<product>_web` service). webpack then runs with the container's paths, under `/workspace`.

Only a container that mounts this workspace can compile its sources. A web container started from another workspace, such as the one a tutorial run uses, is refused with `The <product> web container runs the workspace at <path>, not this one (<workspace>).` The mount paths that Docker Desktop reports with a `/host_mnt` prefix count as the host paths they stand for. When no web container runs, the command says `No running container found for <product> (<env>). Start it with splent product:up --<env>`.

{: .note }
Pinned features (those with a version suffix like `@v1.2.7`) are skipped with a message, since their compiled assets are already included in the release. Only editable features at the workspace root are compiled.

The webpack mode follows `FLASK_ENV`. It is `production` when `FLASK_ENV=production` or `--prod` is passed, and `development` otherwise. `--dev` and `--prod` also choose which product container runs the bundler, the dev or the prod compose project (without a flag, `SPLENT_ENV`, default `dev`). `--dev` on its own never changes the mode.

Every feature is attempted. When webpack fails for one or more, the command prints `Compilation failed for N feature(s): <features>` and exits with code 1 (not in `--watch` mode). Skipped features (pinned, or without `webpack.config.js`) are not failures. The production Dockerfile runs `splent feature:compile --prod`, so a failure stops the image build.

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- The product container must be running (`splent product:up`).
- `node_modules` must be installed in the product root (`npm install`).
- Each feature must have a `webpack.config.js` under `assets/js/` to be compiled (features without one are skipped with a warning).
