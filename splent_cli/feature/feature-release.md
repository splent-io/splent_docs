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

Publishes a new version of an editable feature. It refreshes the feature's contract, bumps the version, uploads the package to PyPI, tags and releases it on the forge, and keeps a read-only snapshot of the tag in the cache. Run it when a feature's changes are ready for products to pin.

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
  <text x="546" y="145" font-size="11.5" fill="var(--fg-muted)">push main, tag, release page</text>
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
<figcaption>PyPI goes first because a version there can never be replaced, while a tag that was never pushed costs nothing.</figcaption>
</figure>

{: .note }
> The pipeline, the channel gate and the pre-release gate are shared with every SPLENT release. [Release](/cli/release) explains them.

---

## Example

```bash
splent feature:release splent_feature_notes
```

Without a version, the wizard reads the current one and offers the three bumps.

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

  Re-checking the channels, right before publishing
  forge    ready, splent-io/splent_feature_notes accepts push, tag and release as alice
  pypi     ready, credentials accepted, splent_feature_notes exists so this is a new version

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

  index    marketplace index rebuild requested, so this version appears there within a couple of minutes.
  splent_io/splent_feature_notes v1.2.7 released.


  Attach splent_feature_notes@v1.2.7 to my_first_app? [Y/n]:
```

To skip the wizard, name the version or the bump. With `--attach` the new version is pinned in the active product without asking.

```bash
splent feature:release splent_feature_notes v1.2.7
splent feature:release splent_feature_notes --bump patch
splent feature:release splent_feature_notes --attach
```

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `<feature_name>` | The feature, `splent_feature_notes` or `splent-io/splent_feature_notes`. See [Feature reference](#feature-reference). |
| `<version>` | The version to release, such as `v1.2.7`. Without it, the wizard runs. |
| `--bump` | `patch`, `minor` or `major`. Bumps the current version without asking, for scripts and CI. Not together with `<version>`. |
| `--dry-run` | Rehearse the release and change nothing. See [Dry run](#dry-run). |
| `--attach` | Pin the released version in the active product without asking. |
| `--skip-checks` | Skip the [pre-release gate](/cli/release#pre-release-gate-lint--tests), lint and tests. For emergencies only. The channel gate still runs. |
| `--no-forge` | Publish to PyPI only. Nothing is pushed to the forge for this version, so the commit and the tag stay on this machine and no snapshot is made. When `origin` cannot be reached, the run warns `could not fetch the tags from origin, checking the local ones only.` and still creates the tag. |
| `--no-pypi` | Publish to the forge only. The version does not exist on PyPI, and a production build cannot install it. |
| `--allow-unfinished` | Release even though the previous version never finished publishing. That version stays broken. |
| `--wait` | When this upload would create a new PyPI project and the [new-project budget](#pypi-new-project-limits) is spent, wait however long it takes instead of stopping. |
| `--neutral` | Gate on the tests in a [neutral app](/cli/feature/test#the-neutral-app), and run them in the active product as a check that does not block. Automatic, without the product's check, when the product does not declare the feature. See [Where the tests run](#where-the-tests-run). |

`--no-forge` and `--no-pypi` ask you to confirm, since the version then exists on one channel only.

---

## What it does

1. **Checks the contract's requirements and the migrations.** The contract it will write, inferred from the source and merged with what the written one keeps, must have no requirement whose version specifier is not PEP 440 (see [Version floors](/cli/feature/contract#version-floors)), and no migration may have a revision id longer than 32 characters (see [Migrations](#migrations)). Before it asks for the version, so a refusal changes nothing.
2. **Checks the channels.** The credentials each channel needs must be set, and the [channel gate](/cli/release#the-channel-gate) proves that the forge and PyPI would accept this exact version. A new PyPI project also checks the [new-project budget](#pypi-new-project-limits).
3. **Builds the frontend bundle**, for a feature with `frontend/package.json` (in the SPLENT toolchain, with its [licences and audit](#licences-and-audit) gated) or `assets/js/webpack.config.js` (legacy mode), in production mode (see [The bundle](#the-bundle)). A build or a gate that fails stops the release with nothing versioned changed. `--skip-checks` does not skip it.
4. **Runs lint and tests**, `ruff` and [`feature:test`](/cli/feature/test), in the app [Where the tests run](#where-the-tests-run) describes, against the bundle just built. A failure stops the release with nothing changed. `--skip-checks` skips this step.
5. **Checks the channels again**, so the verdict acted on is seconds old.
6. **Writes the version** to `[project].version`, and nothing else. A `pyproject.toml` with no version under `[project]` is refused with `error: no version under [project] in <path>, so there is nothing to bump.`
7. **Refreshes the contract** from the source code (see [The contract](#the-contract)) and **stages the bundle**, with `assets/meta` for a feature with `frontend/`, which `.gitignore` keeps out of every other commit.
8. **Commits** every change of the working tree, locally.
9. **Uploads to PyPI.** `dist/`, `build/`, `*.egg-info`, `.pytest_cache`, `__pycache__` and stray `.pyc` files are removed first, so nothing from an earlier build reaches the package.
10. **Publishes on the forge.** It pushes `main`, creates and pushes the tag, and creates the release page. Pushes and fetches never wait for a password prompt and give up after 10 minutes (`error: the push to origin/main did not finish within 10 minutes.`).
11. **Snapshots the tag** in `.splent_cache` (see [The cache snapshot](#the-cache-snapshot)).
12. **Asks the marketplace index to rebuild**, best effort, since the release is already done.
13. **Offers to attach** the new version to the active product, defaulting to yes. The product's `pyproject.toml` pins it and `splent.manifest.json` records it as `declared`.

If a step after the upload fails, the run says the channels have diverged and prints the [`release:resume`](/cli/release/resume) command that finishes the job without bumping the version.

### Where the tests run
{: #where-the-tests-run }

The gate runs the tests of the working copy being released. Where depends on the active product.

| The active product | Without `--neutral` | With `--neutral` |
|--------------------|---------------------|------------------|
| declares the feature | In the product's app. A failure stops the release | In a neutral app, which gates the release. Then in the product's app, as a check that never stops it |
| does not declare it | In a neutral app, which gates the release | The same |

The [neutral app](/cli/feature/test#the-neutral-app) holds the framework, the feature, the newest releases of what it requires and of what its tests import, the platform every product has (a session store, the accounts, a theme) and their default configuration, and nothing of the product but its test database. So a feature of the catalogue that the product does not use can be released from it, and a template, an error handler or a setting of the product no longer stops the release of a feature other products use.

```
  checks   tests...
  splent_feature_card_payments is not declared in my_product, so its tests run in a neutral app.
  Neutral app: the framework, these features and their default configuration.
  Nothing of my_product reaches it but its test database.
    splent_feature_sessions_on_disk    v1.2.0        platform: where the sessions live
    splent_feature_accounts            v1.22.0       platform: who is signed in
    splent_feature_my_theme            v0.14.0       platform: the shells and the error pages
    splent_feature_shop                v0.5.0        required by card_payments
    splent_feature_card_payments       working copy  under test
  ...
  checks   tests OK
