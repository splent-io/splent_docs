---
layout: default
title: feature:frontend:init
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/frontend-init
nav_order: 11
---

# feature:frontend:init
{: .no_toc }

Moves a feature in legacy mode to a [`frontend/`](/cli/feature/compile#a-feature-with-frontend) of its own: from then on the SPLENT toolchain builds its bundle from `frontend/package.json`, against the feature's own `node_modules`, instead of its `webpack.config.js` against the product's. With `--adopt-vendor`, the npm packages it vendored become exact npm dependencies, and the copies go.

---

## Example

```bash
splent feature:frontend:init my_feature
splent feature:frontend:init my_feature --adopt-vendor
```

```
  ✅ splent_feature_my_feature has frontend/ of its own.
     entries       my_feature
     dependency    chart.js 4.5.1
     removed       src/splent_io/splent_feature_my_feature/assets/vendor/chart.js-4.5.1.umd.min.js
     removed       src/splent_io/splent_feature_my_feature/assets/vendor/chart.js.LICENSE.md
     removed       assets/js/webpack.config.js

  Build it with: splent feature:compile my_feature
```

## Options

| Option | Description |
|--------|-------------|
| `<feature>` | The feature, `my_feature`, `splent_feature_my_feature` or `splent-io/splent_feature_my_feature`, in its working copy at the workspace root. |
| `--adopt-vendor` | Make the npm packages vendored in `assets/vendor` exact `dependencies`, remove the vendored copies, and drop the `resolve.alias` and `resolve.modules` entries that pointed at them. |

---

## What it does

1. **Reads the legacy config**, `assets/js/webpack.config.js`, in the toolchain image, since a config is code. Its entry and its `output.filename` become `splent.entries` under the bundle name the templates load (`output.filename: "my_feature.bundle.js"` is the entry `my_feature`), and `output.module` makes it a `module` entry. Without a config, the entry is `assets/js/scripts.js` when the feature has one, and none otherwise.
2. **With `--adopt-vendor`, adopts what is vendored.** Each folder of `assets/vendor/npm` (`assets/vendor/npm/@scope/name` too) is a package by its own `package.json`, at its version. A single file an alias points at, such as `chart.js/auto$` → `assets/vendor/chart.js-4.5.1.umd.min.js`, is the package the alias names (`chart.js`) at the version in the file's name, and the licence files beside it named after the package (`chart.js.LICENSE.md`) go with it. The licence texts are not lost: a release writes those of every package the bundle ships into `assets/meta/third_party.json`.
3. **Writes `frontend/`**: `package.json`, with the feature's licence from `[project].license` and the toolchain's `engines`, and `.npmrc`. A `resolve.fallback` the config set goes to `frontend/webpack.extra.js`.
4. **Rewrites `.gitignore` and `MANIFEST.in`** with their `frontend/` variants, as [`feature:sync-template`](/cli/feature/sync-template) would: `assets/meta` is ignored like `assets/dist`, no `.map` ships, and the sdist carries `frontend/package.json` and the lock.
5. **Installs the dependencies** with npm in the toolchain (`--save-exact --ignore-scripts`), which writes `frontend/package-lock.json`.
6. **Removes the legacy config** once everything it set has moved. Anything else, a plugin, a rule, an alias it could not adopt, keeps it in place, unused, and the command lists it, for you to carry over to `frontend/webpack.extra.js` before deleting the file.

A file of `assets/vendor` that is not an npm package stays, and the command says so. A library with no npm package of its own, a prebuilt file the feature serves as it is, can come from npm and be copied into `assets/dist` by `webpack.extra.js`:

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

`info: { minimized: true }` keeps the file byte for byte, and the package counts as shipped for its licence. A feature whose bundle is only such copies sets `"entries": {}`.

Then build and check the pages that load the bundle, and commit `frontend/` (without `node_modules`), the removals and the two rewritten files.

## Requirements

- A working copy at the workspace root without `frontend/package.json`.
- Docker, and the network for npm. The toolchain image is built on first use (see [The toolchain](/cli/feature/compile#the-toolchain)).

## See also

- [`feature:compile`](/cli/feature/compile). Build it
- [`feature:npm`](/cli/feature/npm). Add the dependencies it did not find vendored
- [`feature:create --frontend`](/cli/feature/create#with---frontend). A new feature with `frontend/` from the start
