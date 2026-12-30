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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:release` publishes a new version of a feature you develop at the workspace root, on PyPI and on the forge.

```bash
splent feature:release splent_feature_notes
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

  Releasing splent_io/splent_feature_notes v1.2.7

  Release gate (channels)
  forge    ready, splent-io/splent_feature_notes accepts push, tag and release as alice
  pypi     ready, credentials accepted, splent_feature_notes exists so this is a new version
  bundle   building assets/dist in production mode...
  bundle   built, 2 file(s) in assets/dist

  Pre-release checks (lint + tests)
  checks   ruff (lint + format)...
  checks   lint OK
  checks   tests...
  checks   tests OK
  ...
  version  1.2.7 written to pyproject.toml
  contract updating from source code...
  contract written to pyproject.toml
  bundle   assets/dist goes into the release commit
  commit   changes committed locally
  pypi     building package...
  pypi     uploading...
  pypi     upload complete
  push     origin/main updated
  tag      v1.2.7 created
  tag      v1.2.7 pushed to origin
  forge    release created https://git.splent.io/splent-io/splent_feature_notes/releases/tag/v1.2.7
  snapshot cloning splent_feature_notes@v1.2.7...
  snapshot /workspace/.splent_cache/features/splent_io/splent_feature_notes@v1.2.7 (read-only)
  ...
  splent_io/splent_feature_notes v1.2.7 released.


  Attach splent_feature_notes@v1.2.7 to my_first_app? [Y/n]:
