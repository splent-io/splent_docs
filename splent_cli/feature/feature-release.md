---
layout: default
title: feature:release
parent: Feature Release
grand_parent: SPLENT CLI
permalink: /cli/feature/release
nav_order: 1
---

# feature:release
{: .no_toc }

Release a feature. Auto-infer its contract, bump version, tag, publish to the git forge and PyPI, and create a versioned cache snapshot.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent feature:release <feature_name> [<version>] [--attach] [--skip-checks]
                      [--no-github] [--no-pypi] [--allow-unfinished] [--wait]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | Feature to release (`splent_feature_auth` or `splent-io/splent_feature_auth`). |
| `<version>` | Optional. Version to release (e.g. `v1.2.7`). If omitted, the semver wizard runs. |
| `--attach` | After release, attach the new version to the active product. |
| `--skip-checks` | Bypass the [pre-release gate](/cli/release#pre-release-gate-lint--tests) (lint + tests), for emergencies only. It does **not** bypass the channel gate. |
| `--no-github` | Publish to PyPI only. Nothing at all is pushed to the git forge for this version, so the commit and the tag stay on this machine and no cache snapshot is created. |
| `--no-pypi` | Publish to the git forge only. The feature will not exist on PyPI for this version, and a production build cannot install it. |
| `--allow-unfinished` | Release even though the previous version never finished publishing. The older version stays broken. |
| `--wait` | If this upload would create a **new** project on PyPI and the new-project budget is spent, wait for the window however long it takes instead of stopping. See [PyPI new-project limits](#pypi-new-project-limits). |

Releasing a feature needs **no account and no token** beyond your own forge and PyPI credentials. There is nothing to log in to, and the git tag is the publication.

The release [refuses to start](/cli/release#the-channel-gate) unless every channel it publishes to would accept it right now, so a version number is never burned on a credential that was going to fail.

---

## Examples

### With the semver wizard (recommended)

Omit the version and the wizard reads the current version (the highest of the tags on the forge, the tags of the local clone and the version in `pyproject.toml`), shows the three semver options, and asks you to choose.

```
splent feature:release splent_feature_auth
```

```
  Reading the current version...
  Current version: v1.2.6

  Bump type:
    [1] patch  v1.2.7   bug fixes, no new features
    [2] minor  v1.3.0   new features, backward compatible
    [3] major  v2.0.0   breaking changes
    [4] cancel

  Choice: 1

  Will release as v1.2.7
  Proceed? [y/N]: y

  Releasing splent_io/splent_feature_auth v1.2.7

  Release gate (channels)
  github   ready, splent-io/splent_feature_auth accepts push, tag and release as drorganvidez
  pypi     ready, credentials accepted, splent_feature_auth exists so this is a new version

  Pre-release checks (lint + tests)
  checks   ruff (lint + format)...
  checks   lint OK
  checks   tests...
  checks   tests OK

  Re-checking the channels, right before publishing
  github   ready, splent-io/splent_feature_auth accepts push, tag and release as drorganvidez
  pypi     ready, credentials accepted, splent_feature_auth exists so this is a new version

  version  1.2.7 written to pyproject.toml
  contract updating from source code...
  contract written to pyproject.toml
  commit   changes committed locally
  pypi     building package...
  pypi     upload complete
  push     origin/main updated
  tag      v1.2.7 created
  tag      v1.2.7 pushed to origin
  github   release created https://git.splent.io/splent-io/splent_feature_auth/releases/tag/v1.2.7
  compile  building frontend assets...
  compile  done
  snapshot cloning splent_feature_auth@v1.2.7...
  snapshot /workspace/.splent_cache/features/splent_io/splent_feature_auth@v1.2.7 (read-only)

  splent_io/splent_feature_auth v1.2.7 released.

  Attach splent_feature_auth@v1.2.7 to my_first_app? [Y/n]:
```

### With an explicit version

```
splent feature:release splent_feature_auth v1.2.7
```

### Release and attach to the active product

```
splent feature:release splent_feature_auth --attach
```

---

## Description

Performs a full release pipeline.

1. Validates environment credentials.
2. **[Channel gate](/cli/release#the-channel-gate)**, pass one. Proves every enabled channel would accept this exact version, before anything is spent on tests. When the upload would create a new PyPI project, the [new-project budget](#pypi-new-project-limits) is checked here too.
3. **[Pre-release gate](/cli/release#pre-release-gate-lint--tests)**. Runs `ruff` lint + [`feature:test`](/cli/feature/test) on the feature. Aborts with no changes if either fails. Skip with `--skip-checks`.
4. **Channel gate**, pass two, and the new-project budget again. The binding one, so the verdict acted on is seconds old rather than minutes.
5. Updates `[project].version` to `<version>`.
6. **Infers the feature contract** from source code (see below) and writes it to `[tool.splent.contract]`.
7. Stages and commits, locally.
8. Cleans build artifacts, builds, and **uploads the package to PyPI**.
9. Pushes `main`, creates and pushes the Git tag, creates the release on the forge.
10. Compiles frontend assets (delegates to `feature:compile`) and creates a versioned snapshot in `.splent_cache` (read-only).
11. Asks the marketplace index to rebuild (best effort; the release is already done).
12. Asks whether to attach the released version to the active product (defaults to yes). Use `--attach` to skip the prompt and attach automatically.

PyPI is published before anything is pushed, because a PyPI version can never be replaced or removed while an unpushed tag costs nothing. If step 9 fails after step 8 succeeded, the run says the channels have diverged and prints the [`release:resume`](/cli/release/resume) command that finishes the job without bumping the version.

The cache snapshot is a clone of the tag from the forge, so with `--no-github` there is no tag on the remote and no snapshot is created. The command says so rather than failing.

---

## Automatic contract inference

Before any versioning step, `feature:release` delegates to [`feature:contract --write`](/cli/feature/contract) to scan the feature's source code and rewrite `[tool.splent.contract]` in `pyproject.toml`. Both commands use the same `update_contract()` function, ensuring consistent inference whether done during development or at release time.

```toml
# ── Feature Contract (auto-generated) ────────────────────────────────────────
[tool.splent.contract]
description = "Authentication feature"   # ← preserved if already set
archetype = "full"

[tool.splent.contract.provides]
routes     = ["/auth/login", "/auth/logout", "/auth/register"]
blueprints = ["auth_bp"]
models     = ["User"]
commands   = []
hooks      = ["layout.anonymous_sidebar", "layout.authenticated_sidebar"]
services   = ["AuthService"]
signals    = ["user_logged_in", "user_registered"]
translations = ["en", "es"]
docker     = []

[tool.splent.contract.requires]
features = []
env_vars = ["MAIL_SERVER", "SECRET_KEY"]
signals  = ["profile_updated"]

[tool.splent.contract.extensible]
services  = ["AuthService"]
templates = []
models    = ["User"]
hooks     = []
routes    = false
```

**What is scanned**.

| Field | Source file | What is detected |
|-------|-------------|-----------------|
| `provides.routes` | `routes.py` | `@<bp>.route(...)` decorator paths |
| `provides.blueprints` | `__init__.py` | `BaseBlueprint` / `Blueprint` variable names |
| `provides.models` | `models.py` | `class <Name>(db.Model)` definitions |
| `provides.commands` | `commands.py` | `@click.command("name")` decorators in `commands.py` |
| `provides.hooks` | `hooks.py` | `register_template_hook("slot", func)` slot names |
| `provides.services` | `services.py` | `class <Name>(BaseService)` definitions |
| `provides.docker` | feature root | `docker-compose*.yml` / `docker-compose*.yaml` files |
| `provides.signals` | `signals.py` | `define_signal()` calls in `signals.py` |
| `provides.translations` | `translations/` | Locale directories in `translations/` |
| `requires.features` | all `.py` files | Imports of other `splent_feature_*` packages |
| `requires.env_vars` | all `.py` files | `os.getenv(...)` and `os.environ[...]` calls |
| `requires.signals` | `signals.py` | `connect_signal()` calls in `signals.py` |

Preserved across releases: `description`, `category`, `tags`, `env`, `requires.features_manual` and `provides.routes_manual`, and any section a maintainer wrote below the contract (such as `[tool.splent.config]`). Everything else is regenerated from source.

{: .important }
Run `splent feature:release` after every meaningful change to keep the contract accurate. Other products and `product:validate` rely on this data.

---

## PyPI new-project limits

A feature's **first** release creates its project on PyPI, and PyPI rate
limits project creation separately from uploads (20 new projects per hour per
account). No probe can see that limit in advance, so the channel gate reports
a new project as *ready but unproven* and the pipeline paces creations from a
local ledger at `<WORKING_DIR>/.splent/pypi_creations.json`, stopping two
short of PyPI's limit.

When the budget is spent the release waits with a countdown if the window
reopens within 65 minutes, which always covers the hourly limit. A longer wait
(the per-day limit of a PyPI organization, see `SPLENT_PYPI_ORGANIZATION`)
stops the release **before anything is changed** and says when to come back:

```
  pypi     splent_feature_tags would be a NEW project on PyPI, and 8 new projects were created in the PyPI organization splent-io in the last day, and SPLENT stops at 8 (PyPI allows 10 per day).
  error: PyPI would refuse creating splent_feature_tags now (HTTP 429, too many new projects).
  New projects are allowed again at 2026-09-30 17:42:10 UTC, in 6 h 12 min.
  Nothing was changed. No version bump, no commit, no tag, no release. Run the same release command again after that time.
  Retrying earlier only earns another refusal. Pass --wait to wait here instead.
```

`--wait` waits however long it takes. A new version of a project that already
exists on PyPI never waits. If PyPI still refuses the creation at upload time
(projects created elsewhere are invisible to the ledger), the upload is retried
once, after the wait PyPI announces, under the same rules. See [PyPI new-project limits](/cli/release#pypi-new-project-limits)
for the exact limits, the ledger and the environment variables that tune them.

---

## Requirements

Environment variables.

| Variable | Purpose |
|----------|---------|
| `SPLENT_APP` | Active product (required for `--attach`) |
| `TWINE_USERNAME` / `PYPI_USERNAME` | PyPI authentication |
| `TWINE_PASSWORD` / `PYPI_PASSWORD` | PyPI authentication |
| `SPLENT_FORGE_TOKEN` | Required for pushing, tagging and creating the release on the forge (the channel gate refuses the forge channel without it). `GITHUB_TOKEN` is read as a fallback |

---

## Result

After a successful release.

- The feature contract in `pyproject.toml` is up to date.
- A Git tag is pushed.
- A release is created on the forge.
- The package is published to PyPI.
- A versioned snapshot exists at this path.

```
<workspace>/.splent_cache/features/<namespace>/<feature_name>@<version>/
```

If `--attach` is used, the feature version is also linked to the active product and recorded in `splent.manifest.json` with state `declared`.

---

## Notes

- The feature must be in editable (non-versioned) state at workspace root. Use `feature:unlock` first to convert a versioned snapshot.
- The semver wizard takes the highest version among the forge's tags, the local clone's tags and `pyproject.toml`. If none of them knows a version, it starts from `v0.0.0` and suggests `v0.0.1` / `v0.1.0` / `v1.0.0`. If the forge cannot be asked and nothing local knows a version either, it refuses rather than guess.
- The wizard offers patch, minor, major, and cancel. Choosing cancel aborts immediately. The wizard also ends with a `Proceed?` confirmation before doing anything irreversible.
- Passing an explicit `<version>` skips the wizard entirely, useful in CI or when you know exactly what to release.
- Build artifacts (`__pycache__`, `dist/`, `build/`) are cleaned automatically before the PyPI build to prevent stale files or permission issues from causing build failures.

---

## See also

- [`feature:contract`](/cli/feature/contract). Infer or update the contract independently (same logic used here)
- [`feature:attach`](/cli/feature/attach). Pin a released version to a product
- [`product:validate`](/cli/product/validate). Compare feature contracts before releasing
- [`feature:status`](/cli/feature/status). Verify state after attaching
- [`export:puml`](/cli/export/puml). Generate diagrams from contracts
- [Feature contract](/foundations/sources-of-truth/pyproject#in-a-feature). Contract format reference
