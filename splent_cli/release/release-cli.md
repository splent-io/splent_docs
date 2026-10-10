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

Release a new version of `splent_cli` to the git forge and PyPI.

---

## Usage

```
splent release:cli [<version>] [--skip-checks] [--no-forge | --no-pypi]
    [--allow-unfinished] [--wait]
```

`<version>` must be MAJOR.MINOR.PATCH, with or without a leading `v`. Anything else, such as `1.11` or `1.2.3rc1`, is [refused](/cli/release#the-channel-gate) before anything runs.

When `<version>` is omitted, the interactive semver wizard runs. It takes the highest of the latest tag on the forge, the local tags and the version in `pyproject.toml`, and offers patch, minor, or major bump options. If the forge cannot list the tags and nothing local knows a version either, it refuses to guess.

| Option | Description |
|--------|-------------|
| `--skip-checks` | Bypass the [pre-release gate](/cli/release#pre-release-gate-lint--tests) (lint + tests), for emergencies only |
| `--no-forge` | Publish to PyPI only. Nothing at all is pushed to the forge for this version. `--no-github`, the old name, still works |
| `--no-pypi` | Publish to the forge only. The package will not exist on PyPI for this version |
| `--allow-unfinished` | Release even though the previous version never finished publishing |
| `--wait` | If PyPI's [new-project limit](/cli/release#pypi-new-project-limits) is spent, wait for it however long it takes instead of stopping |

### Examples

Interactive (recommended).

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

Explicit version (CI / automation).

```bash
splent release:cli v1.3.1
```

---

## Pipeline

1. Validates environment credentials.
2. **[Channel gate](/cli/release#the-channel-gate)**, pass one. Proves the forge and PyPI would accept this exact version before anything is spent on tests. A new PyPI project is also checked against the [new-project budget](/cli/release#pypi-new-project-limits).
3. **[Pre-release gate](/cli/release#pre-release-gate-lint--tests)**. `ruff` lint + `pytest tests/` for `splent_cli`. Aborts with no changes if either fails. Skip with `--skip-checks`.
4. **Channel gate**, pass two. The binding one, so the verdict acted on is seconds old. The new-project budget is checked again.
5. Bumps the version in `splent_cli/pyproject.toml`, stages and commits locally. Only `[project].version` is written. Other version keys are left alone. A `pyproject.toml` with no version under `[project]` is refused before anything is written, with `error: no version under [project] in <path>, so there is nothing to bump.`
6. Cleans build artifacts, builds the package, and **uploads to PyPI**.
7. Pushes `main`, creates and pushes the Git tag (`v<version>`), creates the release on the forge. These pushes and fetches never wait for a password or passphrase prompt, and they give up after 10 minutes (`error: the push to origin/main did not finish within 10 minutes.`). After the upload, that is reported as a divergence.
8. Asks the marketplace index to rebuild, best effort.

PyPI goes first because a PyPI version can never be replaced or removed, while an unpushed tag costs nothing. If step 7 fails after step 6 succeeded, the run says the channels have diverged and prints the [`release:resume`](/cli/release/resume) command that finishes the job without bumping the version.

`--no-forge` and `--no-pypi` are confirmed out loud before anything happens. See [Declaring channels](/cli/release#declaring-channels).

{: .note }
> All pending changes in the `splent_cli/` directory are included in the release commit. This is intentional. The release captures the current state of the codebase.

---

## Requirements

| Variable | Description |
|----------|-------------|
| `SPLENT_FORGE_TOKEN` | Required unless `--no-forge`. The channel gate refuses the forge channel without it, because a push, a tag and a release cannot be verified. Falls back to `GITHUB_TOKEN` when unset. |
| `TWINE_USERNAME` / `PYPI_USERNAME` | PyPI authentication (usually `__token__`). |
| `TWINE_PASSWORD` / `PYPI_PASSWORD` | PyPI API token. |

Verify credentials before releasing.

```bash
splent check:forge
splent check:pypi
```

---

## See also

- [`release:framework`](/cli/release/framework). Same pipeline for `splent_framework`
- [`release:resume`](/cli/release/resume). Finish an interrupted release
- [`feature:release`](/cli/feature/release). Feature release pipeline (includes contract inference and cache snapshot)
- [`product:release`](/cli/product/release). Product release pipeline (includes the image registries)