```

<figure class="splent-figure">
<svg viewBox="0 0 760 366" role="img" aria-labelledby="fr-fig-title">
  <title id="fr-fig-title">The steps of a feature release and where each one publishes</title>
  <defs>
    <marker id="fr-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">CHECKS, NOTHING CHANGES</text>
  <rect x="20" y="40" width="212" height="246" rx="12" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <circle cx="44" cy="84" r="11" fill="var(--brand)"/>
  <text x="44" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">1</text>
  <text x="64" y="80" font-size="14" font-weight="600" fill="var(--fg-strong)">Channel gate</text>
  <text x="64" y="98" font-size="11.5" fill="var(--fg-muted)">forge and PyPI accept it</text>
  <circle cx="44" cy="162" r="11" fill="var(--brand)"/>
  <text x="44" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">2</text>
  <text x="64" y="158" font-size="14" font-weight="600" fill="var(--fg-strong)">Bundle, lint, tests</text>
  <text x="64" y="176" font-size="11.5" fill="var(--fg-muted)">webpack, ruff, feature:test</text>
  <circle cx="44" cy="240" r="11" fill="var(--brand)"/>
  <text x="44" y="244" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">3</text>
  <text x="64" y="236" font-size="14" font-weight="600" fill="var(--fg-strong)">Channel gate</text>
  <text x="64" y="254" font-size="11.5" fill="var(--fg-muted)">again, the binding one</text>

  <line x1="234" y1="162" x2="258" y2="162" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fr-arrow)"/>

  <text x="262" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">ON THIS MACHINE</text>
  <rect x="262" y="40" width="212" height="246" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="286" cy="84" r="11" fill="var(--brand)"/>
  <text x="286" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">4</text>
  <text x="306" y="80" font-size="14" font-weight="600" fill="var(--fg-strong)">Version</text>
  <text x="306" y="98" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">[project].version</text>
  <circle cx="286" cy="162" r="11" fill="var(--brand)"/>
  <text x="286" y="166" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">5</text>
  <text x="306" y="158" font-size="14" font-weight="600" fill="var(--fg-strong)">Contract, bundle</text>
  <text x="306" y="176" font-size="11.5" fill="var(--fg-muted)">written and staged</text>
  <circle cx="286" cy="240" r="11" fill="var(--brand)"/>
  <text x="286" y="244" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">6</text>
  <text x="306" y="236" font-size="14" font-weight="600" fill="var(--fg-strong)">Commit</text>
  <text x="306" y="254" font-size="11.5" fill="var(--fg-muted)">local, not pushed yet</text>

  <line x1="476" y1="162" x2="500" y2="162" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fr-arrow)"/>

  <text x="504" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PUBLISHES, IN ORDER</text>
  <rect x="504" y="40" width="236" height="54" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <circle cx="526" cy="67" r="11" fill="var(--brand)"/>
  <text x="526" y="71" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">7</text>
  <text x="546" y="63" font-size="13" font-weight="600" fill="var(--fg-strong)">PyPI</text>
  <text x="546" y="81" font-size="11.5" fill="var(--fg-muted)">build and upload, permanent</text>
  <rect x="504" y="104" width="236" height="54" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <circle cx="526" cy="131" r="11" fill="var(--brand)"/>
  <text x="526" y="135" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">8</text>
  <text x="546" y="127" font-size="13" font-weight="600" fill="var(--fg-strong)">The forge</text>
  <text x="546" y="145" font-size="11.5" fill="var(--fg-muted)">push the branch, tag, release page</text>
  <rect x="504" y="168" width="236" height="54" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <circle cx="526" cy="195" r="11" fill="var(--brand)"/>
  <text x="526" y="199" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">9</text>
  <text x="546" y="191" font-size="13" font-weight="600" fill="var(--fg-strong)">Cache snapshot</text>
  <text x="546" y="209" font-size="11.5" fill="var(--fg-muted)">read-only clone of the tag</text>
  <rect x="504" y="232" width="236" height="54" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45" stroke-dasharray="4 4"/>
  <text x="546" y="255" font-size="13" font-weight="600" fill="var(--fg-strong)">Active product</text>
  <text x="546" y="273" font-size="11.5" fill="var(--fg-muted)">attach, when you say yes</text>

  <rect x="20" y="306" width="720" height="50" rx="12" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="3 6"/>
  <text x="36" y="327" font-size="12.5" fill="var(--fg)">A failure after the upload is a divergence. release:resume finishes it with the same version.</text>
  <text x="36" y="346" font-size="12.5" fill="var(--fg)">--dry-run rehearses up to the package build, in a temporary copy, and changes nothing.</text>
</svg>
</figure>

[Release](/cli/release) explains the pipeline and the gates every SPLENT release shares.

---

## Options

| Option | What it does |
|--------|--------------|
| `VERSION` | The version to release, such as `v1.2.7`, with or without the `v`. Without it, the wizard asks |
| `--bump [patch\|minor\|major]` | Bump the current version without asking. Not with `VERSION` |
| [`--dry-run`](#dry-run) | Rehearse the release and change nothing |
| `--attach` | Pin the new version in the active product without asking |
| [`--neutral`](#where-the-tests-run) | Gate on the tests in a neutral app |
| [`--no-pypi`](#one-channel) | Publish to the forge only |
| [`--no-forge`](#one-channel) | Publish to PyPI only |
| `--skip-checks` | Skip lint and tests, for emergencies only. The channel gate, the security check and the bundle still run |
| `--allow-unfinished` | Release although the [previous version never finished](#a-previous-release-that-never-finished) |
| [`--wait`](#pypi-new-project-limits) | Wait for the PyPI new-project limit however long it takes |

The wizard and `--bump` start from the highest version among the forge's tags, the local tags and `[project].version`, or from `v0.0.0`. If the forge cannot list its tags and nothing local has a version, the command stops.

Without a terminal, as in CI, pass the version or `--bump`. In place of the attach question it prints the [`feature:attach`](/cli/feature/attach) command.

It exits 0 when the version is released, 1 when it is refused or fails, and 2 on a usage error, such as `VERSION` together with `--bump`. A dry run exits 0 or 1 as the real release would.

---

## Before you start
{: #requirements }

| You need | Details |
|----------|---------|
| The feature at the workspace root | An editable copy with an `origin` remote. Run [`feature:unlock`](/cli/feature/unlock) on a pinned one |
| A selected product (`SPLENT_APP`), up with `splent product:up --dev` | Its web container runs the tests and the webpack bundles. `--dry-run` works without a product |
| PyPI credentials | `TWINE_PASSWORD` or `PYPI_PASSWORD`. With an API token (`pypi-...`) the username is `__token__` and need not be set. With a password, set `TWINE_USERNAME` or `PYPI_USERNAME` too |
| `SPLENT_FORGE_TOKEN` | To push, tag and create the release page. On another host, [the token of its host](/cli/env/tokens#other-hosts) |

The copy is recognized by its `[tool.splent.contract]` and its package under `src/`, whatever its folder is called. If you have two copies of the feature, the release uses the one the active product links, and stops when it links neither.

---

## Rehearsing a release
{: #dry-run }

```bash
splent feature:release splent_feature_notes --dry-run --bump major
```

```
  Dry run. Nothing was changed: no file, no commit, no tag, nothing pushed or uploaded.
  A real release would be refused right now:
    - forge: SPLENT_FORGE_TOKEN is not set
    - pypi: PyPI credentials are not set
