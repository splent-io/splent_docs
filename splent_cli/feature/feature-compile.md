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

Compiles the frontend assets (JS and CSS) of one feature, or of every feature the selected product declares. A feature with `frontend/package.json` of its own builds in the SPLENT toolchain image, against its own `frontend/node_modules`, and needs no product. A feature without it is in legacy mode: its `webpack.config.js` runs inside the product's web container, against the product's `node_modules`, as it always has. The production image build runs it too, so a failing bundle stops that build.

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Example

```bash
splent feature:compile
splent feature:compile my_feature
splent feature:compile my_feature --watch
splent feature:compile --prod
splent feature:compile my_feature --release
splent feature:compile my_feature --verify
```

## Options

| Option | Description |
|--------|-------------|
| `<feature_name>` | Compile only this feature, `my_feature`, `splent_feature_my_feature` or `splent-io/splent_feature_my_feature`. Without it, every feature declared in `pyproject.toml`. |
| `--watch` | Recompile on every change. Ignored in production mode. A feature with `frontend/` gets a watch container of its own (see [Watching](#watching)). |
| `--dev` | Run webpack in the development container. Does not change the webpack mode. Legacy mode only. |
| `--prod` | Production mode (minified, no source maps). In legacy mode it also runs webpack in the production container. |
| `--release` | Build the bundle a release ships: production mode, into an emptied `assets/dist` (and `assets/meta` for a feature with `frontend/`). A feature that would be skipped, pinned or with nothing to build, is a failure. [`feature:release`](/cli/feature/release#the-bundle) builds this way. Not with `--watch`. |
| `--verify` | Build nothing: check that `assets/meta/manifest.json` matches the files of `assets/dist` and the lock, for each feature with `frontend/`. See [Verify](#verify). Not with `--watch` or `--release`. |

Without `--dev` or `--prod`, the legacy container follows `SPLENT_ENV` (default `dev`). The webpack mode is `production` with `--prod`, `--release` or `FLASK_ENV=production`, and `development`, with source maps, otherwise.

---

## A feature with `frontend/`

A feature declares its JavaScript dependencies in `frontend/package.json`, at the root of its repository and outside the Python package, so no scan of `src/`, no translation pass and no reloader ever walks its `node_modules`. [`feature:create --frontend`](/cli/feature/create#with---frontend) writes it for a new feature, and [`feature:frontend:init`](/cli/feature/frontend-init) moves an existing one.

```
splent_feature_my_feature/
├── frontend/
│   ├── package.json          # dependencies, peers and the "splent" block
│   ├── package-lock.json     # versioned
│   ├── .npmrc                # SPLENT's: save-exact, ignore-scripts, engine-strict
│   ├── webpack.extra.js      # optional, merged over the preset
│   └── node_modules/         # ignored: what the bundle ships, nothing else
└── src/<namespace>/splent_feature_my_feature/assets/
    ├── js/                   # the sources
    ├── dist/                 # the bundle, served
    └── meta/                 # manifest.json, third_party.json, sbom.cdx.json; never served
```

```json
{
  "name": "@splent-io/splent_feature_my_feature",
  "private": true,
  "license": "LGPL-3.0-or-later",
  "engines": { "node": "^24.22.1", "npm": "^11.19.1" },
  "dependencies": { "chart.js": "4.5.1" },
  "peerDependencies": { "bootstrap": "^5.2.0" },
  "splent": {
    "schema": 1,
    "entries": { "my_feature": "./js/scripts.js" }
  }
}
```

The feature brings no webpack, no loader and no `webpack.config.js`: the toolchain does.

| Field | What it is |
|-------|------------|
| `dependencies` | What the bundle imports and ships, at exact versions. [`feature:npm`](/cli/feature/npm) adds them. |
| `peerDependencies` | A singleton the shell provides, imported and never bundled. Bootstrap is the one SPLENT knows: `import { Modal } from "bootstrap"` becomes `window.bootstrap`, and a path inside it (`bootstrap/js/dist/modal`) stops the build. A singleton put under `dependencies` stops it too. |
| `splent.entries` | Each entry, relative to `assets/`, gives `dist/<name>.bundle.js`. A string is a classic script; `{"import": "./js/scripts.js", "type": "module"}` is an ES module, loaded with `<script type="module">`. All the entries of a feature have the same type. Without the key, `{"<feature>": "./js/scripts.js"}`; `{}` builds no bundle, for a feature whose `webpack.extra.js` only copies files. |
| `splent.licenseExceptions` | `[{"package", "reason", "expires"}]`, what the [licence gate](/cli/feature/release#licences-and-audit) lets through until a date. |
| `version`, `scripts` | Not used. The version is `[project].version`, and install scripts never run. |

### The toolchain

The image is built here from `docker/images/Dockerfile.frontend` and `docker/images/frontend/` in the CLI, the first time a command needs it, and tagged `splent-frontend:<hash>` after the sha256 of those files, so the same inputs always give the same image and any change gives a new one. It carries Node 24.22.1 (the base image is pinned by digest), npm 11.19.1, webpack 5 with `webpack-merge`, `terser-webpack-plugin`, `css-loader`, `style-loader`, `mini-css-extract-plugin` and `copy-webpack-plugin`, locked by its own `package-lock.json`, the SPLENT preset and the registry of singletons. It is not published to any registry yet, and a CLI installed from PyPI does not carry its build context: it ships with the CLI's source checkout.

The preset gives every feature the same build. `[name].bundle.js`, chunks with their content hash, a `uniqueName` and a chunk loading global of its own (two features never collide on one page), CSS in a file of its own (a `<style>` a script injects has no nonce), modules resolved from the feature's own `frontend/node_modules` and nowhere above it, inline source maps in development and none in production, and the licence comments of a production bundle in `<bundle>.LICENSE.txt`. `frontend/webpack.extra.js`, an object or a function of `(preset, {mode, feature})`, is merged over it, and may `require` the toolchain's plugins by name.

### What it does

1. **Installs** `frontend/node_modules` with `npm ci --omit=peer --ignore-scripts`, in the toolchain with the network, only when the lock changed since the last install (its sha256 is sealed in `node_modules/.splent-lock-sha256`). With `--release` it always does.
2. **Builds** with `splent-build`, in a throwaway container of the image, as the workspace's owner and with `--network none`. `frontend/` and `src/` are mounted read-only, and `assets/dist` and `assets/meta` are the only writable paths. From the CLI's container the mounts are named as the host names them (`SPLENT_HOST_PROJECT_DIR`).
3. **Writes the manifest**, `assets/meta/manifest.json`, on every build: each file of `assets/dist` with its size and sha256 (and sha384 in production), the entries, the packages webpack put in the bundle (read from the modules of the chunks, the files a plugin copied from a package and the webpack runtime, each with its version and licence), the peers, the toolchain and the sha256 of the lock. A production build also writes `assets/meta/third_party.json`, the licence texts of those packages.

Inside the product's web container there is no Docker daemon, so a feature with `frontend/` is left to the CLI there, with a note. The product's startup runs `feature:compile --watch` in that container, and the note is all it does for such a feature.

### Watching

`--watch` starts a detached container, `splent_frontend_<feature>`, which rebuilds on every change and rewrites the manifest each time. Its log is the build's.

```
👀 Watching splent_feature_my_feature in development mode...
    log: docker logs -f splent_frontend_splent_feature_my_feature    stop: docker stop splent_frontend_splent_feature_my_feature
```

Starting it again replaces the one that was running.

### Verify

`--verify` builds nothing and needs no Docker. For each feature with `frontend/` it checks that every file `assets/meta/manifest.json` lists is in `assets/dist` with that sha256, that nothing else is there, and that `frontend/package-lock.json`, when the copy has one, is the lock the build installed. A pinned feature is checked in the copy the product links. It exits 1 when any does not match:

```
❌ splent_io/splent_feature_my_feature: the bundle does not match its manifest
     assets/dist/my_feature.bundle.js changed after the build
```

---

## Legacy mode

A feature without `frontend/package.json` builds as before, until CLI 2.0.

1. **Finds the config** of each feature, `src/<namespace>/<feature>/assets/js/webpack.config.js` in the copy at the workspace root. A pinned feature is skipped (`<feature> is pinned (<version>), skipping.`), since its release tag already carries the compiled bundle (see [The bundle](/cli/feature/release#the-bundle)), and so is a feature without the file, with a warning.
2. **Finds the web container** of the product, the `<product>_web` service (`<product>_web_deploy` in production) or the one with `/workspace` mounted.
3. **Runs webpack** there with `docker exec`, as the uid and gid that own the workspace, as [`feature:test`](/cli/feature/test) does, so the files it writes in `assets/dist` are yours and not root's. Inside the product container itself, as during the image build, it runs webpack directly.
4. **Reports the failures** at the end. Every feature is attempted, and when any fails it prints `Compilation failed for N feature(s): <features>` and exits 1, except with `--watch`.

### From the host

The command also works from a terminal on the host, which is how [`feature:release`](/cli/feature/release) compiles when started there. The product's compose file does not load on the host, so the web container is found by the labels Compose puts on it (the project and the `<product>_web` service), and webpack runs with the container's paths, under `/workspace`. Mount paths that Docker Desktop reports with a `/host_mnt` prefix count as the host paths they stand for.

## Special cases

- **No web container running**, for a legacy feature. It says `No running container found for <product> (<env>). Start it with splent product:up --<env>`.
- **A web container from another workspace**, such as the one a tutorial run starts. It refuses with `The <product> web container runs the workspace at <path>, not this one (<workspace>).`
- **Dependencies without a lock.** `frontend/package-lock.json is missing`, with the [`feature:npm`](/cli/feature/npm) command that writes it.
- **No Docker daemon**, for a feature with `frontend/` outside the product's container. The command says so, and where to run it.

## Requirements

- A feature with `frontend/`: Docker, and the network the first time the image is built and whenever the lock changes. A product is not needed when the feature is named.
- Legacy mode: a selected product (`SPLENT_APP`), running ([`product:up`](/cli/product/up)), with `node_modules` installed in the product root (`npm install`).

## See also

- [`feature:npm`](/cli/feature/npm). Add, remove and audit a feature's npm dependencies
- [`feature:frontend:init`](/cli/feature/frontend-init). Move a legacy feature to `frontend/`
- [`feature:release`](/cli/feature/release#the-bundle). The bundle a release builds, and its gates
- [Asset registry](/cli/feature/assets). Load the bundle and a feature's stylesheets
