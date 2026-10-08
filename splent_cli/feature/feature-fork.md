---
layout: default
title: feature:fork
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/fork
nav_order: 3
---

# feature:fork
{: .no_toc }

Fork a feature from the official namespace on the git forge and clone it locally.

---

## Usage

```
splent feature:fork <repo_name> [--version <version>]
```

### Example

```
splent feature:fork splent_feature_notes
```

Specify a version.

```
splent feature:fork splent_feature_notes --version v1.2.7
```

---

## Description

This command does the following.

1. Forks `splent-io/<repo_name>` (the upstream organisation can be changed with `SPLENT_DEFAULT_ORG`) into the `SPLENT_FORGE_USER` account (`GITHUB_USER` is read as a fallback) on the configured forge (`git.splent.io` by default), through the forge API.
2. Waits until the fork is ready (up to five checks, three seconds apart).
3. Clones the fork into the local `.splent_cache` with [`feature:clone`](/cli/feature/clone), then makes the cached copy writable, since a fork is meant to be edited.

`<repo_name>` is the repository name, e.g. `splent_feature_notes`. The cloned version defaults to `v1.0.0` unless `--version` (`-v`) is given; if that tag does not exist in the fork, the default branch is cloned instead.

---

## Requirements

Environment variables.

- `SPLENT_FORGE_TOKEN` (`GITHUB_TOKEN` is read as a fallback)
- `SPLENT_FORGE_USER`, the forge account that receives the fork (`GITHUB_USER` is read as a fallback)

The token must have permission to create repositories (forks) in that account.

---

## Result

After execution.

- A fork exists under your account on the forge.
- The forked repository is cloned into this path.

```
<workspace>/.splent_cache/features/<your_namespace>/<repo_name>@<version>/
```

You can now modify and release your own version of the feature.