```

It runs every check and builds the package in a temporary copy. It needs no credentials.

---

## Where the tests run
{: #where-the-tests-run }

The working copy you release is tested, even in a product that pins another version. `--neutral` tests it in a [neutral app](/cli/feature/test#the-neutral-app), so no template or setting of your product decides the release.

| The active product | Without `--neutral` | With `--neutral` |
|--------------------|---------------------|------------------|
| Declares the feature | In the product's app. A failure stops the release | In a neutral app, where a failure stops the release. Then in the product's app, where it only warns |
| Does not declare it | In a neutral app. A failure stops the release | The same |

---

## Publishing to one channel
{: #one-channel }

| Option | What happens |
|--------|--------------|
| `--no-pypi` | Only the forge gets the version. A production image installs it from the tag |
| `--no-forge` | Only PyPI gets it. The commit and the tag stay on your machine, with no snapshot and no attach. After [`release:resume`](/cli/release/resume) pushes the tag, run the `feature:attach` command the release prints |

Both ask you to confirm. If a feature never publishes to a channel, declare it under [`[tool.splent.release] channels`](/cli/release#declaring-channels) and you are not asked again.

---

## Listing in the marketplace
{: #listing-in-the-marketplace }

```bash
splent login
```

Once you are signed in, every release lists the feature in the marketplace, and it appears there on the next build of the [index](/cli/marketplace/index).

```
  listing  github.com/acme/splent_feature_notes listed in https://marketplace.splent.io
```

Without a session, the release prints how to list it. A problem with the listing never fails the release. Features in `splent-io` appear without it.

---

## Releasing under a PyPI name of your own
{: #a-pypi-name-of-your-own }

If the feature's name is taken on PyPI, give your copy another one.

```toml
[project]
name = "splent-feature-notes-alice"
```

The import package and the name products use stay the same. [`feature:attach`](/cli/feature/attach) records the PyPI name in the product's `[tool.splent.distributions]`, where [`feature:pip-install`](/cli/feature/pip-install) and `product:build` read it. The forge repository is the one `origin` points at, so it can be in your own account.

---

## Shipping the frontend bundle
{: #the-bundle }

The release builds the bundle before the tests, in production mode and into an emptied `assets/dist`, and commits it with the code.

| The feature has | The bundle is built |
|-----------------|---------------------|
| `assets/js/webpack.config.js` | With [`feature:compile --release`](/cli/feature/compile), in the active product's web container |
| `frontend/package.json` | In the SPLENT toolchain image, with its [licences and audit](#licences-and-audit) checked, see [A feature with `frontend/`](/cli/feature/compile#a-feature-with-frontend) |
| Neither | Not at all |

A bundle that fails to build stops the release, with nothing changed.

```
  error: the frontend bundle of splent_io/splent_feature_notes was not built: feature:compile --release failed.
     ERROR in ./scripts.js
     Module not found: Error: Can't resolve 'mustache'
  ...
  No version bump, no commit, no tag, no release.
