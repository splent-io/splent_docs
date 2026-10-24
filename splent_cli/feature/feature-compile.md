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

Compiles the frontend assets (JS and CSS) of one feature, or of every feature the selected product declares, with webpack. It runs inside the product's web container, where `node_modules` is installed. The production image build runs it too, so a failing bundle stops that build.

---

## Example

```bash
splent feature:compile
splent feature:compile splent_feature_auth
splent feature:compile --watch
splent feature:compile --prod
splent feature:compile splent_feature_auth --release
```

## Options

| Option | Description |
|--------|-------------|
| `<feature_name>` | Compile only this feature, `auth`, `splent_feature_auth` or `splent-io/splent_feature_auth`. Without it, every feature declared in `pyproject.toml`. |
| `--watch` | Recompile on every change. Ignored in production mode. |
| `--dev` | Run webpack in the development container. Does not change the webpack mode. |
| `--prod` | Run webpack in the production container, in production mode (minified, no source maps). |
| `--release` | Build the bundle a release ships: production mode, in the container `--dev`, `--prod` or `SPLENT_ENV` selects, into an emptied `assets/dist` (webpack's `--output-clean`). A feature that would be skipped, pinned or without a webpack config, is a failure. [`feature:release`](/cli/feature/release#the-bundle) runs it. Not with `--watch`. |

Without `--dev` or `--prod`, the container follows `SPLENT_ENV` (default `dev`). The webpack mode is `production` with `--prod`, `--release` or `FLASK_ENV=production`, and `development`, with source maps, otherwise.

---

## What it does

1. **Finds the config** of each feature, `src/<namespace>/<feature>/assets/js/webpack.config.js` in the copy at the workspace root. A pinned feature is skipped (`<feature> is pinned (<version>), skipping.`), since its release tag already carries the compiled bundle (see [The bundle](/cli/feature/release#the-bundle)), and so is a feature without the file, with a warning.
2. **Finds the web container** of the product, the `<product>_web` service (`<product>_web_deploy` in production) or the one with `/workspace` mounted.
3. **Runs webpack** there with `docker exec`, as the uid and gid that own the workspace, as [`feature:test`](/cli/feature/test) does, so the files it writes in `assets/dist` are yours and not root's. Inside the product container itself, as during the image build, it runs webpack directly.
4. **Reports the failures** at the end. Every feature is attempted, and when any fails it prints `Compilation failed for N feature(s): <features>` and exits 1, except with `--watch`.

### From the host

The command also works from a terminal on the host, which is how [`feature:release`](/cli/feature/release) compiles when started there. The product's compose file does not load on the host, so the web container is found by the labels Compose puts on it (the project and the `<product>_web` service), and webpack runs with the container's paths, under `/workspace`. Mount paths that Docker Desktop reports with a `/host_mnt` prefix count as the host paths they stand for.

## Special cases

- **No web container running.** It says `No running container found for <product> (<env>). Start it with splent product:up --<env>`.
- **A web container from another workspace**, such as the one a tutorial run starts. It refuses with `The <product> web container runs the workspace at <path>, not this one (<workspace>).`

## Requirements

- A selected product (`SPLENT_APP`), running ([`product:up`](/cli/product/up)).
- `node_modules` installed in the product root (`npm install`).
