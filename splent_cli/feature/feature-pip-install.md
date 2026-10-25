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

Installs the features the active product declares from PyPI, or from their git tag when PyPI does not serve them. It is what the production image and CI run. Development installs the local checkouts instead.
{: .fs-4 .fw-300 }

---

## Example

```bash
splent feature:pip-install
```

```
  Installing 7 feature(s)...

  installing splent_feature_notes==1.5.3
  ok splent_feature_notes==1.5.3
  installing splent_feature_landing==1.5.2
  ok splent_feature_landing==1.5.2
  installing splent_feature_tags==0.1.0
  pypi does not serve splent_feature_tags==0.1.0, installing its git tag v0.1.0 instead
  ok git+https://git.splent.io/splent-io/splent_feature_tags.git@v0.1.0
  ...

  Installed from their git tag because PyPI does not serve them. A tag is immutable, so the image is still reproducible:
    splent_feature_tags v0.1.0

  All 7 feature(s) installed from PyPI and git tags.
```

## Options

| Option | Description |
|--------|-------------|
| `--pypi-only` | Fail instead of falling back to the git tag of a feature PyPI does not serve. |

---

## What it does

1. **Reads `[tool.splent].features`** from the product's `pyproject.toml`. `features_dev` and `features_prod` are not installed (see [Special cases](#special-cases)).
2. **Installs each entry from PyPI** with `pip install`.
3. **Falls back to the git tag** when pip fails because PyPI has no such package or version, and the entry is pinned and namespaced. It installs `<name> @ git+https://git.splent.io/<org>/<name>.git@<tag>`, trying the namespace as written and then with `_` turned into `-`. The tag and the PyPI package come from the same commit, so both name one immutable release. Any other pip failure (network, build, dependency conflict) is reported as it is.
4. **Reports** every feature installed from its tag and every failure. A failure does not stop the run, and the command exits non zero at the end.

The fallback covers a feature PyPI does not serve yet, for instance while PyPI refuses to create new projects (see [PyPI new-project limits](/cli/release#pypi-new-project-limits)), and a private feature never published there.

| Entry in `pyproject.toml` | What pip installs |
|-----------------|-------------|
| `splent-io/splent_feature_notes@v1.5.3` | `splent_feature_notes==1.5.3`, falling back to `git+https://<forge>/splent-io/splent_feature_notes.git@v1.5.3` |
| `splent-io/splent_feature_notes`, no version | `splent_feature_notes`, whatever PyPI serves |
| `splent-io/splent_feature_notes@v1.0.0`, with `splent_feature_notes = "splent-feature-notes-alice"` in `[tool.splent.distributions]` | `splent-feature-notes-alice==1.0.0`, and the fallback names the same distribution |

A feature published under a [PyPI name of its own](/cli/feature/release#a-pypi-name-of-your-own) is installed by that name, which [`feature:attach`](/cli/feature/attach) records in `[tool.splent.distributions]`. The import package does not change.

### Where each path applies

| Context | What installs the features | From where |
|---------|---------------------------|----------------------|
| Development | `scripts/00_install_features.sh` (`pip install -e`), run by `entrypoints/entrypoint.dev.sh` | `<product>/features/<org>/<name>`, which [`product:resolve`](/cli/product/resolve) fills from the git tag into `.splent_cache/features/`, or links to a checkout at the workspace root |
| Production image | `splent feature:pip-install`, in the builder stage of `docker/Dockerfile.<product>.prod` | PyPI, or the git tag |
| CI | `splent feature:pip-install` | PyPI, or the git tag |

Your local code reaches a container only in development. A production build takes nothing from the workspace.

---

## Special cases

- **A feature declared only in `features_dev` or `features_prod`.** It is not installed, though `product:build` merges it into the deploy env and Compose, so it fails at import time. The command lists every such entry before it starts.
- **An entry without `@version`.** It is installed by bare name from PyPI, whatever version PyPI serves, and not from the workspace checkout. It cannot fall back to a tag. Every one is reported at the end.

## Requirements

- A selected product (`SPLENT_APP`).
- Features released with [`feature:release`](/cli/feature/release), on PyPI, tagged on the forge, or both.
- PyPI reachable, and the forge for a feature that falls back to its tag. A private repository needs `SPLENT_FORGE_TOKEN` (or `GITHUB_TOKEN`). The token reaches the git that pip runs through its environment, never the requirement URL, and any credential in pip's output is printed as `***`.

## See also

- [`product:build`](/cli/product/build). Build the production image that runs this command
- [`product:resolve`](/cli/product/resolve). Clone pinned features from their tag for development
