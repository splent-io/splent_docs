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

The commands that release SPLENT packages to the git forge and PyPI, and the pipeline they share. Every check runs before the first change, and PyPI, the one channel that never takes a version back, is published first.

<figure class="splent-figure">
<svg viewBox="0 0 760 322" role="img" aria-labelledby="rel-fig-title">
  <title id="rel-fig-title">The release pipeline</title>
  <defs>
    <marker id="rel-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">CHECKS, NOTHING IS CHANGED</text>
  <rect x="20" y="36" width="166" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="103" y="62" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Credentials</text>
  <text x="103" y="82" text-anchor="middle" font-size="12" fill="var(--fg-muted)">for each channel</text>
  <rect x="204" y="36" width="166" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="287" y="62" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Gate, pass one</text>
  <text x="287" y="82" text-anchor="middle" font-size="12" fill="var(--fg-muted)">forge, PyPI, registries</text>
  <rect x="388" y="36" width="166" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="471" y="62" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Lint and tests</text>
  <text x="471" y="82" text-anchor="middle" font-size="12" fill="var(--fg-muted)">ruff and the test suite</text>
  <rect x="572" y="36" width="166" height="60" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="655" y="62" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Gate, pass two</text>
  <text x="655" y="82" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the binding verdict</text>
  <line x1="188" y1="66" x2="200" y2="66" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rel-arrow)"/>
  <line x1="372" y1="66" x2="384" y2="66" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rel-arrow)"/>
  <line x1="556" y1="66" x2="568" y2="66" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rel-arrow)"/>

  <path d="M 655 98 V 116 H 84 V 144" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rel-arrow)"/>
  <text x="740" y="140" text-anchor="end" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">CHANGES, IN THIS ORDER</text>

  <rect x="20" y="148" width="128" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="84" y="174" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Bump</text>
  <text x="84" y="194" text-anchor="middle" font-size="12" fill="var(--fg-muted)">project version</text>
  <rect x="168" y="148" width="128" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="232" y="174" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Commit</text>
  <text x="232" y="194" text-anchor="middle" font-size="12" fill="var(--fg-muted)">after the hook</text>
  <rect x="316" y="148" width="128" height="60" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="380" y="174" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Upload to PyPI</text>
  <text x="380" y="194" text-anchor="middle" font-size="12" fill="var(--fg-muted)">permanent</text>
  <rect x="464" y="148" width="128" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="528" y="174" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Push and tag</text>
  <text x="528" y="194" text-anchor="middle" font-size="12" fill="var(--fg-muted)">forge release</text>
  <rect x="612" y="148" width="128" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="676" y="174" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Post hook</text>
  <text x="676" y="194" text-anchor="middle" font-size="12" fill="var(--fg-muted)">image or snapshot</text>
  <line x1="150" y1="178" x2="164" y2="178" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rel-arrow)"/>
  <line x1="298" y1="178" x2="312" y2="178" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rel-arrow)"/>
  <line x1="446" y1="178" x2="460" y2="178" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rel-arrow)"/>
  <line x1="594" y1="178" x2="608" y2="178" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rel-arrow)"/>

  <path d="M 20 220 v 8 H 296 v -8" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <text x="158" y="250" text-anchor="middle" font-size="12" fill="var(--fg)">local, nothing published yet</text>

  <path d="M 464 220 v 8 H 740 v -8" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <line x1="602" y1="228" x2="602" y2="258" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rel-arrow)"/>
  <rect x="482" y="262" width="240" height="50" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="602" y="283" text-anchor="middle" font-size="12.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">release:resume</text>
  <text x="602" y="301" text-anchor="middle" font-size="12" fill="var(--fg-muted)">when a step here fails</text>
</svg>
<figcaption>A refusal before the first change leaves nothing behind. A failure after the upload is finished with release:resume, at the same version.</figcaption>
</figure>

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

## The commands

