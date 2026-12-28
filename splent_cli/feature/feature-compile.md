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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:compile` builds the JavaScript and CSS bundle of a feature. Run it after you change the frontend code, or leave it watching.

```bash
splent feature:compile notes
```

```
🚀 Compiling splent_feature_notes in the SPLENT toolchain...
  npm      installing frontend/node_modules from the lock (npm ci)...
✅ Successfully compiled splent_feature_notes in development mode!
```

The bundle goes to `assets/dist`, and the list of what it holds to `assets/meta/manifest.json`.

How it builds depends on the feature.

| The feature has | Builds in | Needs |
|-----------------|-----------|-------|
| [`frontend/package.json`](#a-feature-with-frontend) | The SPLENT toolchain image, with its own dependencies | Docker, and the network the first time and whenever the lock changes |
| Only [`assets/js/webpack.config.js`](#legacy-features) | The product's web container | A selected product (`SPLENT_APP`), its web container running and `node_modules` installed |

---

## Options

| Option | What it does |
|--------|--------------|
| None | A development build |
| [`--watch`](#watching) | Rebuilds on every change. Ignored in production mode |
| `--prod` | A production build, minified and without source maps, with the licence texts in `assets/meta/third_party.json`. `FLASK_ENV=production` does the same |
| `--release` | The production build [`feature:release`](/cli/feature/release#the-bundle) ships, into an emptied `assets/dist`. Fails for a feature that would be skipped. Not with `--watch` |
| [`--verify`](#verify) | Builds nothing, checks each bundle against its manifest. Not with `--watch` or `--release` |
| `--dev` | [Legacy features](#legacy-features) only. Uses the development container, without changing the build mode |

Name the feature as `notes`, `splent_feature_notes` or `splent-io/splent_feature_notes`. Without a name, it builds every feature of the selected product except the pinned ones, whose release carries the bundle. If a build fails, it ends with `Compilation failed for N feature(s): <features>` and exits 1.

---

## Watching
{: #watching }

```bash
splent feature:compile notes --watch
```

```
👀 Watching splent_feature_notes in development mode...
    log: docker logs -f splent_frontend_splent_feature_notes    stop: docker stop splent_frontend_splent_feature_notes
```

The rebuilds run in a detached container, `splent_frontend_<feature>`. Starting it again replaces the one that was running.

---

## Checking a bundle against its manifest
{: #verify }

```bash
splent feature:compile --verify
```

```
❌ splent_io/splent_feature_notes: the bundle does not match its manifest
     assets/dist/notes.bundle.js changed after the build
```

`--verify` builds nothing and needs no Docker. It exits 1 on any mismatch. It checks that

- `assets/dist` holds every file of the manifest, with its sha256, and no other file
- the lock is the one the build installed
- a pinned feature holds a production build
- each feature in [`docker/frontend.lock.json`](/cli/product/build#dockerfrontendlockjson) carries the manifest and version named there

The production Dockerfile runs it too.

---

## A feature with frontend/
{: #a-feature-with-frontend }

[`feature:create --frontend`](/cli/feature/create#with---frontend) writes `frontend/` for a new feature, and [`feature:frontend-init`](/cli/feature/frontend-init) adds it to an existing one. The toolchain brings webpack and its configuration.

```
splent_feature_notes/
├── frontend/
│   ├── package.json          # dependencies, peers and the "splent" block
│   ├── package-lock.json     # committed
│   ├── .npmrc                # save-exact, ignore-scripts, engine-strict
│   ├── webpack.extra.js      # optional, merged over the preset
│   └── node_modules/         # ignored
└── src/splent_io/splent_feature_notes/assets/
    ├── js/                   # your sources
    ├── dist/                 # the bundle, served
    └── meta/                 # manifest and licence data, never served
