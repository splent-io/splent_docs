---
layout: default
title: release:framework
parent: Release
grand_parent: SPLENT CLI
permalink: /cli/release/framework
nav_order: 2
---

# release:framework
{: .no_toc }

Release a new version of `splent_framework` to the git forge and PyPI.

---

## Usage

```
splent release:framework [<version>] [--skip-checks] [--no-forge | --no-pypi]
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
splent release:framework
```

Explicit version (CI / automation).

```bash
splent release:framework v1.4.1
```

---

## Pipeline

1. Validates environment credentials.
2. **[Channel gate](/cli/release#the-channel-gate)**, pass one. Proves the forge and PyPI would accept this exact version before anything is spent on tests. A new PyPI project is also checked against the [new-project budget](/cli/release#pypi-new-project-limits).
3. **[Pre-release gate](/cli/release#pre-release-gate-lint--tests)**. `ruff` lint + `pytest tests/` for `splent_framework`. Aborts with no changes if either fails. Skip with `--skip-checks`.
4. **Channel gate**, pass two. The binding one, so the verdict acted on is seconds old. The new-project budget is checked again.
5. Bumps the version in `splent_framework/pyproject.toml`, stages and commits locally. Only `[project].version` is written. Other version keys are left alone. A `pyproject.toml` with no version under `[project]` is refused before anything is written, with `error: no version under [project] in <path>, so there is nothing to bump.`
6. Cleans build artifacts, builds the package, and **uploads to PyPI**.
7. Pushes `main`, creates and pushes the Git tag (`v<version>`), creates the release on the forge. These pushes and fetches never wait for a password or passphrase prompt, and they give up after 10 minutes (`error: the push to origin/main did not finish within 10 minutes.`). After the upload, that is reported as a divergence.
8. Asks the marketplace index to rebuild, best effort.

PyPI goes first because a PyPI version can never be replaced or removed, while an unpushed tag costs nothing. If step 7 fails after step 6 succeeded, the run says the channels have diverged and prints the [`release:resume`](/cli/release/resume) command that finishes the job without bumping the version.

`--no-forge` and `--no-pypi` are confirmed out loud before anything happens. See [Declaring channels](/cli/release#declaring-channels).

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

- [`release:cli`](/cli/release/cli). Same pipeline for `splent_cli`
- [`release:resume`](/cli/release/resume). Finish an interrupted release
- [`feature:release`](/cli/feature/release). Feature release pipeline
- [`product:release`](/cli/product/release). Product release pipeline
