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
splent feature:release <feature_name> [<version> | --bump patch|minor|major]
                      [--dry-run] [--attach] [--skip-checks]
                      [--no-forge] [--no-pypi] [--allow-unfinished] [--wait]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | Feature to release (`splent_feature_auth` or `splent-io/splent_feature_auth`). See [Feature reference](#feature-reference). |
| `<version>` | Optional. Version to release (e.g. `v1.2.7`). If omitted, the semver wizard runs. |
| `--bump` | `patch`, `minor` or `major`. Bump the current version without the wizard, for scripts and CI. Not together with `<version>`. |
| `--dry-run` | Rehearse the release and change nothing. See [Dry run](#dry-run). |
| `--attach` | After release, attach the new version to the active product without asking. |
| `--skip-checks` | Bypass the [pre-release gate](/cli/release#pre-release-gate-lint--tests) (lint + tests), for emergencies only. It does **not** bypass the channel gate. |
| `--no-forge` | Publish to PyPI only. Nothing at all is pushed to the git forge for this version, so the commit and the tag stay on this machine and no cache snapshot is created. The forge is not needed for the local tag. If `origin` cannot be reached, the run warns `could not fetch the tags from origin, checking the local ones only.` and still creates the tag. `--no-github`, its old name, still works and says it was renamed. |
| `--no-pypi` | Publish to the git forge only. The feature will not exist on PyPI for this version, and a production build cannot install it. |
| `--allow-unfinished` | Release even though the previous version never finished publishing. The older version stays broken. |
| `--wait` | If this upload would create a **new** project on PyPI and the new-project budget is spent, wait for the window however long it takes instead of stopping. See [PyPI new-project limits](#pypi-new-project-limits). |

Releasing a feature needs **no account and no token** beyond your own forge and PyPI credentials. There is nothing to log in to, and the git tag is the publication.

The release [refuses to start](/cli/release#the-channel-gate) unless every channel it publishes to would accept it right now, so a version number is never burned on a credential that was going to fail.

### Feature reference
{: #feature-reference }

The namespace and the name are each a single path component, made of letters, digits, `_`, `-` and `.`. A reference containing a path, such as `../x` or an absolute path, is refused.

```
  error: '../x' is not a valid feature reference.
  Use namespace/name or name, for example splent-io/splent_feature_notes.
```

This applies to [`release:resume`](/cli/release/resume) as well.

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
  forge    ready, splent-io/splent_feature_auth accepts push, tag and release as drorganvidez
  pypi     ready, credentials accepted, splent_feature_auth exists so this is a new version

  Pre-release checks (lint + tests)
  checks   ruff (lint + format)...
  checks   lint OK
  checks   tests...
  checks   tests OK

  Re-checking the channels, right before publishing
  forge    ready, splent-io/splent_feature_auth accepts push, tag and release as drorganvidez
  pypi     ready, credentials accepted, splent_feature_auth exists so this is a new version

  version  1.2.7 written to pyproject.toml
  contract updating from source code...
  contract written to pyproject.toml
  compile  building frontend assets...
  compile  done
  commit   changes committed locally
  pypi     building package...
  pypi     uploading...
  pypi     upload complete
  push     origin/main updated
  tag      v1.2.7 created
  tag      v1.2.7 pushed to origin
  forge    release created https://git.splent.io/splent-io/splent_feature_auth/releases/tag/v1.2.7
  snapshot cloning splent_feature_auth@v1.2.7...
  snapshot /workspace/.splent_cache/features/splent_io/splent_feature_auth@v1.2.7 (read-only)

  index    marketplace index rebuild requested, so this version appears there within a couple of minutes.
  splent_io/splent_feature_auth v1.2.7 released.


  Attach splent_feature_auth@v1.2.7 to my_first_app? [Y/n]:
```

### With an explicit version, or a bump

```
splent feature:release splent_feature_auth v1.2.7
splent feature:release splent_feature_auth --bump patch
```

`--bump` reads the current version exactly as the wizard does and bumps it, without asking.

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
5. Updates `[project].version` to `<version>`. Only `[project].version` is written. Other version keys, such as the SPL model pin in `[tool.splent.spl_model]`, are left alone. A `pyproject.toml` with no version under `[project]` is refused before anything is written, with `error: no version under [project] in <path>, so there is nothing to bump.`
6. **Infers the feature contract** from source code (see below) and writes it to `[tool.splent.contract]`. Then **compiles the frontend assets** (see [The compile step](#the-compile-step)).
7. Stages and commits, locally. The commit includes every change of the working tree, the contract and a rebuilt bundle among them.
8. Cleans build artifacts, builds, and **uploads the package to PyPI**.
9. Pushes `main`, creates and pushes the Git tag, creates the release on the forge. These pushes and fetches never wait for a password or passphrase prompt, and they give up after 10 minutes (`error: the push to origin/main did not finish within 10 minutes.`). After the upload, that is reported as a divergence.
10. Creates a versioned snapshot in `.splent_cache` (read-only). See [The cache snapshot](#the-cache-snapshot).
11. Asks the marketplace index to rebuild (best effort; the release is already done).
12. Asks whether to attach the released version to the active product (defaults to yes). Use `--attach` to skip the prompt and attach automatically. With no terminal to ask in (CI, a pipe) it does not ask. It prints the command instead, `splent feature:attach <ref> <tag>`, and the run still exits 0. Attaching needs the tag on the forge, because `feature:attach` clones it from there. With `--no-forge` the attach step is skipped, and the command prints the `feature:attach` command to run once `splent release:resume <feature>` has pushed the tag. If the package does not publish to the forge at all (no `forge` in `[tool.splent.release] channels`), the step is skipped with `this package does not publish to the forge`. In both cases `--attach` is ignored with a warning.

PyPI is published before anything is pushed, because a PyPI version can never be replaced or removed while an unpushed tag costs nothing. If step 9 fails after step 8 succeeded, the run says the channels have diverged and prints the [`release:resume`](/cli/release/resume) command that finishes the job without bumping the version.

### The compile step
{: #the-compile-step }

The package ships `assets/dist` (`MANIFEST.in` includes it), so the bundles are built before the package is, right after the contract. The step runs [`feature:compile`](/cli/feature/compile) with the same CLI that runs the release, and webpack runs in the active product's web container, also when the release is started on the host.

A feature that keeps its bundles in git (`splent_feature_auth` tracks `assets/dist/auth.bundle.js` and its map) gets the bundle just built in its release commit, the same file the wheel ships. A feature that ignores `assets/dist` commits nothing more. The bundles are built in development mode, with source maps.

A compile that fails or cannot run never stops the release. The line says why, and the package ships the bundle the working tree already had.

```
  compile  skipped, No running container found for my_first_app (dev). Start it with splent product:up --dev
  compile  timed out (120s)
```

### The cache snapshot
{: #the-cache-snapshot }

The cache snapshot is a clone of the tag from the repository it was pushed to, `origin`. With `--no-forge` there is no tag on the remote and no snapshot is created. The command says so rather than failing, and the line gives the cause.

```
  snapshot SKIPPED, v1.2.7 is local only (--no-forge)
  snapshot SKIPPED, v1.2.7 is local only (this package does not publish to the forge)
```

If `.splent_cache/features/<namespace>/<feature>@<tag>` already exists, the release does not clone over it. A clone of that tag is reused. Anything else stops the run.

```
  error: <path> already exists and is not a clone of <tag>.
  It was left untouched. Move it aside or remove it, then run splent release:resume <feature>
```

A tag that is not a single path component is refused with `<feature>@<tag> is not a valid snapshot name inside <cache>`.

---

## Dry run

`--dry-run` rehearses the release. It goes through every step before the first irreversible one, then stops and prints what a real run would do and every reason it would be refused today. It needs no credentials, so anyone can run it.

```
splent feature:release splent-io/splent_feature_notes --dry-run --bump major
```

What it does, in the order a real release does it.

1. **Version**. From `<version>`, `--bump`, or the wizard (which needs a terminal; without one, pass one of the other two).
2. **Git**. Whether the feature is a git repository of its own, which `origin` it would push to, uncommitted changes the release commit would include, and a local tag that already exists for this version.
3. **[Channel gate](/cli/release#the-channel-gate)**. The same read-only calls the real gate makes. It finds out who the forge token belongs to and whether it can push to the repository, whether PyPI accepts the credentials and this project name, the [new-project budget](#pypi-new-project-limits), and whether the previous release ever finished. When a credential is missing it also says what can be found out without it, which is whether the repository exists on the forge, and whether the PyPI name is free or already taken by someone.
4. **[Pre-release gate](/cli/release#pre-release-gate-lint--tests)**. `ruff` and the feature's tests, both run even if the first fails. Skip with `--skip-checks`.
5. **Contract and package**. The version bump and the contract are written into a temporary copy of the feature and the package is built there. The wheel and sdist it lists are the files a real release would upload; their metadata is checked against the expected name and version, and `twine check` runs when twine is installed.
6. **The plan**. The version change, the commit, the PyPI project and files, the forge repository, the tag, the release, the snapshot and the attach.

```
  A real release would
  version  0.0.1 -> 1.0.0 in [project].version of pyproject.toml
  contract refreshed from the source in pyproject.toml
  commit   "chore: release splent-io/splent_feature_notes to v1.0.0", locally
  pypi     upload splent_feature_notes 1.0.0 to PyPI (splent_feature_notes-1.0.0-py3-none-any.whl, splent_feature_notes-1.0.0.tar.gz), permanent
  forge    push main to https://git.splent.io/splent-io/splent_feature_notes
  tag      create v1.0.0 and push it to origin
  release  create the release v1.0.0 on git.splent.io
  snapshot .splent_cache/features/splent_io/splent_feature_notes@v1.0.0 (read-only clone of the tag)
  attach   ask whether to pin splent_feature_notes@v1.0.0 in my_first_app/pyproject.toml

  Dry run. Nothing was changed: no file, no commit, no tag, nothing pushed or uploaded.
  A real release would be refused right now:
    - the feature is not a git repository
    - forge: SPLENT_FORGE_TOKEN is not set
    - pypi: PyPI credentials are not set
```

It does not need a selected product either. Without one, the plan leaves out the attach step. With the version wizard, an unfinished previous release is listed among the reasons a real run would be refused, as with `--bump`, instead of ending the rehearsal. A version that is not MAJOR.MINOR.PATCH is listed there too.

It exits 0 when a real release would go through (`Ready. The same command without --dry-run would release v1.0.0.`) and 1 otherwise. Nothing in the feature directory, its git repository, the product or any remote changes. Git is only read (with `--no-optional-locks`, so not even its index is refreshed), and ruff, pytest and Python are told not to leave caches or bytecode behind.

---

## A PyPI name of your own

The PyPI project is `[project].name` in the feature's `pyproject.toml`, which is normally the directory name. Releasing your own version of a feature whose name is already taken on PyPI, or one that should be published under your name, only needs a different `[project].name`, for instance `splent-feature-notes-alice`. Nothing else changes. The import package stays `splent_io.splent_feature_notes`, and products keep referring to the feature as `splent_feature_notes`.

The release uploads under that name and the release page on the forge shows it in its install line. When the version is attached, [`feature:attach`](/cli/feature/attach) records the name in the product's `[tool.splent.distributions]`, which is where [`feature:pip-install`](/cli/feature/pip-install) and `product:build` look when they install the feature in a production image.

The forge repository is whatever `origin` points at, so it can live in your own namespace; the release pushes there and the snapshot is cloned from there.

---

## Automatic contract inference

Right after the new version is written to `pyproject.toml`, and before the release commit (steps 5 to 7 above), `feature:release` delegates to [`feature:contract --write`](/cli/feature/contract) to scan the feature's source code and rewrite `[tool.splent.contract]` in `pyproject.toml`. Both commands use the same `update_contract()` function, ensuring consistent inference whether done during development or at release time.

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
env_vars = ["MAIL_HOST", "SECRET_KEY"]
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
| `provides.blueprints` | `__init__.py` | Variables assigned a `BaseBlueprint(...)`, `Blueprint(...)` or `create_blueprint(...)` call |
| `provides.models` | `models.py` | `class <Name>(db.Model)` definitions |
| `provides.commands` | `commands.py` | `@click.command("name")` decorators in `commands.py` |
| `provides.hooks` | `hooks.py` | `register_template_hook("slot", func)` slot names |
| `provides.services` | `services.py`, `__init__.py` | `class <Name>(BaseService)` definitions, plus every name registered with `register_service(app, "<Name>", ...)` |
| `provides.docker` | `docker/` | `docker-compose*.yml` / `docker-compose*.yaml` files in the feature's `docker/` directory |
| `provides.signals` | `signals.py` | `define_signal()` calls in `signals.py` |
| `provides.translations` | `translations/` | Locale directories in `translations/` |
| `requires.features` | all `.py` files, `models.py` | Imports of other `splent_feature_*` packages and `service_proxy("<Service>")` calls, resolved to the feature that registers the service (comments and docstrings are ignored); `ForeignKey("<table>.<column>")` targets, resolved to the feature that owns the table and read from `models.py` as written, comments included |
| `requires.features_optional` | all `.py` files | `service_proxy("<Service>")` calls inside a `try:` block, resolved the same way (a soft dependency) |
| `requires.env_vars` | all `.py` files | `os.getenv(...)`, `os.environ.get(...)` and `os.environ[...]` calls, also across several lines (comments and docstrings are ignored) |
| `requires.signals` | `signals.py` | `connect_signal()` calls in `signals.py` |

A `service_proxy` or `ForeignKey` target becomes a dependency only when exactly one feature in reach (workspace root or `.splent_cache`) provides that service or table. A name two features provide is dropped rather than guessed.

"All `.py` files" means the feature's own code. Files under a `tests/` directory are left out, so a test that imports another feature only to build its scenario never ends up in the released contract. A real dependency no import shows, such as auth for a feature that only uses `role_required`, goes in `requires.features_manual`.

Preserved across releases are `description`, `category`, `tags`, `env`, `requires.features_manual` and `provides.routes_manual`, and any section a maintainer wrote below the contract (such as `[tool.splent.config]`). Everything else is regenerated from source. Preserved values may contain any character, quotes and backslashes included, and are written back escaped.

If `pyproject.toml` is not valid TOML the contract is not rewritten and the command stops.

```
<path> is not valid TOML (<error>), so the contract was not rewritten. Fix the file and run the command again.
```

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
stops the release **before anything is changed** and says when to come back.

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
| `SPLENT_APP` | Active product. Required for every real release, not for `--dry-run`. |
| `TWINE_USERNAME` / `PYPI_USERNAME` | PyPI authentication |
| `TWINE_PASSWORD` / `PYPI_PASSWORD` | PyPI authentication |
| `SPLENT_FORGE_TOKEN` | Required for pushing, tagging and creating the release on the forge (the channel gate refuses the forge channel without it). `GITHUB_TOKEN` is read as a fallback |

A real release with no product selected stops before anything else.

```
  No product selected. Run: splent product:select <name>
```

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
- Passing an explicit `<version>`, or `--bump`, skips the wizard entirely, useful in CI or when you know exactly what to release.
- Before the PyPI build, `dist/`, `build/`, `*.egg-info`, `.pytest_cache`, `__pycache__` and stray `.pyc` files are removed, so nothing from a previous build ends up in the uploaded package.

---

## See also

- [`feature:contract`](/cli/feature/contract). Infer or update the contract independently (same logic used here)
- [`feature:attach`](/cli/feature/attach). Pin a released version to a product
- [`product:validate`](/cli/product/validate). Compare feature contracts before releasing
- [`feature:status`](/cli/feature/status). Verify state after attaching
- [`export:puml`](/cli/export/puml). Generate diagrams from contracts
- [Feature contract](/foundations/sources-of-truth/pyproject#in-a-feature). Contract format reference
