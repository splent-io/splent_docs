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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

The release commands publish a SPLENT package to the git forge and to PyPI. They share one pipeline, which checks every channel before it changes anything and uploads to PyPI first, since PyPI never takes a version back.

| Command | Releases |
|---------|----------|
| [`feature:release`](/cli/feature/release) | One feature |
| [`product:release`](/cli/product/release) | One product, Docker image included |
| [`release:cli`](/cli/release/cli) | `splent_cli` |
| [`release:framework`](/cli/release/framework) | `splent_framework` |
| [`release:resume`](/cli/release/resume) | Nothing new. It finishes a release that stopped halfway |

You need a forge token and a PyPI token, as [`tokens:setup`](/cli/tokens-setup) explains. [`splent login`](/cli/marketplace/login) is only for [`spl:publish`](/cli/spl/publish).

```bash
splent release:framework 1.30.1
```

```
  Releasing splent_framework v1.30.1

  Release gate (channels)
  forge    ready, splent-io/splent_framework accepts push, tag and release as drorganvidez
  pypi     ready, credentials accepted, splent_framework exists so this is a new version

  Pre-release checks (lint + tests)
  checks   ruff (lint + format)...
  checks   lint OK
  checks   tests...
  checks   tests OK

  Re-checking the channels, right before publishing
  forge    ready, splent-io/splent_framework accepts push, tag and release as drorganvidez
  pypi     ready, credentials accepted, splent_framework exists so this is a new version

  version  1.30.1 written to pyproject.toml
  commit   changes committed locally
  pypi     building package...
  pypi     uploading...
  pypi     upload complete
  push     origin/main updated
  tag      v1.30.1 created
  tag      v1.30.1 pushed to origin
  forge    release created https://git.splent.io/splent-io/splent_framework/releases/tag/v1.30.1

  index    marketplace index rebuild requested, so this version appears there within a couple of minutes.
  splent_framework v1.30.1 released.
```

---