```

A feature with `frontend/` also commits `assets/meta`, with the manifest, `third_party.json` and an SBOM. The files are checked against the manifest before the commit, as [`feature:compile --verify`](/cli/feature/compile#verify) does.

{: .warning }
> Stop any `feature:compile --watch` of the same copy before you release. If `assets/dist` changes after the build, the release stops with the version bumped but not committed.

### Licences and audit
{: #licences-and-audit }

What a bundle may ship depends on the feature's `[project].license`. The licences checked are those of every package in `assets/meta/third_party.json` and every wheel in `splent.vendored`.

| A package under | LGPL feature, or any other licence | GPL feature | AGPL feature |
|---|---|---|---|
| MIT, ISC, BSD-2/3-Clause, 0BSD, Apache-2.0, Zlib, CC0-1.0, Unlicense, BlueOak-1.0.0, Python-2.0 | ships | ships | ships |
| MPL-2.0, LGPL-2.1, LGPL-3.0 | ships | ships | ships |
| GPL-2.0-or-later, GPL-3.0 | **stops** | ships | ships |
| GPL-2.0-only | **stops** | **stops** | **stops** |
| AGPL-3.0 | **stops** | warns | ships |
| OFL-1.1, CC-BY-4.0, LPPL-1.3c | warns | warns | warns |
| No licence, `UNLICENSED`, `SEE LICENSE IN …`, an unknown one | **stops** | **stops** | **stops** |

An SPDX `OR` takes the best of its options, and an `AND` the worst. For a package published without its licence file, name the text in [`splent.licenseTexts`](/cli/feature/compile#a-feature-with-frontend).

To ship a package that would stop the release, add an exception to `frontend/package.json`.

```json
"splent": {
  "licenseExceptions": [
    { "package": "some-editor", "reason": "replaced by Markdown in the next major", "expires": "2027-03-31" }
  ]
}
```

The release warns 30 days before the expiry. After it, the exception no longer counts.

`npm audit` stops the release on a critical vulnerability, or when it cannot reach the registry, and warns on a high one.

---

## Fixing what stops a release

Except for the last one, these stop the release before anything changes. Fix the problem and run the same command again.

### A breaking parameter change
{: #parameters }

```
  error: since v1.4.0 the parameters of splent_feature_notes changed in a way that breaks a product that sets them:
     NOTES_VIEW no longer accepts mosaic
     v1.5.0 keeps the major version of v1.4.0. Release it with --bump major, or keep the old declaration compatible.
```

The feature's [`[tool.splent.config_schema]`](/foundations/feature-settings#typed-parameters) is compared with the one at its latest `vX.Y.Z` tag. A breaking change needs a new major version, or a new minor one below 1.0.0.

| Breaks a product | Does not |
|------------------|----------|
| A key removed, or its type or items changed | A key added |
| A choice dropped, or choices added to a key that had none | A choice added |
| `min` raised, `max` lowered, a pattern added or changed | A range widened |
| A key made `required` | A default, label or help changed |

### A migration revision id too long
{: #migrations }

```
  error: these revision ids are longer than the 32 characters alembic_version.version_num holds, so the release did not start:
    notes0011_entries_handed_over_all.py: 'notes0011_entries_handed_over_all' is 33 characters
```

Shorten the revision id and every `down_revision` that names it. [`feature:contract`](/cli/feature/contract#special-cases) refuses it too.

### An SQL or XSS sink
{: #security }

```
  error: splent_feature_notes has 1 SQL or XSS sink(s) the toolchain refuses, so the release did not start.
    routes.py:42 [sql-from-string] text() takes SQL built with an f-string
      Bind the values, text("... WHERE id = :id").bindparams(id=value), or use the ORM.
```

Fix each line as [`feature:security`](/cli/feature/security) explains, or mark a line you have reviewed with `# splent: allow <rule>`. `--skip-checks` does not skip this check.