```

```json
{
  "name": "@splent-io/splent_feature_notes",
  "private": true,
  "license": "LGPL-3.0-or-later",
  "engines": { "node": "^24.22.1", "npm": "^11.19.1" },
  "dependencies": { "chart.js": "4.5.1" },
  "peerDependencies": { "bootstrap": "^5.2.0" },
  "splent": {
    "schema": 1,
    "entries": { "notes": "./js/scripts.js" }
  }
}
```

| Package | Where to declare it |
|---------|---------------------|
| Your own dependencies | `dependencies`, with [`feature:npm`](/cli/feature/npm) |
| Bootstrap and feather-icons, which the shell provides | `peerDependencies`. `import { Modal } from "bootstrap"` becomes `window.bootstrap`. As a dependency, or by an inner path such as `bootstrap/js/dist/modal`, they stop the build |
| A singleton such as `dropzone` | One feature only. [`product:validate`](/cli/product/validate#phase-7-frontend) checks it |

| `splent` key | What it declares |
|--------------|------------------|
| `entries` | `{"<name>": "./js/scripts.js"}` builds `dist/<name>.bundle.js`. `{"import": "...", "type": "module"}` makes an ES module. `{}` builds none |
| `shell` | What templates take from the shell, such as `{"bootstrap": "^5.2.0", "bootstrap-css": "^5.2.0", "icons": "feather"}` |
| `provides` | What the feature puts on the page, `{"<name>": {"kind": "lib", "global": "<global>", "version": "<semver>"}}`, or `kind` `api` |
| `consumes` | What it takes from another feature, `{"<name>": {"feature": "<provider>", "range": "^1"}}` |
| `vendored` | Files from no npm package, see [vendored wheels](#vendored-wheels) |
| `csp` | Sources its pages need, such as `{"script-src": ["'wasm-unsafe-eval'"]}`, which the product [approves](/framework/configuration#content-security-policy-per-page) |
| `licenseTexts` | `{"<package>": "<path in frontend/>"}`, for a package without its licence files |
| `licenseExceptions` | `[{"package", "reason", "expires"}]`, what the [licence gate](/cli/feature/release#licences-and-audit) lets through until a date |

`version` and `scripts` are not read.

---

## Declaring the globals of the page
{: #globals-of-the-page }

A name your code uses must be defined by your code or the browser, or declared. Otherwise the build stops.

```
[charts] ERROR in src/splent_io/splent_feature_charts/assets/js/scripts.js:12:5: 'KTApp' is not defined. A global of the page is declared where it comes from (a peerDependency, splent.shell, splent.consumes), or with a line // splent-global: <name> <why>.
```

| Global | Declared by |
|--------|-------------|
| `SPLENT` | Always, the framework's runtime |
| `bootstrap`, `feather` | A peer dependency on the singleton, or its entry in `splent.shell` |
| The `global` of a `splent.provides` entry | The feature itself |
| The first segment of a `splent.consumes` key | The feature it consumes from |
| `__webpack_public_path__`, `__webpack_nonce__` | webpack |
| Any other | A line in the file that reads it, with the reason |

```js
// splent-global: Plotly drawn by the product's own layout
```

`/* global */` and `eslint-disable` comments are not read.

---

## Shipping vendored wheels
{: #vendored-wheels }

An entry of `splent.vendored` whose `path` is under `dist/` is copied there as it is, such as a Python wheel an in-browser runtime installs.

```json
"vendored": [
  {"name": "solver", "version": "1.8", "license": "MIT", "source": "pypi",
   "path": "dist/runtime/solver-1.8-py3-none-any.whl", "sha256": "…"},
  {"name": "engine", "version": "0.2.0", "license": "GPL-3.0-or-later",
   "source": "vendor/ of this repository", "from": "wheels/engine-0.2.0-py3-none-any.whl",
   "path": "dist/runtime/engine-0.2.0-py3-none-any.whl", "sha256": "…"}
]
```

| The entry | Where the wheel comes from |
|-----------|----------------------------|
| Without `from` | `pip download` from `pypi` or the https URL in `source`, into the untracked `frontend/vendored/` |
| With `from` | A file the feature keeps under `frontend/` |

A file with another `sha256` stops the build.

---

## The toolchain
{: #the-toolchain }

The image `splent-frontend:<hash>` carries Node 24.22.1, npm 11.19.1, webpack 5 with its loaders and plugins, eslint and the SPLENT preset. It is built on your machine the first time a command needs it, from the CLI's own files, and the same CLI always builds the same image.

- Builds run with `--network none`, and can only write `assets/dist` and `assets/meta`.
- `npm ci` runs only when the lock changed.
- Modules resolve only from the feature's own `node_modules`.
- `frontend/webpack.extra.js`, an object or a function of `(preset, {mode, feature})`, is merged over the preset.

---

## Legacy features

A feature without `frontend/package.json` builds with its own `assets/js/webpack.config.js`, inside the product's running web container and against the product's `node_modules`.

`--dev` and `--prod` choose the container, `<product>_web` or `<product>_web_deploy`. Without them, `SPLENT_ENV` decides.

{: .note }
> Inside the product's web container there is no Docker daemon, so a feature with `frontend/` is not built there. Build it from the CLI.

---

## Messages

| Message | What to do |
|---------|------------|
| `frontend/package-lock.json is missing` | Install the dependencies with `feature:npm`, which writes the lock |
| `frontend/package.json changed after the lock was written` | Run `splent feature:npm <feature> install` |
| `'<name>' is not defined` | [Declare the global](#globals-of-the-page) |
| `No running container found for <product> (<env>)` | Legacy feature. Run `splent product:up --<env>` |
| `The <product> web container runs the workspace at <path>, not this one` | Legacy feature. Start this workspace's product |
| `<feature> is pinned (<version>): a release builds the bundle of the working copy` | `--release` needs the editable copy |

---

## See also

- [`feature:npm`](/cli/feature/npm) manages a feature's npm dependencies.
- [`feature:frontend-init`](/cli/feature/frontend-init) moves a legacy feature to `frontend/`.
- [Asset registry](/cli/feature/assets) draws the bundle in your templates.