```

With `--neutral` and a product that declares the feature, the product's run comes after a pass in the neutral app. When it fails, the release goes on and says what to look at before the product pins the new version.

```
  checks   tests in my_first_app too, as a check that does not block...
  warning: the tests of splent_feature_gallery pass in the neutral app and fail in my_first_app.
           The release goes on: the difference is my_first_app's (a template, a setting,
           an error handler of its own, the versions it pins). Look at my_first_app before it
           pins this release.
  checks   tests OK
```

The neutral app needs a running product all the same: the tests run in its web container, against its test database. A Python package the feature needs and the product's image lacks is installed for the run only, in a virtual environment of the run's own, so a new feature passes the gate before any product pins it.

### Choosing the version

The wizard and `--bump` start from the highest version among the forge's tags, the local clone's tags and `pyproject.toml`. When none of them knows a version, they start from `v0.0.0` and offer `v0.0.1`, `v0.1.0` and `v1.0.0`. When the forge cannot be asked and nothing local knows a version, the command refuses rather than guess. The wizard's `cancel` stops at once, and `Proceed?` asks before anything irreversible.

### Parameters
{: #parameters }

Once the version is known, and before anything is bumped, the release compares the feature's [`[tool.splent.config_schema]`](/foundations/feature-settings#typed-parameters) with the one in `pyproject.toml` at the latest `vX.Y.Z` tag of its repository. A change that breaks a product that sets a parameter needs a major version, or a minor one below 1.0.0.

| Change | Breaks a product |
|--------|------------------|
| A key removed | Yes |
| A type, or the items of a list or a map, changed | Yes |
| A choice dropped, choices added to a list that had none | Yes |
| `min` raised, `max` lowered | Yes |
| A pattern added or changed | Yes |
| A key made `required` | Yes |
| A key added, a range widened, a choice added, a default, label or help changed | No |

```
  error: since v1.4.0 the parameters of splent_feature_gallery changed in a way that breaks a product that sets them:
     GALLERY_VIEW no longer accepts mosaic
     v1.5.0 keeps the major version of v1.4.0. Release it with --bump major, or keep the old declaration compatible.
  Nothing was changed. No version bump, no commit, no tag, no release.
