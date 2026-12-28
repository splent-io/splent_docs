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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`release:framework` publishes a new version of `splent_framework` to the git forge and PyPI, through the [release pipeline](/cli/release#the-pipeline). It works like [`release:cli`](/cli/release/cli), on `splent_framework/`.

```bash
splent release:framework 1.30.1
```

Without a version it opens the bump wizard. [Release](/cli/release) shows a whole run.

After the release, every running container that installs `splent_framework` editable from `/workspace/splent_framework` installs it again. A container that cannot be refreshed is named with the command to run by hand.

---

## Reference

| Option | Description |
|--------|-------------|
| `VERSION` | MAJOR.MINOR.PATCH, with or without a leading `v`. Omit it for the wizard, pass it in CI |
| `--skip-checks` | Skip [lint and tests](/cli/release#pre-release-gate-lint--tests), `ruff` and `pytest tests` in `splent_framework/`. For emergencies only |
| `--no-forge` | Publish to PyPI only. Nothing goes to the forge for this version. Asks to confirm (see [Declaring channels](/cli/release#declaring-channels)) |
| `--no-pypi` | Publish to the forge only. The version will not exist on PyPI. Asks to confirm |
| `--allow-unfinished` | Release even though the previous version never finished publishing |
| `--wait` | Wait for PyPI's [new-project limit](/cli/release#pypi-new-project-limits) however long it takes |

A step that fails after the upload is a [divergence](/cli/release#divergence).

---

## Requirements

- `SPLENT_FORGE_TOKEN`, unless `--no-forge`. Check it with `splent check:forge`.
- `TWINE_USERNAME` and `TWINE_PASSWORD`, unless `--no-pypi`. Check them with `splent check:pypi`.
- A `splent_framework/` checkout with an `origin` remote.
