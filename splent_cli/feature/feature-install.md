---
layout: default
title: feature:install
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/install
nav_order: 1
---

# feature:install
{: .no_toc }

Install a feature into the active product in one interactive step (clone, register, configure, and start).
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Usage

```
splent feature:install <namespace>/<feature_name> [options]
```

### Options

| Option | Description |
|--------|-------------|
| `--editable` | Clone as editable at workspace root |
| `--pinned` | Pin a released version from cache |
| `--version <tag>` | Version to pin (e.g. `v1.2.3`). Pinned mode only. Skips version selection |
| `--dev` | Add to `features_dev` (development only) |
| `--prod` | Add to `features_prod` (production only) |

If neither `--editable` nor `--pinned` is given, the command detects whether the feature already exists at the workspace root (→ editable) or prompts you to choose.

---

## Examples

```bash
# Interactive — asks mode + version
splent feature:install splent-io/splent_feature_nginx

# Pin a specific version, no prompts
splent feature:install splent-io/splent_feature_redis --pinned --version v1.5.6

# Editable, dev-only
splent feature:install drorganvidez/fake_users --editable --dev
```

---

## What it does

`feature:install` orchestrates several existing commands into a single flow.

### Pinned mode

```
  installing redis (pinned)

  version  fetching available versions...

    1)  v1.5.6 (latest)
    2)  v1.5.5
    3)  v1.5.4

  Select version [1]: 1
  version  selected v1.5.6
  cache    redis@v1.5.6 already cached
  attach   redis@v1.5.6
  env      generate + merge
  docker   starting redis services

  redis installed.
```

| Step | What happens | Delegated to |
|------|-------------|-------------|
| **Version selection** | Fetches the newest semver tags (up to ten) from the forge and presents a numbered list. Default is latest. Skipped if `--version` is passed. | `_get_available_versions()` |
| **Clone** | Fetches exactly that version into `.splent_cache/` when it is not cached yet, with no fallback to the default branch. A version whose tag does not exist is refused with `<feature> has no version <version> on the forge, so nothing was installed.` and exit 1. Nothing is cached or pinned. Skipped if the version is already in cache. | `feature:clone` |
| **Dependency check** | Reads `[tool.splent.contract.requires].features` from the feature's `pyproject.toml`. If any are missing from the product, prompts to install them first (recursive). | See [Dependency resolution](#dependency-resolution) |
| **Attach** | Adds `ns/feature@version` to `pyproject.toml`, creates versioned symlink, runs `pip install -e` in the web container, triggers Flask reload. | `feature:attach` |
| **Env merge** | Generates and merges `.env` files so new variables (ports, upstream hosts) are available. | `product:env --generate + --merge` |
| **Docker** | Starts the feature's own Docker services (if it has a compose file). Only the feature's containers. The product is not restarted. | `docker compose up -d` |

### Editable mode

```
  installing nginx (editable)

  clone    nginx (editable)
  add      nginx
  env      generate + merge
  docker   starting nginx services

  nginx installed.
```

| Step | What happens | Delegated to |
|------|-------------|-------------|
| **Clone** | `git clone` to workspace root (latest tag, or the default branch when there is none), SSH first and HTTPS as fallback. Skipped if directory already exists. A fresh clone is then switched to `main` with its full history and the standard fetch refspec, as `feature:unlock` does. If that fails, it prints `Could not switch <short> to its main branch.` and the install goes on, with the working copy left at the release it was cloned from. | `git clone` |
| **Dependency check** | Same as pinned. Reads contract, prompts for missing dependencies. | See [Dependency resolution](#dependency-resolution) |
| **Add** | Adds `ns/feature` (no version) to `pyproject.toml`, creates symlink, runs `pip install -e`, triggers Flask reload. | `feature:add` |
| **Env merge** | Same as pinned. | `product:env` |
| **Docker** | Same as pinned. | `docker compose up -d` |

---

## Dependency resolution

After cloning a feature (but before registering it in the product), `feature:install` reads its contract to check for required features.

```toml
# splent_feature_notes_tags/pyproject.toml
[tool.splent.contract.requires]
features = ["notes"]
```

If any required features are missing from the product, the command lists them and asks whether to install them first.

```
  notes_tags requires features not installed in my_first_app:
    - notes

  Install them first? [Y/n]: y
```

Accepting triggers a **recursive** `feature:install` for each missing dependency. If `notes` itself requires `auth`, that will be detected and resolved too, all the way down the chain.

### Why the contract and not the UVL?

The UVL defines the variability model of the SPL, which features *can* coexist and under what constraints. But a feature being installed might not be in the UVL yet (e.g. a third-party feature, or a new feature you just created). The contract's `requires.features` is declared by the feature author and is always available in its `pyproject.toml`, regardless of whether the feature appears in any UVL model.

### What it checks

- Source. `[tool.splent.contract.requires].features` in the feature's `pyproject.toml`
- Compared against. All features declared in the product's `pyproject.toml` (across `features`, `features_dev`, and `features_prod`)
- Matching. By short name (e.g. `"auth"` matches `splent-io/splent_feature_auth` or `splent-io/splent_feature_auth@v1.5.7`)
- Namespace. A missing dependency is installed from the namespace of its declaration in any product of the workspace, spelled as there. Failing that it uses the namespace of its copy in `.splent_cache`, then of an editable copy at the workspace root, then `splent-io`. It is never taken from the namespace of the feature that requires it.

---

## How it relates to other commands

`feature:install` does **not** replace the lower-level commands. It composes them.

| Command | Scope | When to use directly |
|---------|-------|---------------------|
| `feature:clone` | Download to cache | When you only want to cache a version without installing |
| `feature:add` | Register editable | When the feature is already at workspace root and you don't need env merge or Docker |
| `feature:attach` | Register pinned | When the feature is already cached and you don't need env merge or Docker |
| **`feature:install`** | **All of the above + env + Docker** | **Default for most installations** |

---

## Requirements

- A product must be selected (`splent product:select`).
- `SPLENT_APP` must be set. `SPLENT_ENV` is optional and defaults to `dev`. It selects the environment (dev or prod) used for the env merge and the Docker services. The dependency check reads all three lists whatever `SPLENT_ENV` is.
- For pinned mode, the forge (`git.splent.io` by default) must be reachable, to fetch tags and clone, unless `--version` names a version already in the cache.
- For editable mode, the repository must be accessible via SSH or HTTPS.

---

## See also

- [`feature:clone`](/cli/feature/clone). Clone a feature into the local cache
- [`feature:add`](/cli/feature/add). Register an editable feature (low-level)
- [`feature:attach`](/cli/feature/attach). Register a pinned feature (low-level)
- [`feature:remove`](/cli/feature/remove). Uninstall a feature from the product
- [Env placeholders](/foundations/env-placeholders). `__PRODUCT__` and `__FEATURE_HOST_DIR__` resolved during env merge