```

A feature never tagged has nothing to compare. The [dry run](#dry-run) reports the same under `Parameters`.

### Migrations
{: #migrations }

A database records each migration it applies in `alembic_version.version_num`, a `varchar(32)`. The upgrade to a longer revision id runs the migration and then cannot record it, and MariaDB does not roll the new tables back, so no product could apply the release: the next upgrade finds the tables and stops. The release reads the `revision` of every script under `migrations/versions`, without importing it, and refuses one longer than 32 characters before it asks for the version (CLI 1.49 and later). [`feature:contract`](/cli/feature/contract#special-cases) refuses it too.

```
  error: these revision ids are longer than the 32 characters alembic_version.version_num holds, so the release did not start:
    notes0011_entries_handed_over_all.py: 'notes0011_entries_handed_over_all' is 33 characters
  The upgrade would run the migration and then fail to record it.
  Shorten the revision id, and every down_revision that names it.
  Nothing was changed. No version bump, no commit, no tag, no release.
```

The [dry run](#dry-run) reports the same under `Migrations`.

### Feature reference
{: #feature-reference }

The namespace and the name are each a single path component, made of letters, digits, `_`, `-` and `.`. A reference with a path in it, such as `../x` or an absolute path, is refused. [`release:resume`](/cli/release/resume) applies the same rule.

```
  error: '../x' is not a valid feature reference.
  Use namespace/name or name, for example splent-io/splent_feature_notes.
```

### The contract

Right after the version is written, the release rewrites `[tool.splent.contract]` from the feature's source, with the same code as [`feature:contract --write`](/cli/feature/contract). [What is scanned](/cli/feature/contract#what-is-scanned) lists every field and where it comes from. Tests are left out of the scan.

The rewrite keeps `description`, `category`, `tags`, `env`, `requires.features_manual`, `provides.routes_manual` and every section below the contract, such as `[tool.splent.config]`. Products and [`product:validate`](/cli/product/validate) read the released contract. A `pyproject.toml` that is not valid TOML stops the command.

A feature with `frontend/` also gets `[tool.splent.contract.frontend]`, a compact projection of the `assets/meta/manifest.json` the release just built, so a tag says what its bundle ships without Node, network or wheel. It is never edited by hand: a rewrite without a manifest to project, in a clone that built nothing yet, keeps the one written.

```toml
[tool.splent.contract.frontend]
entries  = ["my_feature"]
peers    = {}
shell    = {}
provides = {}
consumes = {}
csp      = {}
bundled  = { "@kurkle/color" = "0.3.4 MIT", "chart.js" = "4.5.1 MIT", "webpack" = "5.112.2 MIT" }
manifest_sha256 = "…"
```

```
<path> is not valid TOML (<error>), so the contract was not rewritten. Fix the file and run the command again.
```

### The bundle
{: #the-bundle }

Every channel installs what the tag holds. The [cache snapshot](#the-cache-snapshot) is a clone of it, a production image that does not find the version on PyPI builds it from the tag with `git+`, and the wheel is built from the same tree. `assets/dist` is gitignored, so a tag without the bundle in its commit served no bundle from a snapshot, the forge CI or a `git+` image, and development hid it by serving the file from the working copy at the workspace root. The release therefore builds the bundle and commits it with the code.

1. **Before the tests**, it runs [`feature:compile <feature> --release`](/cli/feature/compile) with the same CLI. webpack runs in the active product's web container, also when you release from the host, in production mode (minified, no source maps unless the feature's `webpack.config.js` asks for them), into an emptied `assets/dist`, so nothing an earlier build left there ships.
2. **Before the commit**, it adds every file of `assets/dist` to the release commit with `git add -f`. A file the build no longer writes, such as an old source map, is removed from the commit. So the tag, the sdist, the wheel and the snapshot carry the same bundle.

A feature with `frontend/package.json` builds in the SPLENT toolchain instead, and needs no product (see [A feature with `frontend/`](#a-feature-with-frontend)). A feature with neither file has no bundle and skips both. For a legacy one, a bundle that cannot be built stops the release:

```
  error: the frontend bundle of splent_io/splent_feature_notes was not built: feature:compile --release failed.
     ERROR in ./scripts.js
     Module not found: Error: Can't resolve 'mustache'
  The release tags the bundle with the code, so it does not go on without one.
  webpack runs in the product's web container (splent product:up --dev starts it).
  Try the build on its own with: splent feature:compile splent_io/splent_feature_notes --release
  No version bump, no commit, no tag, no release.