## How a release runs
{: #the-pipeline }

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

1. **Credentials** for every enabled channel.
2. **[Channel gate](#the-channel-gate)**, a quick first pass.
3. **Build hook**, such as a feature's frontend bundle.
4. **[Lint and tests](#pre-release-gate-lint--tests).**
5. **Channel gate** again. This verdict is the one acted on.
6. **[Version bump](#the-version-bump).**
7. **Pre-commit hook**, such as a feature's contract.
8. **Local commit** of your changes to tracked files and the files the release created.
9. **Upload to PyPI.**
10. **Push** the branch and the tag, and create the release on the forge.
11. **Post hook**, such as a feature's snapshot or a product's image.
12. **Marketplace index.** The release asks it to rebuild, and a failure there never fails the release.

A refusal before step 6 changes nothing. Files that were untracked before the release stay out of its commit.

---

## Choosing the version
{: #the-version-bump }

Leave the version out and a [wizard](/cli/release/cli) offers the next patch, minor or major. It starts from the highest of the forge's newest tag, your local tags and `[project].version`, and refuses to guess when none is known.

A version you pass must be MAJOR.MINOR.PATCH, with or without a leading `v`. `1.11`, `latest` or `1.2.3rc1` is refused before anything runs.

The release writes `[project].version` only, never the SPL pin of `[tool.splent.spl_model]`.

---

## Checking the channels first
{: #the-channel-gate }

Before the first change, the gate asks each channel whether it takes this exact version. Each line says `ready`, `blocked` with the cause, or `SKIPPED` for a channel you turned off. Doubt counts as blocked, and a refusal ends with `Nothing was changed`.

| The gate refuses when | What to do |
|-----------------------|------------|
| The forge token is missing or cannot push, or the repository is archived | Fix the token or the repository |
| The forge or PyPI is rate limiting you | Wait. Your credentials are fine |
| The version is below the newest tag | Release a higher version |
| The tag or the PyPI version already exists | Release a higher version, or [resume](/cli/release/resume) it |
| PyPI rejects the credentials, or the token is scoped to another project | Use a token for this project, or an account-wide one |
| A product's [image registry](/cli/product/release#image-registries) rejects the credentials or cannot be reached | Fix the registry credentials |
| The previous version is tagged but missing from PyPI or the forge releases | Resume it, or pass `--allow-unfinished` |

A version released with `--no-pypi` is finished, since its forge release says so.

When the upload would create a new PyPI project, the PyPI line reads `ready` with a note that the creation could not be checked. PyPI only meters creations once a file arrives, so SPLENT paces them with a [ledger](#pypi-new-project-limits).

---

## Lint and tests before the release
{: #pre-release-gate-lint--tests }

| Command | Lint | Tests |
|---------|------|-------|
| `release:cli`, `release:framework` | `ruff check` and `ruff format --check`, as [`splent lint`](/cli/testing/linter) | `pytest tests` in the package |
| `feature:release` | The same | [`feature:test`](/cli/feature/test), in a [neutral app](/cli/feature/test#the-neutral-app) when your product does not declare the feature or with `--neutral` (see [Where the tests run](/cli/feature/release#where-the-tests-run)) |
| `product:release` | The same | [`product:test`](/cli/product/test) |

A failure stops the release with nothing changed. `splent lint --fix` fixes the formatting.

{: .warning }
> `--skip-checks` skips lint and tests, for emergencies only. The channel gate still runs.

---

## Publishing to one channel only
{: #declaring-channels }

```toml
[tool.splent.release]
channels = ["forge"]
```

A package that never goes to PyPI, such as a private feature, declares it once. Without the table it goes to the forge and PyPI. An unknown key or channel is an error, never a fallback. A product adds `registries` and `mirrors` for its [image](/cli/product/release#image-registries).

For one release only, pass `--no-forge` or `--no-pypi`. The release asks you to confirm first. With `--no-forge` the commit and the tag stay on your machine.

---

## Finishing a release that failed halfway
{: #divergence }

```
  error: splent_feature_notes v1.4.0 is already on PyPI and origin/main, and a later step failed.
  The channels have DIVERGED for this version. Finish it, without bumping the version, with
    splent release:resume splent_feature_notes
```

A step that fails after the upload leaves the channels out of step. Run the command it prints, which finishes the same version. Releasing again would burn a version number.

With `--no-pypi` the push comes first, so a failed push publishes nothing.

---

## Creating new PyPI projects
{: #pypi-new-project-limits }

A new version of an existing project is never limited. Creating a project is. PyPI allows 20 new projects an hour per user, 40 per IP and 10 a day per organization, in a moving window that does not count refused attempts.

SPLENT stays 2 below, at 18 an hour, and at 8 a day when `SPLENT_PYPI_ORGANIZATION` is set. It counts what this machine created in a ledger, `<WORKING_DIR>/.splent/pypi_creations.json` (`~/.splent/` outside a workspace).

A wait of up to 65 minutes happens on its own, with a countdown. A longer one stops the release with nothing changed and says when to come back. Pass `--wait` to wait however long it takes.

```
  error: PyPI would refuse creating splent_feature_notes now (HTTP 429, too many new projects).
  New projects are allowed again at 2026-10-31 18:05:12 UTC, in 2 h 10 min.
  Nothing was changed. No version bump, no commit, no tag, no release. Run the same release command again after that time.
  Retrying earlier only earns another refusal. Pass --wait to wait here instead.
```

If the upload itself is refused for too many new projects, the release waits once, as PyPI's `RateLimit` header, the ledger or one hour says, and uploads again. A second refusal stops it with the `release:resume` command. Nothing was pushed, so nothing diverged.

---

## Advanced

{: .note #pushes-and-fetches }
> The release pushes the branch origin calls its default, usually `main`. Pushes and fetches never wait for a prompt and give up after 10 minutes, which after the upload is a divergence like any other.

{: .note }
> The forge is [git.splent.io](https://git.splent.io) unless `SPLENT_FORGE_HOST` names another, `github.com` included. Its channel is `forge` either way, and `channels = ["github"]` is read as `forge`.

---

## Reference

### Environment variables

| Variable | Default | Effect |
|----------|---------|--------|
| `SPLENT_FORGE_TOKEN`, `TWINE_USERNAME`, `TWINE_PASSWORD` | | Your tokens, see [`tokens:setup`](/cli/tokens-setup) |
| `SPLENT_PYPI_CREATE_PER_HOUR` | `20` | PyPI's hourly limit per user |
| `SPLENT_PYPI_CREATE_PER_DAY_ORG` | `10` | PyPI's daily limit per organization |
| `SPLENT_PYPI_ORGANIZATION` | unset | The PyPI organization new projects go to |
| `SPLENT_PYPI_LEDGER` | see above | The ledger's path |

### Errors

| Message | What to do |
|---------|------------|
| `'<version>' is not a release version` | Use MAJOR.MINOR.PATCH |
| `no version under [project] in <path>` | Add `version = "0.1.0"` to `[project]` |
| `release refused, <channel> will not accept it` | Read that channel's line, then the [gate table](#the-channel-gate) |
| `<tag> is tagged but missing from ...` | Resume it, or pass `--allow-unfinished` |
| `lint failed`, `tests failed for <name>` | Fix them and release again |
| `The channels have DIVERGED for this version` | Run the `release:resume` command it prints |

---

## See also

- [`check:releases`](/cli/check/releases) compares the git tags with PyPI across the workspace.
- [`check:forge`](/cli/check/github) and [`check:pypi`](/cli/check/pypi) check your tokens.
