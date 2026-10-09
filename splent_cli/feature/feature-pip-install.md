---
layout: default
title: feature:pip-install
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/pip-install
nav_order: 8
---

# feature:pip-install
{: .no_toc }

Install the declared features from PyPI, or from their git tag when PyPI does not serve them.
{: .fs-4 .fw-300 }

---

## Usage

```
splent feature:pip-install [--pypi-only]
```

| Option | Description |
|--------|-------------|
| `--pypi-only` | Fail instead of falling back to the git tag of a feature PyPI does not serve. |

The command installs the features declared in the active product's `pyproject.toml`.

---

## Description

Reads `[tool.splent].features` from the product's `pyproject.toml` and installs each entry with `pip install`. PyPI is tried first. If pip fails **because PyPI has no such package or version** (and the entry is pinned and namespaced), the command installs the same release from its git tag on the forge instead, `pip install <name> @ git+https://git.splent.io/<org>/<name>.git@<tag>`, trying the namespace as written and then with `_` turned into `-`. The tag and the PyPI package are built from the same commit, so both name one immutable release. Any other pip failure (network, build, dependency conflict) is reported as it is, with no fallback.

The fallback matters because PyPI can refuse to create a new project for a while (see [PyPI new-project limits](/cli/release#pypi-new-project-limits)), and because a private feature may never be published there.

This is what the **production image** runs. `scripts/00_install_features.sh`, which does `pip install -e` against the local checkout, is the development path and never runs here.

Two things about this are worth stating plainly rather than discovering.

- **Only `[tool.splent].features` is read.** `features_dev` and `features_prod` are **not** installed by this command, even though `product:build` merges them into the deploy env and Compose. A feature declared only under `features_prod` reaches the image's configuration and is never installed into it, and fails at import time with nothing pointing back at the declaration. The command lists any such entry before it starts.
- **An entry without `@version` becomes a bare package name.** It does not fail, and it does not install the workspace checkout. pip resolves it against PyPI and installs whatever is published there, which may be years old, and it cannot fall back to a git tag because it names none. Every one is reported at the end for exactly that reason.

### Version resolution

| pyproject entry | pip command |
|-----------------|-------------|
| `splent-io/splent_feature_auth@v1.5.3` | `pip install splent_feature_auth==1.5.3`, falling back to `git+https://<forge>/splent-io/splent_feature_auth.git@v1.5.3` |
| `splent-io/splent_feature_auth` (no version) | `pip install splent_feature_auth` (whatever PyPI serves) |
| `splent-io/splent_feature_notes@v1.0.0` with `splent_feature_notes = "splent-feature-notes-alice"` in `[tool.splent.distributions]` | `pip install splent-feature-notes-alice==1.0.0`, and the git fallback names the same distribution |

A feature published on PyPI under a name of its own is installed by that name. [`feature:attach`](/cli/feature/attach) records it in `[tool.splent.distributions]`; the import package does not change.

---

## Example output

```
  Installing 7 feature(s)...

  installing splent_feature_auth==1.5.3
  ok splent_feature_auth==1.5.3
  installing splent_feature_public==1.5.2
  ok splent_feature_public==1.5.2
  installing splent_feature_tags==0.1.0
  pypi does not serve splent_feature_tags==0.1.0, installing its git tag v0.1.0 instead
  ok git+https://git.splent.io/splent-io/splent_feature_tags.git@v0.1.0
  ...

  Installed from their git tag because PyPI does not serve them. A tag is immutable, so the image is still reproducible:
    splent_feature_tags v0.1.0

  All 7 feature(s) installed from PyPI and git tags.
```

A failure does not stop the run. Every failing spec is collected, listed at the end, and the command exits non zero.

---

## Where each path applies

| Context | What installs the features | Where they come from |
|---------|---------------------------|----------------------|
| Development | `scripts/00_install_features.sh` (`pip install -e`), run by `entrypoints/entrypoint.dev.sh` | `<product>/features/<org>/<name>`, filled by [`product:resolve`](/cli/product/resolve) from the git tag into `.splent_cache/features/`, or symlinked to a checkout at the workspace root |
| Production image | `splent feature:pip-install`, in the builder stage of `docker/Dockerfile.<product>.prod` | PyPI, or the git tag on the forge |
| CI pipeline | `splent feature:pip-install` | PyPI, or the git tag on the forge |

Your local code only ever reaches a container in development. A production build resolves nothing from the workspace.

---

## Requirements

- `SPLENT_APP` must be set.
- PyPI must be reachable, and the forge too for any feature that falls back to its git tag. A private repository needs `SPLENT_FORGE_TOKEN` (or `GITHUB_TOKEN`) for the HTTPS clone. The token is handed to the git that pip runs through its environment, never in the requirement URL, and any credential in pip's output is printed as `***`.
- Features must be released (via `feature:release`), meaning published to PyPI, tagged on the forge, or both.

---

## See also

- [`feature:release`](/cli/feature/release). Publish a feature to PyPI
- [`product:resolve`](/cli/product/resolve). Clone pinned features from their git tag for development
- [`product:build`](/cli/product/build). Build the production Docker image
