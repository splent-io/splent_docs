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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:fork` forks a feature into your account on the forge, and clones the fork into `.splent_cache/features/<your_namespace>/<feature>@<version>/`, ready to edit.

```bash
splent feature:fork splent_feature_notes
```

```
🔁 Forking splent-io/splent_feature_notes into alice on git.splent.io...
🌐 Fork created: https://git.splent.io/alice/splent_feature_notes
✅ Fork is ready.

🚀 Cloning fork into local namespace...

⬇️ Cloning alice/splent_feature_notes@v1.0.0
...
🔓 Fork unlocked for editing.
```

It clones `v1.0.0` unless you name another version. If the fork has no such tag, it clones the default branch.

```bash
splent feature:fork splent_feature_notes --version v1.2.7
```

---

## Requirements

| Variable | What it holds | If unset |
|----------|---------------|----------|
| `SPLENT_FORGE_TOKEN` | A token that can create repositories in your account | `GITHUB_TOKEN` |
| `SPLENT_FORGE_USER` | The account that receives the fork | `GITHUB_USER` |
| `SPLENT_DEFAULT_ORG` | The organisation it forks from | `splent-io` |

---

## Reference

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_NAME` | The repository to fork, such as `splent_feature_notes`. Put a namespace in front to fork from another account |
| `-v`, `--version` | The version to clone. Defaults to `v1.0.0` |

If the fork takes more than 15 seconds, you read `Fork may still be processing.` and the clone is tried anyway.

| Exit code | When |
|-----------|------|
| 1 | `SPLENT_FORGE_TOKEN` or `SPLENT_FORGE_USER` is not set, or the clone fails |
| 2 | The forge cannot be reached, refuses the fork (rate limit, access denied or another HTTP error), or answers without the fork's URL |

---

## See also

- [`feature:clone`](/cli/feature/clone) copies a release into the cache without forking.
- [`feature:release`](/cli/feature/release) publishes your version.
- [`product:fork`](/cli/product/fork) forks a whole product.
