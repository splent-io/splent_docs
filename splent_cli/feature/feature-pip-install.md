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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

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

{: .warning }
> Only `[tool.splent].features` is installed. `product:build` still merges a feature declared only in `features_dev` or `features_prod` into the deploy, so it fails at import time. The command lists each one first. Move it to `features` if the image needs it.

---

## What each entry installs
{: #how-each-entry-is-installed }

| Entry in `pyproject.toml` | What is installed |
|---------------------------|-------------------|
| `splent-io/splent_feature_notes@v1.3.0` | `splent_feature_notes==1.3.0`, or the git tag `v1.3.0` |
| `github.com/my-team/splent_feature_notes@v1.2.8`, a [fork](/foundations/feature-sources#forks) | Its git tag. PyPI has the original under that name |
| `splent-io/splent_feature_notes` | Whatever PyPI serves, never your workspace copy |
| A name in `[tool.splent.distributions]` | That [PyPI name](/cli/feature/release#a-pypi-name-of-your-own), such as `splent-feature-notes-alice==1.3.0`. [`feature:attach`](/cli/feature/attach) records it |

---

## When a feature changes the framework
{: #framework-moved }

A feature can need a newer framework than the one your product pins. The newer one is then installed for every feature, and the command says so.

```
  ⚠ splent_framework moved from 1.35.0 to 1.38.0.
      splent_feature_mail 1.9.0 needs >=1.36.0
    Every feature now runs on it, not only the one that asked for it. Test the product with 1.38.0 and pin that in [tool.splent.runtime], or pin releases that work with 1.35.0.
```

It is a warning, so the install still exits 0. The same goes for `splent_cli`.

---

## Falling back to the git tag

When PyPI has no such package or version, it installs `git+https://<forge>/<namespace>/<name>.git@<tag>`, with the namespace as written and then with `-` for `_`. This covers private features and those PyPI [does not serve yet](/cli/release#pypi-new-project-limits).

Only a pinned entry with a namespace falls back. Any other failure is reported as it is.

---

## uv and pip

Every feature goes in one run of uv, which applies the product's [`docker/requirements.overrides`](/cli/product/build#dockerrequirementsoverrides). An override wins over a constraint file. When there is no uv, or uv refuses, pip installs them without the overrides.

`PIP_CONSTRAINT`, `PIP_INDEX_URL`, `PIP_EXTRA_INDEX_URL` and `PIP_USER` apply to both.

When the run fails, PyPI cannot be asked or a tag is not found, the features are installed one at a time, to show which one fails. It carries on past a failure and exits 1 at the end.

---

## Reference

| Option | Description |
|--------|-------------|
| `--pypi-only` | Fail instead of falling back to the git tag |

| Message | Exit | What to do |
|---------|------|------------|
| `FAIL <spec>: ...` | 1 | Read pip's last line, printed after it |
| `... and its git tag <tag> could not be installed either` | 1 | Check the tag exists and your token can read the repository |
| `splent_framework moved from <a> to <b>` | 0 | [Pin the new framework, or an older release of the feature](#framework-moved) |
| `Installed without a version, so pip chose what PyPI serves` | 0 | Pin the entries it lists |

- It needs a selected product (`SPLENT_APP`), and features released with [`feature:release`](/cli/feature/release).
- A private repository needs [the token of its host](/cli/env/tokens#other-hosts). It reaches git through the environment, and any credential in pip's output is printed as `***`.
- The production image runs it in the builder stage of `docker/Dockerfile.<product>.prod` (see [`product:build`](/cli/product/build)). In development, `scripts/00_install_features.sh` installs the copies under `<product>/features/` as editable installs instead.
