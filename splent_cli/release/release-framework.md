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
splent release:framework <version>
```

### Examples

```
splent release:framework v1.2.1
```

---

## Description

Full release pipeline for the `splent_framework` package:

1. Bumps the version in `splent_framework/pyproject.toml`.
2. Commits and pushes changes to `main` (with confirmation prompt if there are local changes).
3. Creates and pushes a Git tag (`v<version>`).
4. Creates a GitHub Release with a formatted description.
5. Builds the package (`python -m build`).
6. Uploads to PyPI via `twine`.

---

## Requirements

| Variable | Description |
|----------|-------------|
| `GITHUB_TOKEN` | Optional. Required for automatic GitHub Release creation. |
| `TWINE_USERNAME` | PyPI username (usually `__token__`). |
| `TWINE_PASSWORD` | PyPI API token. |

Verify credentials before releasing:

```
splent check:github
splent check:pypi
```
