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

When `<version>` is omitted, the interactive semver wizard runs: it fetches the latest tag from GitHub and offers patch, minor, or major bump options.

`--skip-checks` bypasses the [pre-release gate](/cli/release#pre-release-gate-lint--tests) (lint + tests) — emergencies only.

### Examples

Interactive (recommended):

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

  version  1.3.1 written to pyproject.toml
  commit   changes committed and pushed
  tag      v1.3.1 created
  tag      v1.3.1 pushed to origin
  github   release created: https://github.com/...
  pypi     building package...
  pypi     uploading...
  pypi     upload complete

  splent_cli v1.3.1 released.
```

Explicit version (CI / automation):

```bash
splent release:cli v1.3.1
```

---

## Pipeline

1. Validates environment credentials.
2. **[Pre-release gate](/cli/release#pre-release-gate-lint--tests)** — `ruff` lint + `pytest tests/` for `splent_cli`. Aborts with no changes if either fails. Skip with `--skip-checks`.
3. Bumps the version in `splent_cli/pyproject.toml`.
3. Stages, commits, and pushes all pending changes to `main`.
4. Creates and pushes a Git tag (`v<version>`).
5. Creates a GitHub Release.
6. Cleans build artifacts (`__pycache__`, `dist/`, `build/`, `*.egg-info`).
7. Builds the package (`python -m build`).
8. Uploads to PyPI via `twine`.

{: .note }
> All pending changes in the `splent_cli/` directory are included in the release commit. This is intentional — the release captures the current state of the codebase.

---

## Requirements

| Variable | Description |
|----------|-------------|
| `GITHUB_TOKEN` | Optional. Required for GitHub Release creation and for the semver wizard to fetch tags without rate limits. |
| `TWINE_USERNAME` / `PYPI_USERNAME` | PyPI authentication (usually `__token__`). |
| `TWINE_PASSWORD` / `PYPI_PASSWORD` | PyPI API token. |

Verify credentials before releasing:

```bash
splent check:github
splent check:pypi
```

---

## See also

- [`release:framework`](/cli/release/framework) — same pipeline for `splent_framework`
- [`feature:release`](/cli/feature/release) — feature release pipeline (includes contract inference and cache snapshot)
- [`product:release`](/cli/product/release) — product release pipeline (includes Docker Hub)
