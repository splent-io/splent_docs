---
layout: default
title: feature:npm
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/npm
nav_order: 10
---

# feature:npm
{: .no_toc }

Runs npm in the `frontend/` of a feature's working copy, inside the SPLENT toolchain image, so `frontend/package-lock.json` is always written by the toolchain's npm and nothing of the machine's leaks into it. It is how a feature with [`frontend/`](/cli/feature/compile#a-feature-with-frontend) adds, removes, updates and audits its JavaScript dependencies.

---

## Example

```bash
splent feature:npm my_feature install chart.js@4.5.1
splent feature:npm my_feature uninstall chart.js
splent feature:npm my_feature outdated
splent feature:npm my_feature ls --all
splent feature:npm my_feature audit --omit=dev --omit=peer
```

## Arguments

| Argument | Description |
|----------|-------------|
| `<feature>` | The feature, `my_feature`, `splent_feature_my_feature` or `splent-io/splent_feature_my_feature`. Its working copy at the workspace root: a pinned version (`my_feature@v1.0.0`) never changes, and is refused. |
| `<npm arguments>` | What npm runs, as you would type it after `npm`. Options are npm's, passed as they are. |

---

## What it does

1. **Runs npm** in a throwaway container of the toolchain image, with the network, as the workspace's owner. Only the feature's `frontend/` is mounted, read-write, and npm's cache is `.splent_cache/npm` in the workspace, which every run shares.
2. **Never runs an install script.** `--ignore-scripts` goes with every command.
3. **Saves exact versions.** `install`, `i`, `add`, `update`, `up` and `upgrade` also get `--save-exact`, so `frontend/package.json` names the version the lock holds, as `frontend/.npmrc` asks too.
4. **Exits with npm's exit code.**

`frontend/package.json` requires the toolchain's Node and npm lines in `engines`, and `.npmrc` sets `engine-strict`, so an `npm install` run by hand with an npm of another major refuses to touch the lock instead of rewriting it its own way.

The next [`feature:compile`](/cli/feature/compile) installs `frontend/node_modules` again from the lock (`npm ci --omit=peer`), since the lock changed: a dependency installed here is in the bundle from that build on.

## A singleton

Bootstrap is provided by the shell. Declare it as a peer, by hand, so the bundle imports `window.bootstrap` instead of shipping a second copy:

```json
"peerDependencies": { "bootstrap": "^5.2.0" }
```

Installed as a dependency, the build stops and says to move it.

## Requirements

- A feature with `frontend/package.json` at the workspace root. Create it with [`feature:frontend:init`](/cli/feature/frontend-init), or [`feature:create --frontend`](/cli/feature/create#with---frontend) for a new feature.
- Docker, and the network to reach the npm registry. The toolchain image is built on first use (see [The toolchain](/cli/feature/compile#the-toolchain)).

## See also

- [`feature:compile`](/cli/feature/compile). Build the bundle from those dependencies
- [`feature:release`](/cli/feature/release#licences-and-audit). The licences and the audit a release gates on
