---
layout: default
title: release:cli
parent: Release
grand_parent: SPLENT CLI
permalink: /cli/release/cli
nav_order: 1
---

# release:cli
{: .no_toc }

Releases a new version of `splent_cli` to the git forge and PyPI, through the [release pipeline](/cli/release#the-pipeline). Without a version it asks which bump you want.

---

## Example

```bash
splent release:cli
```

```
  Reading the current version...
  Current version: v1.3.0

  Bump type:
    [1] patch  v1.3.1   bug fixes, no new features
    [2] minor  v1.4.0   new features, backward compatible
    [3] major  v2.0.0   breaking changes
    [4] cancel

  Choice: 1

  Will release as v1.3.1
  Proceed? [y/N]: y

  Releasing splent_cli v1.3.1

  Release gate (channels)
  forge    ready, splent-io/splent_cli accepts push, tag and release as drorganvidez
  pypi     ready, credentials accepted, splent_cli exists so this is a new version

  Pre-release checks (lint + tests)
  checks   ruff (lint + format)...
  checks   lint OK
  checks   tests...
  checks   tests OK

  Re-checking the channels, right before publishing
  forge    ready, splent-io/splent_cli accepts push, tag and release as drorganvidez
  pypi     ready, credentials accepted, splent_cli exists so this is a new version

  version  1.3.1 written to pyproject.toml
  commit   changes committed locally
  pypi     building package...
  pypi     uploading...
  pypi     upload complete
  push     origin/main updated
  tag      v1.3.1 created
  tag      v1.3.1 pushed to origin
  forge    release created https://git.splent.io/splent-io/splent_cli/releases/tag/v1.3.1

  index    marketplace index rebuild requested, so this version appears there within a couple of minutes.
  splent_cli v1.3.1 released.
```

In CI, give the version.

```bash
splent release:cli v1.3.1
```

## Options

| Option | Description |
|--------|-------------|
| `<version>` | MAJOR.MINOR.PATCH, with or without a leading `v`. Anything else, such as `1.11` or `1.2.3rc1`, is [refused](/cli/release#the-channel-gate) before anything runs. Omit it for the semver wizard |
| `--skip-checks` | Skip the [lint and tests](/cli/release#pre-release-gate-lint--tests), for emergencies only |
| `--no-forge` | Publish to PyPI only. Nothing is pushed to the forge for this version. `--no-github` is an alias |
| `--no-pypi` | Publish to the forge only. The package will not exist on PyPI for this version |
| `--allow-unfinished` | Release even though the previous version never finished publishing |
| `--wait` | When PyPI's [new-project limit](/cli/release#pypi-new-project-limits) is spent, wait however long it takes instead of stopping |

`--no-forge` and `--no-pypi` are confirmed out loud before anything happens. See [Declaring channels](/cli/release#declaring-channels).

---

## What it does

It runs the [release pipeline](/cli/release#the-pipeline) on `splent_cli/`.

1. The wizard, when no version is given, takes the highest of the forge's latest tag, the local tags and `pyproject.toml`, and offers patch, minor or major. When nothing knows a version, it refuses to guess.
2. The tests are `ruff` and `pytest tests/` in `splent_cli/`.
3. The commit holds every pending change to tracked files in `splent_cli/`, so the release captures the current state of the code.
4. After the upload it pushes `main`, pushes the tag `v<version>` and creates the release on the forge. A failure there is a [divergence](/cli/release#divergence), finished with [`release:resume`](/cli/release/resume).

The containers that run the workspace's checkout then record its new version: in the CLI's container and in each running product web container (`<product>_web`) that installs `splent_cli` editable from `/workspace/splent_cli`, the release installs the checkout again, as root, with `--no-deps` and without build isolation, and gives what pip wrote back to the workspace's owner. pip keeps the version of the day an editable package was installed, so before CLI 1.45 a release gate asking for `splent_cli>=X` failed in a container that ran X, and `pip install -e` of a feature that asks for the new version would fetch it from PyPI in place of the checkout. A container that cannot be refreshed is named with the command to run by hand, and the release is done anyway. The development start script of a product installs the checkout again too when the versions differ.

## Requirements

| Variable | Description |
|----------|-------------|
| `SPLENT_FORGE_TOKEN` | Required unless `--no-forge`, or the gate blocks the forge channel. Falls back to `GITHUB_TOKEN` |
| `TWINE_USERNAME` or `PYPI_USERNAME` | PyPI user, usually `__token__` |
| `TWINE_PASSWORD` or `PYPI_PASSWORD` | PyPI API token |

Check them with `splent check:forge` and `splent check:pypi`.

## See also

- [`release:framework`](/cli/release/framework) releases `splent_framework` the same way.
- [`feature:release`](/cli/feature/release) and [`product:release`](/cli/product/release) add the contract, the snapshot and the image.
