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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:npm` runs npm in a feature's [`frontend/`](/cli/feature/compile#a-feature-with-frontend), inside the SPLENT toolchain image, so the lock is always written by the same npm.

```bash
splent feature:npm charts install chart.js@4.5.1
splent feature:npm charts uninstall chart.js
splent feature:npm charts outdated
splent feature:npm charts audit --omit=dev --omit=peer
```

Everything after the feature goes to npm, and the command exits with npm's exit code. `install`, `i`, `add`, `update`, `up` and `upgrade` save the exact version. The next [`feature:compile`](/cli/feature/compile) installs it from the lock.

---

## Bootstrap and feather-icons
{: #using-a-singleton-of-the-shell }

They come from the shell. Do not install them, declare them as peers in `frontend/package.json` by hand.

```json
"peerDependencies": { "bootstrap": "^5.2.0" }
```

The bundle then uses `window.bootstrap`. If you install it as a dependency, the build stops and tells you to move it.

---

## Reference

| Argument | Description |
|----------|-------------|
| `FEATURE_REF` | `charts`, `splent_feature_charts` or `splent-io/splent_feature_charts`. A pinned `@<version>` is refused |
| `NPM_ARGS` | What npm runs. Required |

- npm runs in a throwaway container of the [toolchain image](/cli/feature/compile#the-toolchain), as the workspace's owner. Only `frontend/` is mounted, and the cache is `.splent_cache/npm`.
- `--ignore-scripts` goes with every command, so packages run no install scripts.
- `frontend/.npmrc` sets `engine-strict`. An npm of another major version run by hand refuses to touch the lock.
- It needs Docker, the network, and the feature's working copy at the workspace root with `frontend/package.json`. Create that file with [`feature:frontend-init`](/cli/feature/frontend-init), or [`feature:create --frontend`](/cli/feature/create#with---frontend) in a new feature.
- A release checks the licenses and vulnerabilities of what you install. See [Licenses and audit](/cli/feature/release#licences-and-audit).