```

The same refusal names a web container that is not running, a build that took more than 10 minutes, and a build that wrote no `.js` to `assets/dist`. When something rewrites `assets/dist` between the build and the commit, such as a `feature:compile --watch` of the same working copy, the commit would carry another bundle, and the release stops there, with the version bumped but not committed:

```
  error: assets/dist changed after the release built it, so the release commit would carry another bundle.
  Stop whatever rebuilds it (feature:compile --watch) and release again.
  The version was bumped but not committed.
```

Once a release has committed the bundle, git tracks it, so a development build of the working copy shows it modified until the next release builds it again.

#### A feature with `frontend/`
{: #a-feature-with-frontend }

The bundle of a feature that declares its dependencies in [`frontend/package.json`](/cli/feature/compile#a-feature-with-frontend) is built in the SPLENT toolchain image, the same steps whether the release starts in the CLI's container or on the host:

1. **Dependencies**, with the network: `npm ci --omit=peer --ignore-scripts` from the lock, into a fresh `frontend/node_modules`, `npm audit --omit=dev --omit=peer`, and every wheel `splent.vendored` fetches, again, with `pip download`, each checked against its sha256 (see [Vendored wheels](/cli/feature/compile#vendored-wheels)).
2. **Build**, without the network (`--network none`): production mode, into an emptied `assets/dist` and `assets/meta`, with `frontend/` and `src/` read-only. It lints the feature's own code first, and a global of the page it never declared stops it (see [Globals of the page](/cli/feature/compile#globals-of-the-page)).
3. **Gates**, in the CLI: the manifest matches the files (as [`feature:compile --verify`](/cli/feature/compile#verify)), the [licences](#licences-and-audit) of what the bundle ships and the audit. Then `assets/meta/sbom.cdx.json`, a CycloneDX 1.5 SBOM of the bundle for the version being released.

Any of it that fails stops the release before anything versioned changes:

```
  bundle   building assets/dist in production mode, in the SPLENT toolchain...
  error: licence: tinymce 8.9.1 is GPL-2.0-or-later, which a LGPL-3.0-or-later feature cannot ship
  error: the frontend bundle of splent_io/splent_feature_my_feature was not built: its gates did not pass.
  The release tags the bundle with the code, so it does not go on without one.
  It builds in the SPLENT toolchain image, from frontend/ (Docker runs it).
  Try the build on its own with: splent feature:compile splent_io/splent_feature_my_feature --release
  No version bump, no commit, no tag, no release.
