---
layout: default
title: Release
parent: SPLENT CLI
has_children: true
permalink: /cli/release
nav_order: 16
---

# Release
{: .no_toc }

Commands for releasing SPLENT packages to the git forge and PyPI.

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## The commands

| Command | Releases |
|---------|----------|
| [`release:cli`](/cli/release/cli) | `splent_cli` |
| [`release:framework`](/cli/release/framework) | `splent_framework` |
| [`feature:release`](/cli/feature/release) | One feature |
| [`product:release`](/cli/product/release) | One product, Docker image included |
| [`release:resume`](/cli/release/resume) | Nothing new. Finishes an interrupted release |

The first four share the same pipeline from `services/release.py`. Each
adds its own specifics, contract inference for features, Docker for
products.

When invoked without an explicit version they run an interactive **semver
wizard** that reads the current version (the highest of the forge's tags,
the local tags and `pyproject.toml`) and offers patch, minor, major, or
cancel.

The forge is [git.splent.io](https://git.splent.io) unless
`SPLENT_FORGE_HOST` says otherwise (`github.com` included). Its channel is
called `forge` (`--no-forge`, `channels = ["forge"]`) whichever forge that
is. It was called `github` while the features lived on GitHub, and the old
names still work. `channels = ["github"]` is read as the forge, and
`--no-github` is a hidden alias of `--no-forge` that says it was renamed.

[`feature:release --dry-run`](/cli/feature/release#dry-run) rehearses a
feature release without changing anything.

Publishing a feature needs no account and no token beyond your own forge
and PyPI credentials. There is nothing to log in to, and the tag is the
publication. [`splent login`](/cli/marketplace/login) is only for
[`spl:publish`](/cli/spl/publish), which is a different thing.

---

## The pipeline

The order below is the pipeline, and the position of the PyPI upload is
deliberate.

1. Validate the environment, meaning the credentials the enabled channels
   need are present.
2. **Channel gate, pass one.** Cheap and early, so a bad token or an
   already published version costs seconds instead of a full test run.
   When the upload would create a **new** PyPI project, the
   [new-project budget](#pypi-new-project-limits) is checked here too, so
   a release that has to stop does so before the test run.
3. Lint and tests.
4. **Channel gate, pass two.** The binding one, so the verdict acted on is
   seconds old rather than minutes. The new-project budget is checked
   again, and if the release had to wait for it the gate runs once more.

Everything below this line changes something.

5. Update the version in `pyproject.toml`, local and revertible. Only
   `[project].version` is written.
6. Optional pre-commit hook, for instance regenerating the contract.
7. Commit, still local.
8. **Build and upload to PyPI.**
9. Push the branch, push the tag, create the release on the forge.
10. Optional post hook, the feature snapshot or the Docker image.

A PyPI version can never be replaced or removed. A tag that was never
pushed costs nothing. Uploading first means a PyPI refusal, including the
rate limit on creating a new project, leaves nothing published anywhere
and no divergence to repair. The reverse order is what put thirteen
features tagged on the forge with nothing on PyPI.

If a step after the upload fails, the run exits non zero, calls the result
a divergence in those words, and prints the
[`release:resume`](/cli/release/resume) command that finishes the job
without bumping the version.

```
  error: <name> v<x.y.z> is already on PyPI and origin/main, and a later step failed.
  The channels have DIVERGED for this version. Finish it, without bumping the version, with
    splent release:resume <target> [flags]
```

This covers every step after the first publication. That is the push of
`main`, the tag, the release on the forge, the feature snapshot and the
Docker image. With `--no-pypi` the first publication is the push of
`main`, so a failed push of `main` publishes nothing and is not a
divergence. The `release:resume` command printed carries the same
`--no-pypi`, `--no-forge` or `--no-docker` as the run, each once, for
example `splent release:resume splent_feature_team --no-pypi`.

### The version bump

Step 5 writes only `[project].version`. Other version keys, such as the
SPL model pin in `[tool.splent.spl_model]`, are left alone. A
`pyproject.toml` with no version under `[project]` is refused before
anything is written.

```
  error: no version under [project] in <path>, so there is nothing to bump.
  Add a line such as version = "0.1.0" to the [project] table and retry. Nothing was changed.
```

### Pushes and fetches

The pushes and fetches of step 9 never wait for a password or passphrase
prompt. They give up after 10 minutes.

```
  error: the push to origin/main did not finish within 10 minutes.
```

After the upload, such a timeout is reported as a divergence, like any
other failure of those steps.

---

## The channel gate
{: #the-channel-gate }

A release refuses to start unless every channel it publishes to would
accept it **right now**. Before the first mutation, for this exact
repository, package version and image, the gate answers one question.

> Will the forge accept a push, a tag and a release, will PyPI accept this
> upload, and will every registry the product image goes to accept it?

Every answer is one of three things and never anything else.

| Verdict | Meaning |
|---------|---------|
| ready | Verified, go ahead |
| blocked | A refusal, with the channel named and the cause separated into credentials versus rate limit |
| skipped | You deliberately took this channel out of the release, and the pipeline publishes **nothing** there |

**Doubt counts as blocked.** A false green costs a permanent divergence, a
false red costs waiting. A 429 is never reported as a credential problem
and a 401 is never reported as a rate limit, because waiting will not fix
a token and a new token will not fix a window.

What the gate refuses on.

- No forge token (`SPLENT_FORGE_TOKEN`, or `GITHUB_TOKEN` as a fallback), a
  token that cannot push to the repository, or an archived repository. An
  exhausted API budget for the token is reported as a rate limit.
- A VERSION that is not MAJOR.MINOR.PATCH, for example `1.11`, `v2`,
  `latest` or `1.2.3rc1`. It is refused before anything else runs, with
  exactly these two lines.

  ```
    error: '<version>' is not a release version. Use MAJOR.MINOR.PATCH, for example 1.4.0 or v1.4.0.
    Nothing was changed.
  ```

  Pre-release suffixes are not accepted. [`feature:release
  --dry-run`](/cli/feature/release#dry-run) lists the same refusal under
  `A real release would be refused right now`.
- A version **lower** than the newest tag already on the repo. A tag
  cannot be taken back, so a version that goes backwards is permanent. A
  version that cannot be compared with that tag is refused as well.
- A tag that already exists. That version was released before, so the
  answer is `release:resume`, not a new number.
- PyPI credentials missing, rejected, or scoped to another project, or
  PyPI answering 429.
- A version already on PyPI, which PyPI never accepts twice.
- For a product, an [image registry](/cli/product/release#image-registries)
  the image must go to whose credentials are missing or rejected, or that
  cannot be reached. A mirror that is not ready is named in a hint and
  left out of the release instead.
- **A previous release that never finished.** Bumping past it burns a
  version number and leaves the old one broken, so it is a refusal unless
  you pass `--allow-unfinished`. A version released with `--no-pypi` is
  not unfinished. Its release on the forge says it is not published on
  PyPI on purpose, and the gate reads that back. A version with no
  release on the forge at all still counts as unfinished. The refusal
  ends with two hints. The first tells you to re-run with
  `--allow-unfinished` if that version is never going to be finished. The
  wizard's version of it reads `If that version is never going to be
  finished, re-run with the new version given explicitly and
  --allow-unfinished.` The second reads `A package that never publishes
  to one of the channels declares it once in [tool.splent.release]
  channels in its pyproject.toml.` See [Declaring
  channels](#declaring-channels).

The PyPI probe names the project and version, so the upload form is
validated for them and a project scoped token that is not scoped to this
project is caught in advance. It posts an upload with no file, so it
publishes nothing. That same missing file is why no probe can see the
limit on **creating** a project. PyPI refuses a fileless upload before it
ever looks the project up. So when the upload would create the project the
gate does not claim more than it knows. The line reads

```
  pypi     ready, credentials accepted, <package> does not exist yet so this upload would create the project
           Project creation is rate limited separately and was not verified for this name. PyPI only meters it once a file is uploaded.
           Local ledger: 3 of 18 new projects used this hour.
```

and the verdict counts as *unproven*. The creation itself is paced from a
local ledger, see [PyPI new-project limits](#pypi-new-project-limits).
Because PyPI goes first, an unproven verdict is safe, and the pipeline says
so before the first mutation.

Nothing is mutated when the gate refuses. No version bump, no commit, no
tag, no release, and the command says so.

---

## Declaring channels

A package that never goes to PyPI, a private feature for instance,
declares it once in its own `pyproject.toml`.

```toml
[tool.splent.release]
channels = ["forge"]
```

Silence means the default, the forge and PyPI. `"github"`, the channel's old name, is read as `"forge"`. Anything present but unusable,
a misspelled key or an unknown channel name, is an **error** rather than a
fallback. Publishing to more channels than the author asked for is the
unrecoverable direction.

A product has two more keys in the same table, read by `product:release`
and `release:resume`. `registries` and `mirrors` say where its image goes,
the forge's container registry when the product says nothing. See
[Image registries](/cli/product/release#image-registries).

Every release command also takes `--no-forge` and `--no-pypi` for a
single run (`--no-forge` turns the forge channel off, whichever forge
it is). Those are a different thing from a declaration, since they
create an asymmetry nobody can see from the repository, so they are
confirmed out loud before anything happens and refused when there is
nobody to ask.

---

## PyPI new-project limits
{: #pypi-new-project-limits }

Uploading a new version of a project that already exists on PyPI is not
limited here. **Creating** a project is. Releasing a batch of features
that were never on PyPI used to run into it on the 21st, and hammering the
endpoint after that only kept the window full.

### What PyPI enforces

Read from the warehouse source (PyPI's server), checked 2026-09-29.

| Limit | Default |
|-------|---------|
| New projects per user | 20 per hour |
| New projects per IP | 40 per hour |
| New projects per organization | 10 per day |

- It is a **moving window**. Each creation leaves the window exactly one
  window after it happened.
- A **rejected** attempt is not counted, so waiting is always enough, and
  retrying early costs nothing but another refusal.
- The refusal is HTTP 429 with the message `Too many new projects created`.
- An upload through twine carries no organization, so it is metered per
  user and per IP. The organization limit applies to projects created
  inside a PyPI organization.
- PyPI only consults the limiter once the upload carries a file, which is
  why no probe can see it in advance.

### What SPLENT does about it

SPLENT keeps a **margin of 2** below PyPI's numbers, because it only knows
what this machine created, not a project made from the web UI or another
machine in the same hour. By default that is **18 new projects per hour**
and, when an organization is configured, **8 per day** in it. The per IP
limit is never the binding one for a single machine and is not tracked.

Every successful creation is written to a ledger.

```
<WORKING_DIR>/.splent/pypi_creations.json     (~/.splent/ outside a workspace)
```

It lives next to the [credential store](/cli/marketplace/login) for the
same reason. The container home is recreated on every rebuild, the
workspace is not. Entries older than a day are dropped, and an unreadable
file is reported and treated as empty. A real 429 is recorded in it too,
so the next release knows PyPI said no until a given time.

When a release would create a new project, the pipeline asks the ledger
at gate pass one and again at pass two, both before anything is changed.

- There is room. One line and the release goes on.

  ```
    pypi     <package> is a new project, 3 of 18 creations used this hour (ledger /workspace/.splent/pypi_creations.json)
  ```

- The wait is **65 minutes or less** (one full window is the longest the
  per user limit can ask for). The release waits on its own, with a
  countdown, rewritten every second on a terminal and printed once a
  minute in a log.

  ```
    pypi     <package> would be a NEW project on PyPI, and <reason>.
    pypi     waiting for PyPI's new-project window, until 2026-09-30 14:05:12 UTC
    pypi     12 min 30 s left
    pypi     window open, continuing
  ```

- The wait is longer (the per organization day). The release **stops**,
  exits non zero and says when to come back. Nothing was changed, no
  version bump, no commit, no tag, no release.

  ```
    error: PyPI would refuse creating <package> now (HTTP 429, too many new projects).
    New projects are allowed again at <time>, in <duration>.
    Nothing was changed. No version bump, no commit, no tag, no release. Run the same release command again after that time.
    Retrying earlier only earns another refusal. Pass --wait to wait here instead.
  ```

  With **`--wait`** the release waits however long it takes instead.
  Interrupting the countdown with Ctrl+C stops with the same advice.

If PyPI still answers `Too many new projects created` during the upload
(a creation the ledger could not see), the pipeline takes the wait from
PyPI's `RateLimit` header, or from the ledger, or one full hour when
neither says anything, waits it out **once** under the same rules, and
uploads again **once**. If that is refused too, it stops, says it is a
rate limit and not a credential problem, and prints the
[`release:resume`](/cli/release/resume) command. In the release pipeline
nothing has been pushed at that point, so the channels have not diverged.

`release:resume` applies the same budget before it builds anything, when
the version it finishes would create the project.

### Settings

| Variable | Default | Effect |
|----------|---------|--------|
| `SPLENT_PYPI_CREATE_PER_HOUR` | `20` | PyPI's per user hourly limit. SPLENT stops 2 below it |
| `SPLENT_PYPI_CREATE_PER_DAY_ORG` | `10` | PyPI's per organization daily limit. SPLENT stops 2 below it |
| `SPLENT_PYPI_ORGANIZATION` | unset | The PyPI organization new projects are created in. Enables the daily limit |
| `SPLENT_PYPI_LEDGER` | see above | Path of the ledger file |

Set the limits only if PyPI changes them. They describe PyPI, not a
preference.

---

## Pre-release gate (lint + tests)

Before any irreversible step, every release command lints and tests the
entity being released and aborts if either fails.

- **Lint**. `ruff check` + `ruff format --check` on the entity directory
  (the same as [`splent lint`](/cli/testing/linter)).
- **Tests**. The entity's own test suite.

  | Command | Tests run |
  |---------|-----------|
  | `release:cli` / `release:framework` | `pytest` in the package directory |
  | `feature:release` | [`feature:test`](/cli/feature/test) |
  | `product:release` | [`product:test`](/cli/product/test) |

A failure aborts the release **with no changes made**. Nothing is
committed, tagged, or published. Fix the issues (try `splent lint --fix`
for formatting) and re-run.

{: .warning }
> For emergencies only, every release command accepts `--skip-checks` to
> bypass lint and tests. It does **not** bypass the channel gate.

---

## Afterwards

[`check:releases`](/cli/check/releases) compares git tags against PyPI
releases for the whole workspace and names anything that diverged, or that
it could not check.