### An image by a tag
{: #floating-images }

```
  WARNING  splent_feature_cache runs 1 image(s) that can be different bytes on every pull, so this release is not reproducible.
    docker-compose.yml: redis: redis:latest (latest)
  Pin each one by version and digest (name:1.2.3@sha256:...), and give a
  service that builds its own image pull_policy: build.
```

This one is a warning and the release goes on. `--dry-run` lists it under Images. [`check:images`](/cli/check/images) shows how to pin an image.

### A previous release that never finished

The previous version is on one channel and missing from the other. Finish it with [`release:resume`](/cli/release/resume). If it will never be finished, name the new version and pass `--allow-unfinished`.

### The PyPI new-project limit
{: #pypi-new-project-limits }

```bash
splent feature:release splent_feature_tags v0.1.0 --wait
```

PyPI limits how many projects you create, and a feature's first release creates one. New versions of an existing project are not affected.

SPLENT counts your new projects in `<WORKING_DIR>/.splent/pypi_creations.json` and stops two short of each limit. It waits up to 65 minutes with a countdown. If the wait is longer, the release stops before anything changes and says when to come back, unless you pass `--wait`. [PyPI new-project limits](/cli/release#pypi-new-project-limits) has the limits and the variables that tune them.

### A failure after the upload

```
  error: splent_io/splent_feature_notes v1.2.7 is already on PyPI, and a later step failed.
  The channels have DIVERGED for this version. Finish it, without bumping the version, with
    splent release:resume splent_feature_notes
```

A version on PyPI cannot be taken back. Fix the cause and run the command it prints, which finishes the same version.

---

## What the release writes

| Where | What |
|-------|------|
| **Contract** | `[tool.splent.contract]` is rewritten from the source, as [`feature:contract --write`](/cli/feature/contract) does. A feature with `frontend/` also gets `[tool.splent.contract.frontend]`, from the bundle's manifest. Never edit it by hand |
| **Commit** | Every change of the working tree, except files that were untracked before the release started |
| **Push** | To the default branch of `origin`. It never asks for a password and gives up after 10 minutes |
| **Snapshot** | A read-only clone of the tag at `.splent_cache/features/<namespace>/<feature>@<version>/`. An existing clone of that tag is reused |

If something else is at the snapshot's path, the release stops there. Move it aside and run `release:resume`.

---

## Reference

### Naming the feature
{: #feature-reference }

Write `notes`, `splent_feature_notes` or `splent-io/splent_feature_notes`. Without a namespace, it is `splent_io`. Each part holds letters, digits, `_`, `-` and `.`. A path such as `../x` is refused, and so is `@version`. [`release:resume`](/cli/release/resume) applies the same rule.

### Other errors

| Message | What to do |
|---------|------------|
| `No product selected` | Select one with `product:select`, or use `--dry-run` |
| `editable feature not found at` | Put the feature at the workspace root, or [`feature:unlock`](/cli/feature/unlock) it |
| `is not a valid feature reference` | See [Naming the feature](#feature-reference) |
| `is not a release version` | Use `MAJOR.MINOR.PATCH` |
| `these requirements of the contract are not valid` | Write a PEP 440 specifier, see [Version floors](/cli/feature/contract#version-floors) |
| `That release never finished` | See [A previous release that never finished](#a-previous-release-that-never-finished) |
| `lint failed` | Run `splent lint --fix` |
| `tests failed for <feature>` | Fix them, see [Where the tests run](#where-the-tests-run) |
| `no version under [project]` | Add `version = "0.1.0"` under `[project]` |
| `<tag> already exists and points at another commit` | Release a new version |
| `already exists and is not a clone of <tag>` | Move the path aside, then `release:resume` |

---

## See also

- [`feature:contract`](/cli/feature/contract) infers or updates the contract on its own.
- [`release:resume`](/cli/release/resume) finishes a release that stopped halfway.
- [Feature contract](/foundations/sources-of-truth/pyproject#in-a-feature) describes the contract format.