```

The tests then run against that bundle, and the release commit carries `assets/dist` and `assets/meta`, the manifest, `third_party.json` and the SBOM, so the tag, the sdist, the wheel and the snapshot hold the same bytes, the licences of what they ship with them. The build is reproducible: the same sources, lock and toolchain write the same files. Before the commit the manifest is checked against the files again.

The wheel carries `assets/dist` (no `.map`), `assets/meta` and the sources of `assets/js`, and the sdist also `frontend/package.json` and the lock. A file of the feature's own that `MANIFEST.in` does not take goes in `[tool.setuptools.package-data]`.

#### Licences and audit
{: #licences-and-audit }

What a bundle may ship depends on the licence the feature declares in `[project].license`, since the bundle is combined with the feature's code. The gate reads the licence of every package in `assets/meta/third_party.json`, the packages webpack put in the bundle as their own `package.json` says, the toolchain's runtime included, and of what `splent.vendored` declares.

| A package under | LGPL-3.0-or-later feature (any other licence takes this column) | GPL-3.0-or-later feature | AGPL-3.0 feature |
|---|---|---|---|
| MIT, ISC, BSD-2/3-Clause, 0BSD, Apache-2.0, Zlib, CC0-1.0, Unlicense, BlueOak-1.0.0, Python-2.0 | ships | ships | ships |
| MPL-2.0, LGPL-2.1, LGPL-3.0 | ships | ships | ships |
| GPL-2.0-or-later, GPL-3.0 | **stops** | ships | ships |
| GPL-2.0-only | **stops** | **stops** | **stops** |
| AGPL-3.0 | **stops** | warns | ships |
| OFL-1.1 (fonts), CC-BY-4.0 (icons, data), LPPL-1.3c (LaTeX packages) | warns | warns | warns |
| No licence, `UNLICENSED`, `SEE LICENSE IN …`, one the gate does not know | **stops** | **stops** | **stops** |

An SPDX `OR` takes the best of its options, so `(MIT OR GPL-3.0-or-later)` ships as MIT, and an `AND` the worst. A package published without its licence file gets the one the feature keeps for it in `frontend/`, named in [`splent.licenseTexts`](/cli/feature/compile#a-feature-with-frontend), so `third_party.json` carries its terms. A package that would stop the release ships when `splent.licenseExceptions` in `frontend/package.json` names it with a reason and an expiry that has not passed. The release warns from 30 days before it, and once it has passed the exception lets nothing through:

```json
"splent": {
  "licenseExceptions": [
    { "package": "some-editor", "reason": "replaced by Markdown in the next major", "expires": "2027-03-31" }
  ]
}
```

`npm audit` over the lock stops the release on a critical vulnerability and warns on a high one. An audit that cannot reach the registry stops it too, since the release cannot say what it ships.

### The cache snapshot
{: #the-cache-snapshot }

The snapshot is a clone of the tag from `origin`, at `<workspace>/.splent_cache/features/<namespace>/<feature_name>@<version>/`, and it is read-only. When the forge is off, there is no tag on the remote and no snapshot, and the line says why.

```
  snapshot SKIPPED, v1.2.7 is local only (--no-forge)
  snapshot SKIPPED, v1.2.7 is local only (this package does not publish to the forge)
```

An existing clone of that tag is reused. Anything else at that path stops the run, and so does a tag that is not a single path component (`<feature>@<tag> is not a valid snapshot name inside <cache>`).

```
  error: <path> already exists and is not a clone of <tag>.
  It was left untouched. Move it aside or remove it, then run splent release:resume <feature>
```

---

## Dry run
{: #dry-run }

`--dry-run` goes through every step before the first irreversible one, then prints what a real run would do and every reason it would be refused today. It needs no credentials, and no selected product unless the feature has a legacy [bundle](#the-bundle) to build.

```bash
splent feature:release splent-io/splent_feature_notes --dry-run --bump major
```

What it checks, in the order a real release does it.

1. **Version.** From `<version>`, `--bump` or the wizard, which needs a terminal.
2. **Git.** Whether the feature is a repository of its own, its `origin`, the uncommitted changes the commit would include, and a local tag that already exists.
3. **[Channel gate](/cli/release#the-channel-gate).** The same read-only calls. Without a credential it still tells whether the repository exists on the forge and whether the PyPI name is free.
4. **Frontend bundle.** For a feature with a webpack config, whether the product's web container is there to [build the bundle](#the-bundle) in. Nothing is built, since the build rewrites `assets/dist`. No container, or no product selected, is a refusal. For a feature with `frontend/`, whether the toolchain image is there (it is built if not); the bundle itself is built in step 8.
5. **Lint and tests.** Both run even when the first fails, the tests where [Where the tests run](#where-the-tests-run) says, `--neutral` included. `--skip-checks` skips them.
6. **Migrations.** Every revision id against the 32 characters `version_num` holds, see [Migrations](#migrations). A longer one is a refusal.
7. **Parameters.** The schema against the latest release tag, see [Parameters](#parameters). A breaking change without the bump it needs is a refusal.
8. **Package.** Built from a temporary copy with the new version and contract. Its metadata is checked against the expected name and version, and `twine check` runs when twine is installed. For a feature with `frontend/`, the copy is made under `.splent_cache/tmp` in the workspace, where the toolchain can mount it, and the bundle is built and gated there first, as a real release does it ([A feature with `frontend/`](#a-feature-with-frontend)): `npm ci`, `npm audit`, the production build, the manifest and the licences. Each package the bundle would ship is listed with its licence, and the package is built with the bundle and its `assets/meta`.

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
    - the repository has no 'origin' remote
    - forge: SPLENT_FORGE_TOKEN is not set
    - pypi: PyPI credentials are not set
```

