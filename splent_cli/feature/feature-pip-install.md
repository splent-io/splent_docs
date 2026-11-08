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

`feature:pip-install` installs the features your product declares from PyPI, or from their git tag when PyPI does not serve them. The production image and CI run it, so you rarely run it by hand.

```bash
splent feature:pip-install
```

```
  Installing 2 feature(s)...

  pypi  splent_feature_notes==1.3.0
  git   git+https://git.splent.io/splent-io/splent_feature_tags.git@v0.1.0 (3f2a9c1d07be)

    Installed 2 packages in 41ms

  Installed from their git tag because PyPI does not serve them. A tag is immutable, so the image is still reproducible:
    splent_feature_tags v0.1.0

  All 2 feature(s) installed from PyPI and git tags.
```

Only `[tool.splent].features` is read. Every feature goes in a single run, resolved together. When that run fails, the command installs them again one at a time to tell you which one broke it, carries on past a failure and exits 1 at the end.

---

## uv, and pip when there is no uv

The run goes through uv when it is installed, as in the production image. uv resolves the features against what is already installed, applies the product's [`docker/requirements.overrides`](/cli/product/build#dockerrequirementsoverrides) and installs only what is missing. When there is no uv, or uv refuses, pip installs them, without the overrides. `PIP_CONSTRAINT`, `PIP_INDEX_URL`, `PIP_EXTRA_INDEX_URL` and `PIP_USER` apply to both. An override wins over a constraint file, so a lock written before it, still pinning the old version, does not stop the install.

---

## How each entry is installed

| Entry in `pyproject.toml` | What is installed |
|---------------------------|-------------------|
| `splent-io/splent_feature_notes@v1.3.0` | `splent_feature_notes==1.3.0`, or the git tag `v1.3.0` |
| `splent-io/splent_feature_notes` | Whatever PyPI serves, never your workspace copy |
| A name in `[tool.splent.distributions]` | That PyPI name, such as `splent-feature-notes-alice==1.3.0` |

A feature published under a [PyPI name of its own](/cli/feature/release#a-pypi-name-of-your-own) is installed by that name, which [`feature:attach`](/cli/feature/attach) records.

---

## Falling back to the git tag

The tag and the PyPI package come from the same commit, so both are the same release. When PyPI has no such package or version, the command installs `git+https://<forge>/<namespace>/<name>.git@<tag>`, with the namespace as written and then with `-` for `_`.

Before the run, the command asks PyPI about every pinned feature and looks up the commit of each tag it falls back to. The commit is what gets installed, so the wheel built from it is cached and a later build reuses it. When PyPI cannot be asked, or a tag is not found, the features are installed one at a time instead.

That covers a private feature, and one PyPI does not serve yet (see [PyPI new-project limits](/cli/release#pypi-new-project-limits)). Only a pinned, namespaced entry falls back. Any other failure is reported as it is.

```bash
splent feature:pip-install --pypi-only
```

`--pypi-only` fails instead of falling back.

---

## Where it runs

In development, `scripts/00_install_features.sh` installs the copies under `<product>/features/` as editable installs, through uv with the same overrides. The production image runs `splent feature:pip-install` in the builder stage of `docker/Dockerfile.<product>.prod`, and so does CI. A production build takes nothing from your workspace.

{: .warning }
> A feature declared only in `features_dev` or `features_prod` is not installed, yet `product:build` merges it into the deploy, so it fails at import time. The command lists each one first. Move it to `features` if the image needs it.

---

## Reference

| Option | Description |
|--------|-------------|
| `--pypi-only` | Fail instead of falling back to the git tag |

| Message | Exit | What to do |
|---------|------|------------|
| `FAIL <spec>: ...` | 1 | Read pip's last line, printed after it |
| `... and its git tag <tag> could not be installed either` | 1 | Check the tag exists and your token can read the repository |
| `Installed without a version, so pip chose what PyPI serves` | 0 | Pin the entries it lists |

---

## Requirements

- A selected product (`SPLENT_APP`).
- Features released with [`feature:release`](/cli/feature/release).
- For a private repository, `SPLENT_FORGE_TOKEN` (or `GITHUB_TOKEN`). It reaches git through the environment, and any credential in pip's output is printed as `***`.

---

## See also

- [`product:build`](/cli/product/build) builds the production image that runs this command.
- [`product:resolve`](/cli/product/resolve) fetches pinned features for development.
