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

## Introduction

`feature:pip-install` installs the features your product declares from PyPI, or from their git tag when PyPI does not serve them. The production image and CI run it. In development the local copies are installed instead, so you rarely run it by hand.

```bash
splent feature:pip-install
```

```
  Installing 3 feature(s)...

  installing splent_feature_auth==1.2.0
  ok splent_feature_auth==1.2.0
  installing splent_feature_notes==1.3.0
  ok splent_feature_notes==1.3.0
  installing splent_feature_tags==0.1.0
  pypi does not serve splent_feature_tags==0.1.0, installing its git tag v0.1.0 instead
  ok git+https://git.splent.io/splent-io/splent_feature_tags.git@v0.1.0

  Installed from their git tag because PyPI does not serve them. A tag is immutable, so the image is still reproducible:
    splent_feature_tags v0.1.0

  All 3 feature(s) installed from PyPI and git tags.
```

Only `[tool.splent].features` is read. A failure does not stop the run, and the command exits 1 at the end.

---

## How each entry is installed

| Entry in `pyproject.toml` | What pip installs |
|---------------------------|-------------------|
| `splent-io/splent_feature_notes@v1.3.0` | `splent_feature_notes==1.3.0`, or the git tag `v1.3.0` |
| `splent-io/splent_feature_notes` | `splent_feature_notes`, whatever PyPI serves |
| The same, with a name in `[tool.splent.distributions]` | That PyPI name, such as `splent-feature-notes-alice==1.3.0` |

A feature published under a [PyPI name of its own](/cli/feature/release#a-pypi-name-of-your-own) is installed by that name, which [`feature:attach`](/cli/feature/attach) records. The import package stays the same.

---

## Falling back to the git tag

The tag and the PyPI package come from the same commit, so both are the same release. When PyPI has no such package or version, the command installs `<name> @ git+https://<forge>/<namespace>/<name>.git@<tag>` instead. It tries the namespace as written, then with `_` turned into `-`.

That covers a feature PyPI does not serve yet, as while PyPI refuses new projects (see [PyPI new-project limits](/cli/release#pypi-new-project-limits)), and a private feature never published there.

Only a pinned, namespaced entry can fall back. Any other pip failure, such as the network or a wheel that will not build, is reported as it is.

---

## Requiring PyPI

```bash
splent feature:pip-install --pypi-only
```

A feature PyPI does not serve fails, instead of falling back to its tag.

---

## Where each path applies

| Context | What installs the features | From where |
|---------|----------------------------|------------|
| Development | `scripts/00_install_features.sh`, with `pip install -e` | `<product>/features/`, linked to the cache or the workspace root |
| Production image | `splent feature:pip-install`, in the builder stage of `docker/Dockerfile.<product>.prod` | PyPI, or the git tag |
| CI | `splent feature:pip-install` | PyPI, or the git tag |

A production build takes nothing from your workspace.

---

## Advanced

{: .warning }
> A feature declared only in `features_dev` or `features_prod` is not installed, though `product:build` merges it into the deploy env and Compose, so it fails at import time. The command lists every such entry first. Move it to `features` if the image needs it.

{: .note }
> An entry without `@version` is installed by bare name from PyPI, never from your workspace copy, and cannot fall back to a tag. Each one is listed at the end.

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `--pypi-only` | Fail instead of falling back to the git tag of a feature PyPI does not serve |

### Messages

| Message | Exit | What to do |
|---------|------|------------|
| `Declared elsewhere and NOT installed by this command` | 0 | Move them to `[tool.splent].features` if the image needs them |
| `No features declared in [tool.splent].features.` | 0 | Nothing to install |
| `FAIL <spec>: ...` | 1 | Read pip's last line, printed after it |
| `FAIL <spec>: not on PyPI, and its git tag <tag> could not be installed either` | 1 | Check the tag exists and your forge token can read the repository |
| `Installed without a version, so pip chose what PyPI serves` | 0 | Pin the entries it lists |

---

## Requirements

- A selected product (`SPLENT_APP`).
- Features released with [`feature:release`](/cli/feature/release), on PyPI, tagged on the forge, or both.
- For a private repository, `SPLENT_FORGE_TOKEN` (or `GITHUB_TOKEN`). The token reaches git through its environment, never the URL, and any credential in pip's output is printed as `***`.

---

## See also

- [`product:build`](/cli/product/build) builds the production image that runs this command.
- [`product:resolve`](/cli/product/resolve) clones pinned features from their tag for development.