Without a selected product the plan leaves out the attach step. An unfinished previous release and a version that is not MAJOR.MINOR.PATCH are listed among the refusals. It exits 0 when a real release would go through (`Ready. The same command without --dry-run would release v1.0.0.`) and 1 otherwise. Git is only read, with `--no-optional-locks`, and ruff, pytest and Python leave no caches or bytecode behind.

---

## A PyPI name of your own
{: #a-pypi-name-of-your-own }

The PyPI project is `[project].name` in the feature's `pyproject.toml`, normally the directory name. To publish your own version of a feature whose name is taken on PyPI, give it another `[project].name`, such as `splent-feature-notes-alice`. The import package stays `splent_io.splent_feature_notes`, and products still call the feature `splent_feature_notes`.

The release uploads under that name, and the release page shows it in its install line. [`feature:attach`](/cli/feature/attach) records it in the product's `[tool.splent.distributions]`, where [`feature:pip-install`](/cli/feature/pip-install) and `product:build` read it. The forge repository is whatever `origin` points at, so it can live in your own namespace.

## PyPI new-project limits
{: #pypi-new-project-limits }

A feature's first release creates its PyPI project, and PyPI limits how many projects an account creates (20 per hour). SPLENT counts its creations in `<WORKING_DIR>/.splent/pypi_creations.json` and stops two short of the limit. When the window reopens within 65 minutes, the release waits with a countdown. A longer wait, such as the daily limit of a PyPI organization, stops the release before anything changes and says when to come back.

```
  pypi     splent_feature_tags would be a NEW project on PyPI, and 8 new projects were created in the PyPI organization splent-io in the last day, and SPLENT stops at 8 (PyPI allows 10 per day).
  error: PyPI would refuse creating splent_feature_tags now (HTTP 429, too many new projects).
  New projects are allowed again at 2026-09-30 17:42:10 UTC, in 6 h 12 min.
  Nothing was changed. No version bump, no commit, no tag, no release. Run the same release command again after that time.
  Retrying earlier only earns another refusal. Pass --wait to wait here instead.
```

A new version of an existing project never waits. If PyPI still refuses a creation at upload time, the upload is retried once, after the wait PyPI announces. [PyPI new-project limits](/cli/release#pypi-new-project-limits) has the exact limits and the settings that tune them.

---

## Special cases

- **No terminal to ask in** (CI, a pipe). The attach step prints `splent feature:attach <ref> <tag>` instead of asking, and the run exits 0.
- **The forge is off** (`--no-forge`, or a package whose [declared channels](/cli/release#declaring-channels) leave out `forge`). The attach step is skipped, since `feature:attach` clones the tag from the forge, and `--attach` is ignored with a warning. With `--no-forge` the command prints the `feature:attach` to run once `splent release:resume <feature>` has pushed the tag.
- **No product selected.** A real release stops with `No product selected. Run: splent product:select <name>`.
- **A requirement whose specifier is not PEP 440** (`notes>=soon`). A real release stops before it asks for the version, with `error: these requirements of the contract are not valid, so the release did not start:` and the requirement, and changes nothing. The dry run reports it in its contract step.

## Requirements

- The feature is editable, at the workspace root. Run [`feature:unlock`](/cli/feature/unlock) on a pinned one first.
- A selected product (`SPLENT_APP`), except for `--dry-run`.
- PyPI credentials, `TWINE_USERNAME` and `TWINE_PASSWORD` (or `PYPI_USERNAME` and `PYPI_PASSWORD`).
- `SPLENT_FORGE_TOKEN` to push, tag and create the release (`GITHUB_TOKEN` is read as a fallback).

No other account or login is needed. The tag is the publication.

## See also

- [`feature:contract`](/cli/feature/contract). Infer or update the contract on its own
- [`feature:attach`](/cli/feature/attach). Pin a released version in a product
- [`release:resume`](/cli/release/resume). Finish a release that stopped halfway
- [Release](/cli/release). The pipeline and the gates every release shares
- [Feature contract](/foundations/sources-of-truth/pyproject#in-a-feature). The contract format
