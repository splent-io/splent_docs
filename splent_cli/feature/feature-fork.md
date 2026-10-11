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

Forks a feature from the official organisation on the forge into your account, and clones the fork into `.splent_cache` ready to edit. From there you can change it and release your own version.

---

## Example

```bash
splent feature:fork splent_feature_notes
splent feature:fork splent_feature_notes --version v1.2.7
```

The fork lands in `<workspace>/.splent_cache/features/<your_namespace>/<repo_name>@<version>/`.

## Options

| Option | Description |
|--------|-------------|
| `--version`, `-v` | The version to clone. Defaults to `v1.0.0`. When the fork has no such tag, the default branch is cloned. |

---

## What it does

1. Forks `splent-io/<repo_name>` into the `SPLENT_FORGE_USER` account through the forge API, on the configured forge (`git.splent.io` by default). `SPLENT_DEFAULT_ORG` changes the upstream organisation.
2. Waits until the fork is ready, up to five checks three seconds apart.
3. Clones the fork with [`feature:clone`](/cli/feature/clone) and makes the cached copy writable.

## Requirements

- `SPLENT_FORGE_TOKEN`, with permission to create repositories in that account. `GITHUB_TOKEN` is read when it is unset.
- `SPLENT_FORGE_USER`, the account that receives the fork. `GITHUB_USER` is read when it is unset.
