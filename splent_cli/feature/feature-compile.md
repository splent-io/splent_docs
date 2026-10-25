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
| `peerDependencies` | A singleton the shell provides, imported and never bundled. The registry of singletons names the shell's: `bootstrap`, so `import { Modal } from "bootstrap"` becomes `window.bootstrap`, and `feather-icons`, `window.feather`. A path inside one (`bootstrap/js/dist/modal`) stops the build, and so does one put under `dependencies`, except in the feature that is the shell: one whose `splent.provides` names the singleton's capability under the global the registry gives it (`"bootstrap": {"kind": "lib", "global": "bootstrap", ...}`, `"icons": {..., "global": "feather"}`) bundles it, and only it. The registry also names singletons a feature provides, such as `dropzone`: one feature may bundle it, and [`product:validate`](/cli/product/validate#phase-7-frontend) refuses a product where two do. |
| `splent.entries` | Each entry, relative to `assets/`, gives `dist/<name>.bundle.js`. A string is a classic script; `{"import": "./js/scripts.js", "type": "module"}` is an ES module, loaded with `<script type="module">`. All the entries of a feature have the same type. Without the key, `{"<feature>": "./js/scripts.js"}`; `{}` builds no bundle, for a feature whose `webpack.extra.js` only copies files. |
| `splent.shell` | What the templates take from the shell without importing it, `{"bootstrap": "^5.2.0", "bootstrap-css": "^5.2.0", "icons": "feather"}`: its data API and JS global, its CSS and `--bs-*` variables, and its icon set. A peer counts as its capability already. |
| `splent.provides` | What the feature puts on the page for others, `{"<name>": {"kind": "lib", "global": "<window global>", "version": "<semver>"}}`, or `kind` `api` for one under `window.SPLENT.<feature>`. |
| `splent.consumes` | What it takes from another feature's `provides`, `{"<name>": {"feature": "<provider>", "range": "^1"}}`. The provider has to be one its contract requires. |
| `splent.vendored` | `[{"name", "version", "license", "source", "path", "sha256"}]`, files of others the feature ships that come from no npm package, such as a LaTeX package or a Python wheel, `path` relative to `assets/`. The release checks each hash and lists them in `third_party.json` and the SBOM, with the licence files beside them, and those a wheel carries in its `.dist-info`. One whose `path` is under `dist/` is copied there by the build, see [Vendored wheels](#vendored-wheels). |
| `splent.csp` | `{"<directive>": ["<source>", ...]}`, what the pages the feature draws on need added to their Content-Security-Policy, such as `"script-src": ["'wasm-unsafe-eval'"]` or the host a service it talks to lives on. The product approves it, see [Content-Security-Policy per page](/framework/configuration#content-security-policy-per-page). |
| `splent.licenseTexts` | `{"<package>": "<path in frontend/>"}`, or a list of paths, the licence files of a package or a vendored file published without them, which the build puts in `third_party.json` as its texts. The licence id is still the package's: one without an id still needs an exception. |
| `splent.licenseExceptions` | `[{"package", "reason", "expires"}]`, what the [licence gate](/cli/feature/release#licences-and-audit) lets through until a date. |
| `version`, `scripts` | Not used. The version is `[project].version`, and install scripts never run. |

### The toolchain

The image is built here from `splent_cli/toolchain/Dockerfile.frontend` and `splent_cli/toolchain/frontend/`, the first time a command needs it, and tagged `splent-frontend:<hash>` after the sha256 of those files, so the same inputs always give the same image and any change gives a new one. Both are package data of the CLI, so a CLI installed from PyPI builds the same image as a checkout of its sources, named after the same digest. It carries Node 24.22.1 (the base image is pinned by digest), npm 11.19.1, webpack 5 with `webpack-merge`, `terser-webpack-plugin`, `css-loader`, `style-loader`, `mini-css-extract-plugin` and `copy-webpack-plugin`, eslint 10 with `globals`, locked by its own `package-lock.json`, the SPLENT preset and the registry of singletons. It is not published to any registry yet.

The preset gives every feature the same build. `[name].bundle.js`, chunks with their content hash, a `uniqueName` and a chunk loading global of its own (two features never collide on one page), CSS in a file of its own (a `<style>` a script injects has no nonce), modules resolved from the feature's own `frontend/node_modules` and nowhere above it, inline source maps in development and none in production, and the licence comments of a production bundle in `<bundle>.LICENSE.txt`. `frontend/webpack.extra.js`, an object or a function of `(preset, {mode, feature})`, is merged over it, and may `require` the toolchain's plugins by name.

### What it does

1. **Installs** `frontend/node_modules` with `npm ci --omit=peer --ignore-scripts`, in the toolchain with the network, only when the lock changed since the last install (its sha256 is sealed in `node_modules/.splent-lock-sha256`), and fetches the wheels `splent.vendored` names (see [Vendored wheels](#vendored-wheels)). With `--release` it always does both.
2. **Builds** with `splent-build`, in a throwaway container of the image, as the workspace's owner and with `--network none`. `frontend/` and `src/` are mounted read-only, and `assets/dist` and `assets/meta` are the only writable paths. From the CLI's container the mounts are named as the host names them (`SPLENT_HOST_PROJECT_DIR`).
3. **Lints** the feature's own code, the modules of `assets/` webpack put in the bundle, for globals of the page it never declared (see [Globals of the page](#globals-of-the-page)). A problem stops the build with its file and line.
4. **Writes the manifest**, `assets/meta/manifest.json`, on every build: each file of `assets/dist` with its size and sha256 (and sha384 in production), the entries, the packages webpack put in the bundle (read from the modules of the chunks, the files a plugin copied from a package and the webpack runtime, each with its version and licence), the peers, the toolchain and the sha256 of the lock. A production build also writes `assets/meta/third_party.json`, the licence texts of those packages.

Inside the product's web container there is no Docker daemon, so a feature with `frontend/` is left to the CLI there, with a note. The product's startup runs `feature:compile --watch` in that container, and the note is all it does for such a feature.

### Globals of the page
{: #globals-of-the-page }

Every build runs eslint's `no-undef` over the feature's own modules, never a package of `node_modules`, as a script or a module the way webpack read them. A name the code reads is allowed when a browser defines it, or when something declared it:

| Global | Declared by |
|--------|-------------|
| `SPLENT` | Always: the framework's runtime, `SPLENT.ready(feature)` and the features' APIs |
| `bootstrap`, `feather` | A `peerDependency` on the singleton, or its capability in `splent.shell` |
| The `global` of an entry of `splent.provides` | The feature itself, which sets it |
| The first segment of a key of `splent.consumes` | The feature it consumes from |
| `__webpack_public_path__`, `__webpack_nonce__` | webpack |

Any other name stops the build, at `feature:compile` and at the release gate alike. In a module, assigning to an undeclared name throws in the browser, and only there, so a bundle that built fine and broke on the page is what this catches.

```
[charts] ERROR in src/splent_io/splent_feature_charts/assets/js/scripts.js:12:5: 'KTApp' is not defined. A global of the page is declared where it comes from (a peerDependency, splent.shell, splent.consumes), or with a line // splent-global: <name> <why>.
```

A name the page has for a reason none of those says is declared in the file that reads it, with the reason. eslint's own comments (`/* global */`, `eslint-disable`) are not read.

```js
// splent-global: Plotly drawn by the product's own layout
```

The manifest records the page globals the code read, under `globals`, each with where it comes from.

### Vendored wheels
{: #vendored-wheels }

An entry of `splent.vendored` whose `path` is under `dist/` is a file the build copies there as it is, never minified, such as a Python wheel an in-browser runtime installs:

```json
"vendored": [
  {"name": "solver", "version": "1.8", "license": "MIT", "source": "pypi",
   "path": "dist/runtime/solver-1.8-py3-none-any.whl", "sha256": "…"},
  {"name": "engine", "version": "0.2.0", "license": "GPL-3.0-or-later",
   "source": "vendor/ of this repository", "from": "wheels/engine-0.2.0-py3-none-any.whl",
   "path": "dist/runtime/engine-0.2.0-py3-none-any.whl", "sha256": "…"}
]
```

- **Fetched.** The install step fetches the wheel with `pip download` into `frontend/vendored/`, which no repository keeps, and checks it against its `sha256`; a file already there with its hash is not fetched again, and the release fetches every one again. `source` is `pypi`, for `<name>==<version>`, or the https URL of the wheel itself. pip takes exactly the file the path names, for the platform its tags say: `any` for a pure wheel, `pyodide_2024_0_wasm32` for one built for Pyodide.
- **Kept.** One with `from` is a file of `frontend/` the feature keeps in its repository, such as a wheel it builds itself or one built from an sdist, checked against its `sha256` the same way.

A file with another hash stops the build. The licence files a wheel carries in its `.dist-info` go to `third_party.json`, with the ones `splent.licenseTexts` names for it.

### Watching

`--watch` starts a detached container, `splent_frontend_<feature>`, which rebuilds on every change and rewrites the manifest each time. Its log is the build's.

```
👀 Watching splent_feature_my_feature in development mode...
    log: docker logs -f splent_frontend_splent_feature_my_feature    stop: docker stop splent_frontend_splent_feature_my_feature
```

Starting it again replaces the one that was running.

### Verify

`--verify` builds nothing and needs no Docker. For each feature with `frontend/` it checks that every file `assets/meta/manifest.json` lists is in `assets/dist` with that sha256, that nothing else is there, and that `frontend/package-lock.json`, when the copy has one, is the lock the build installed. A pinned feature is checked in the copy the product links, and where there is none, as in the production image, in the package pip installed, whose bundle has to be a production build. It exits 1 when any does not match:

```
❌ splent_io/splent_feature_my_feature: the bundle does not match its manifest
     assets/dist/my_feature.bundle.js changed after the build
```

When the product has [`docker/frontend.lock.json`](/cli/product/build#dockerfrontendlockjson), every feature it lists is checked too, against it: the manifest has to be the one the lock names, pip has to have installed the version it names, and a feature it lists that is neither linked nor installed fails. One installed without its bundle is named with the way pip installed it, from a wheel or from its git tag. The production Dockerfile runs it once the features are installed, so an image never serves another bundle than the one its release built:

```
❌ splent-io/splent_feature_my_feature@v0.6.0: the bundle does not match its manifest
     assets/meta/manifest.json is not the one docker/frontend.lock.json names: run splent product:build
     pip installed 0.5.0, and docker/frontend.lock.json names 0.6.0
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