| Command | Releases |
|---------|----------|
| [`release:cli`](/cli/release/cli) | `splent_cli` |
| [`release:framework`](/cli/release/framework) | `splent_framework` |
| [`feature:release`](/cli/feature/release) | One feature |
| [`product:release`](/cli/product/release) | One product, Docker image included |
| [`release:resume`](/cli/release/resume) | Nothing new. Finishes an interrupted release |

The first four run the pipeline of `services/release.py`, each with its own additions (the contract for features, the image for products). Without a version they open a **semver wizard**. It reads the current version, the highest of the forge's tags, the local tags and `pyproject.toml`, and offers patch, minor, major or cancel. [`feature:release --dry-run`](/cli/feature/release#dry-run) rehearses a feature release without changing anything.

The forge is [git.splent.io](https://git.splent.io) unless `SPLENT_FORGE_HOST` says otherwise, `github.com` included. Its channel is called `forge` (`--no-forge`, `channels = ["forge"]`) whichever forge it is. `channels = ["github"]` is read as `forge`, and `--no-github` is a hidden alias of `--no-forge`.

Releasing a feature needs your forge and PyPI credentials and nothing else, since the tag is the publication. [`splent login`](/cli/marketplace/login) is only for [`spl:publish`](/cli/spl/publish).

---

## The pipeline

1. **Credentials.** The ones the enabled channels need must be present.
2. **[Channel gate](#the-channel-gate), pass one.** Cheap and early, so a bad token or a version already published costs seconds, not a test run. When the upload would create a new PyPI project, the [new-project budget](#pypi-new-project-limits) is checked here too.
3. **[Lint and tests](#pre-release-gate-lint--tests).**
4. **Channel gate, pass two.** The binding one, so the verdict acted on is seconds old. The budget is checked again, and after a wait for it the gate runs once more.
5. **Version bump.** Only `[project].version` in `pyproject.toml` is written. Other version keys, such as the SPL pin in `[tool.splent.spl_model]`, are left alone.
6. **Pre-commit hook**, when the command has one, for instance regenerating the contract.
7. **Commit**, still local. It takes every change to tracked files and the files the release created. Files that were untracked before the release started are left out.
8. **Build and upload to PyPI.**
9. **Push** the branch and the tag, and create the release on the forge.
10. **Post hook**, when the command has one, the feature snapshot or the Docker image.
11. **Asks the marketplace index to rebuild**, best effort. A failure here is reported and never fails the release.

PyPI goes first because a PyPI version can never be replaced or removed, while a tag never pushed costs nothing. A PyPI refusal, the new-project rate limit included, leaves nothing published anywhere.

### When a step after the first publication fails
{: #divergence }

From the upload on, a failed step (the push of `main`, the tag, the forge release, the snapshot or the image) leaves the channels out of step. The run exits non-zero, calls it a divergence and prints the [`release:resume`](/cli/release/resume) command that finishes the job without bumping the version.

```
  error: <name> v<x.y.z> is already on PyPI and origin/main, and a later step failed.
  The channels have DIVERGED for this version. Finish it, without bumping the version, with
    splent release:resume <target> [flags]
```

With `--no-pypi` the first publication is the push of `main`, so a failed push of `main` publishes nothing and is not a divergence. The printed command carries the run's `--no-pypi`, `--no-forge` or `--no-docker`, each once, for example `splent release:resume splent_feature_recipes --no-pypi`.

### The version bump

Only `[project].version` is written. A `pyproject.toml` with no version there is refused before anything is written.

```
  error: no version under [project] in <path>, so there is nothing to bump.
  Add a line such as version = "0.1.0" to the [project] table and retry. Nothing was changed.
```

### Pushes and fetches

The pushes and fetches of step 9 never wait for a password or passphrase prompt, and give up after 10 minutes. After the upload this is a divergence like any other.

```
  error: the push to origin/main did not finish within 10 minutes.
```

---

## The channel gate
{: #the-channel-gate }

Before the first change, for this exact repository, version and image, the gate asks whether the forge will accept a push, a tag and a release, whether PyPI will accept the upload, and whether every registry the product image goes to will accept it. Each channel gets one of three verdicts.

| Verdict | Meaning |
|---------|---------|
| ready | Verified, go ahead |
| blocked | A refusal, naming the channel and whether the cause is credentials or a rate limit |
| skipped | You took the channel out of this release, and nothing is published there |

**Doubt counts as blocked.** A 429 is never reported as a credential problem and a 401 never as a rate limit, since waiting will not fix a token and a new token will not fix a window. When the gate refuses, nothing is changed and the command says so.

It refuses on

- **The forge.** No token (`SPLENT_FORGE_TOKEN`, or `GITHUB_TOKEN`), a token that cannot push to the repository, or an archived repository. An exhausted API budget is reported as a rate limit.
- **A version that is not MAJOR.MINOR.PATCH**, such as `1.11`, `v2`, `latest` or `1.2.3rc1`. Pre-release suffixes are not accepted. It is refused before anything else runs, and `feature:release --dry-run` lists it under `A real release would be refused right now`.
  ```
    error: '<version>' is not a release version. Use MAJOR.MINOR.PATCH, for example 1.4.0 or v1.4.0.
    Nothing was changed.
  ```
- **A version lower than the newest tag**, or one that cannot be compared with it. A tag cannot be taken back.
- **A tag that already exists.** That version was released, so the answer is `release:resume`.
- **PyPI.** Credentials missing, rejected or scoped to another project, a 429, or a version already on PyPI.
- **An [image registry](/cli/product/release#image-registries)** the product image must go to, with credentials missing or rejected, or unreachable. A mirror that is not ready is named in a hint and left out instead.
- **A previous release that never finished.** Bumping past it burns a version number, so it is refused unless you pass `--allow-unfinished`. A version released with `--no-pypi` is not unfinished, since its forge release says so and the gate reads it back. A version with no forge release at all is unfinished. The refusal ends with two hints, to re-run with `--allow-unfinished` (in the wizard, `If that version is never going to be finished, re-run with the new version given explicitly and --allow-unfinished.`) and `A package that never publishes to one of the channels declares it once in [tool.splent.release] channels in its pyproject.toml.`

### The PyPI probe

The probe posts an upload with no file, naming the project and version, so it publishes nothing and still catches a token scoped to another project. PyPI refuses a fileless upload before it looks the project up, so no probe can see the limit on creating a project. When the upload would create one, the verdict is *unproven*.

```
  pypi     ready, credentials accepted, <package> does not exist yet so this upload would create the project
           Project creation is rate limited separately and was not verified for this name. PyPI only meters it once a file is uploaded.
           Local ledger: 3 of 18 new projects used this hour.
```

The creation is paced from a [local ledger](#pypi-new-project-limits). Since PyPI goes first, an unproven verdict is safe, and the pipeline says so before the first change.

---

## Pre-release gate (lint + tests)

Before any irreversible step, every release command lints and tests what it releases, and stops with nothing changed when either fails.

| Command | Lint | Tests |
|---------|------|-------|
| `release:cli`, `release:framework` | `ruff check` and `ruff format --check`, as [`splent lint`](/cli/testing/linter) | `pytest` in the package directory |
| `feature:release` | the same | [`feature:test`](/cli/feature/test), in a [neutral app](/cli/feature/test#the-neutral-app) when the active product does not declare the feature or with `--neutral` (see [Where the tests run](/cli/feature/release#where-the-tests-run)) |
| `product:release` | the same | [`product:test`](/cli/product/test) |

Fix the issues (`splent lint --fix` handles formatting) and run it again.

{: .warning }
> For emergencies only, every release command accepts `--skip-checks` to skip lint and tests. It does not skip the channel gate.

---

## Declaring channels

A package that never goes to PyPI, a private feature for instance, says so once in its `pyproject.toml`.

```toml
[tool.splent.release]
channels = ["forge"]
```

Without the table, the channels are the forge and PyPI. `"github"` is read as `"forge"`. A misspelled key or an unknown channel name is an error, never a fallback, since publishing to more channels than intended cannot be undone.

A product has two more keys in the same table, `registries` and `mirrors`, for where its image goes. See [Image registries](/cli/product/release#image-registries).

`--no-forge` and `--no-pypi` turn a channel off for one run. Nobody can see that choice in the repository, so it is confirmed out loud before anything happens, and refused when there is nobody to ask.

---

## PyPI new-project limits
{: #pypi-new-project-limits }

A new version of an existing project is not limited. Creating a project is.

| PyPI limit | Default |
|------------|---------|
| New projects per user | 20 per hour |
| New projects per IP | 40 per hour |
| New projects per organization | 10 per day |

These come from PyPI's server source (warehouse), checked 2026-09-29.

- The window moves. Each creation leaves it exactly one window later.
- A rejected attempt is not counted, so waiting is always enough.
- The refusal is HTTP 429 with `Too many new projects created`.
- A twine upload carries no organization, so it is metered per user and per IP. The organization limit applies to projects created inside a PyPI organization.

### What SPLENT does

SPLENT stops 2 below PyPI's numbers, since it only knows what this machine created. That is **18 new projects per hour**, and **8 per day** in an organization when one is configured. The per IP limit never binds a single machine and is not tracked.

Every creation, and every real 429, is written to a ledger, `<WORKING_DIR>/.splent/pypi_creations.json` (`~/.splent/` outside a workspace), next to the [credential store](/cli/marketplace/login#where-the-token-is-stored). Entries older than a day are dropped, and an unreadable file is reported and treated as empty.

When a release would create a project, the pipeline asks the ledger at both gate passes, before anything changes.

- **There is room.** One line, and the release goes on.
  ```
    pypi     <package> is a new project, 3 of 18 creations used this hour (ledger /workspace/.splent/pypi_creations.json)
  ```
- **The wait is 65 minutes or less**, one full window at most. The release waits with a countdown, rewritten every second on a terminal and printed once a minute in a log.
  ```
    pypi     <package> would be a NEW project on PyPI, and <reason>.
    pypi     waiting for PyPI's new-project window, until 2026-09-30 14:05:12 UTC
    pypi     12 min 30 s left
    pypi     window open, continuing
  ```
- **The wait is longer**, the organization's day. The release stops with nothing changed and says when to come back. With `--wait` it waits however long it takes. Ctrl+C during the countdown stops with the same advice.
  ```
    error: PyPI would refuse creating <package> now (HTTP 429, too many new projects).
    New projects are allowed again at <time>, in <duration>.
    Nothing was changed. No version bump, no commit, no tag, no release. Run the same release command again after that time.
    Retrying earlier only earns another refusal. Pass --wait to wait here instead.
  ```

If PyPI still answers `Too many new projects created` during the upload, the pipeline takes the wait from PyPI's `RateLimit` header, or the ledger, or one hour, waits once under the same rules and uploads once more. If that fails too, it stops, says it is a rate limit, and prints the `release:resume` command. Nothing was pushed, so nothing diverged. `release:resume` applies the same budget before it builds a version that would create the project.

| Variable | Default | Effect |
|----------|---------|--------|
| `SPLENT_PYPI_CREATE_PER_HOUR` | `20` | PyPI's per user hourly limit. SPLENT stops 2 below it |
| `SPLENT_PYPI_CREATE_PER_DAY_ORG` | `10` | PyPI's per organization daily limit. SPLENT stops 2 below it |
| `SPLENT_PYPI_ORGANIZATION` | unset | The PyPI organization new projects are created in. Turns the daily limit on |
| `SPLENT_PYPI_LEDGER` | see above | The ledger's path |

Change the limits only if PyPI changes them.

---

## See also

- [`check:releases`](/cli/check/releases) compares git tags with PyPI releases across the workspace and names anything that diverged or could not be checked.
