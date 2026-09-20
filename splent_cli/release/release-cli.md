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

Release a new version of `splent_cli` to GitHub and PyPI.

---

## Usage

```
splent release:cli [<version>] [--skip-checks]
```

When `<version>` is omitted, the interactive semver wizard runs. It fetches the latest tag from GitHub and offers patch, minor, or major bump options.

`--skip-checks` bypasses the [pre-release gate](/cli/release#pre-release-gate-lint--tests) (lint + tests), for emergencies only.

### Examples

Interactive (recommended).

```bash
splent release:cli
```

```
  Fetching current version from GitHub...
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
  github   ready, diverso-lab/splent_cli accepts push, tag and release as drorganvidez
  pypi     ready, credentials accepted, splent_cli exists so this is a new version

  version  1.3.1 written to pyproject.toml
  commit   changes committed
  pypi     building package...
  pypi     uploading...
  pypi     upload complete
  tag      v1.3.1 created
  tag      v1.3.1 pushed to origin
  github   release created: https://git.splent.io/...

  splent_cli v1.3.1 released.
```

Explicit version (CI / automation).

```bash
splent release:cli v1.3.1
```

---

## Pipeline

1. Validates environment credentials.
2. **[Channel gate](/cli/release#the-channel-gate)**, pass one. Proves GitHub and PyPI would accept this exact version before anything is spent on tests.
3. **[Pre-release gate](/cli/release#pre-release-gate-lint--tests)**. `ruff` lint + `pytest tests/` for `splent_cli`. Aborts with no changes if either fails. Skip with `--skip-checks`.
4. **Channel gate**, pass two. The binding one, so the verdict acted on is seconds old.
5. Bumps the version in `splent_cli/pyproject.toml`, stages and commits.
6. Cleans build artifacts, builds the package, and **uploads to PyPI**.
7. Pushes `main`, creates and pushes the Git tag (`v<version>`), creates the GitHub Release.

PyPI goes first because a PyPI version can never be replaced or removed, while an unpushed tag costs nothing. If step 7 fails after step 6 succeeded, the run says the channels have diverged and prints the [`release:resume`](/cli/release/resume) command that finishes the job without bumping the version.

`--no-github`, `--no-pypi` and `--allow-unfinished` are available here too. See [Declaring channels](/cli/release#declaring-channels).

{: .note }
> All pending changes in the `splent_cli/` directory are included in the release commit. This is intentional. The release captures the current state of the codebase.

---

## Requirements

| Variable | Description |
|----------|-------------|
| `SPLENT_FORGE_TOKEN` | Required. The channel gate refuses to start without it, because a push, a tag and a release cannot be verified. Also what keeps the semver wizard off the anonymous rate limit. |
| `TWINE_USERNAME` / `PYPI_USERNAME` | PyPI authentication (usually `__token__`). |
| `TWINE_PASSWORD` / `PYPI_PASSWORD` | PyPI API token. |

Verify credentials before releasing.

```bash
splent check:github
splent check:pypi
```

---

## See also

- [`release:framework`](/cli/release/framework). Same pipeline for `splent_framework`
- [`release:resume`](/cli/release/resume). Finish an interrupted release
- [`feature:release`](/cli/feature/release). Feature release pipeline (includes contract inference and cache snapshot)
- [`product:release`](/cli/product/release). Product release pipeline (includes Docker Hub)
