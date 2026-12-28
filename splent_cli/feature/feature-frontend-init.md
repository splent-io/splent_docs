---
layout: default
title: feature:frontend-init
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/frontend-init
nav_order: 11
---

# feature:frontend-init
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:frontend-init` moves a legacy feature to a [`frontend/`](/cli/feature/compile#a-feature-with-frontend) of its own, so its bundle is built against its own dependencies instead of the product's. Run it once per feature.

```bash
splent feature:frontend-init charts
```

```
  ✅ splent_feature_charts has frontend/ of its own.
     entries       charts
     removed       assets/js/webpack.config.js

  Build it with: splent feature:compile charts
```

Build it, check the pages that load the bundle, and commit `frontend/` without `node_modules`.

---

## What it writes

| File | Content |
|------|---------|
| `frontend/package.json` | The entries of the old config, the feature's license and the toolchain's `engines` |
| `frontend/.npmrc` | `save-exact`, `ignore-scripts` and `engine-strict` |
| `frontend/webpack.extra.js` | Only when the old config set a `resolve.fallback` |
| `frontend/package-lock.json` | Only when there are dependencies |
| `.gitignore`, `MANIFEST.in` | Their `frontend/` variants, as [`feature:sync-template`](/cli/feature/sync-template) writes them |

The entries keep the bundle names your templates load, so `charts.bundle.js` is the entry `charts`. Without a config, the entry is `assets/js/scripts.js` when it exists.

---

## Adopting the libraries you vendored

```bash
splent feature:frontend-init charts --adopt-vendor
```

```
     dependency    chart.js 4.5.1
     removed       src/splent_io/splent_feature_charts/assets/vendor/chart.js-4.5.1.umd.min.js
```

`--adopt-vendor` turns the npm packages copied into `assets/vendor` into exact dependencies, installs them, and removes the copies.

| In `assets/vendor` | Package | Version |
|--------------------|---------|---------|
| A folder of `assets/vendor/npm` | Its own | From its `package.json` |
| A file an alias points at | The one the alias names | From the file name |

---

## Carrying over what it could not move

```
     kept          assets/js/webpack.config.js, which the toolchain no longer reads. Carry these over to frontend/webpack.extra.js, then delete it:
                   resolve.alias ui-lib
```

When the old config sets more, it stays and the command lists what is left. Move each item to `frontend/webpack.extra.js`, then delete the config.

To serve a prebuilt file from npm as it is, copy it into `assets/dist`.

```js
// frontend/webpack.extra.js
const CopyPlugin = require("copy-webpack-plugin");

module.exports = {
  plugins: [
    new CopyPlugin({
      patterns: [{ from: "node_modules/some-ui-dist/some-ui.js", info: { minimized: true } }],
    }),
  ],
};
```

`info: { minimized: true }` keeps the file byte for byte. A feature whose bundle is only such copies sets `"entries": {}`.

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_REF` | `charts`, `splent_feature_charts` or `splent-io/splent_feature_charts`, its working copy at the workspace root |
| `--adopt-vendor` | Make the npm packages in `assets/vendor` exact dependencies, remove the copies, and drop the aliases and `resolve.modules` that pointed at them |

| Message | What to do |
|---------|------------|
| `<name> already has frontend/package.json.` | Nothing to do |
| `<ref> names a pinned version, which never changes.` | Name the feature without `@<version>` |
| `The legacy entry <key> is not one file` | Write `splent.entries` by hand |
| `npm install failed, and frontend/package.json is written` | Fix what npm reports, then run [`splent feature:npm <name> install`](/cli/feature/npm) |

It needs Docker, and the network for npm.
