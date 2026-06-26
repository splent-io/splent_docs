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

Release a new version of `splent_framework` to GitHub and PyPI.

---

## Usage

```
splent release:framework [<version>] [--skip-checks]
```

When `<version>` is omitted, the interactive semver wizard runs: it fetches the latest tag from GitHub and offers patch, minor, or major bump options.

`--skip-checks` bypasses the [pre-release gate](/cli/release#pre-release-gate-lint--tests) (lint + tests) — emergencies only.

### Examples

Interactive (recommended):

```bash
splent release:framework
```

Explicit version (CI / automation):

```bash
splent release:framework v1.4.1
```

---

## Pipeline

1. Validates environment credentials.
2. **[Pre-release gate](/cli/release#pre-release-gate-lint--tests)** — `ruff` lint + `pytest tests/` for `splent_framework`. Aborts with no changes if either fails. Skip with `--skip-checks`.
3. Bumps the version in `splent_framework/pyproject.toml`.
3. Stages, commits, and pushes all pending changes to `main`.
4. Creates and pushes a Git tag (`v<version>`).
5. Creates a GitHub Release.
6. Cleans build artifacts (`__pycache__`, `dist/`, `build/`, `*.egg-info`).
7. Builds the package (`python -m build`).
8. Uploads to PyPI via `twine`.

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

- [`release:cli`](/cli/release/cli) — same pipeline for `splent_cli`
- [`feature:release`](/cli/feature/release) — feature release pipeline
- [`product:release`](/cli/product/release) — product release pipeline
