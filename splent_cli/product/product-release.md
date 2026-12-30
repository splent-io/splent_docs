---
layout: default
title: product:release
parent: Product Release & Deploy
grand_parent: SPLENT CLI
permalink: /cli/product/release
nav_order: 3
---

# product:release
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:release` publishes a new version of your product: the package to PyPI, the tag and a release page to the forge, and the image to your [registries](#image-registries). A clone of the tag then deploys with `docker compose` alone.

```bash
splent product:release
```

```
  Current version: v1.0.3

  Bump type:
    [1] patch  v1.0.4   bug fixes, no new features
    [2] minor  v1.1.0   new features, backward compatible
    [3] major  v2.0.0   breaking changes
    [4] cancel

  Choice: 1

  Will release as v1.0.4
  Proceed? [y/N]: y

  Release gate (channels)
  forge    ready, my-org/my_first_app accepts push, tag and release as drorganvidez
  pypi     ready, credentials accepted, my_first_app exists so this is a new version
  docker   ready, credentials accepted for git.splent.io/my-org/my_first_app

  ...
  version  1.0.4 written to pyproject.toml
  ...
  lock     45 third-party package(s) pinned in docker/requirements.lock
  commit   changes committed locally
  pypi     upload complete
  push     origin/main updated
  tag      v1.0.4 pushed to origin
  forge    release created https://git.splent.io/my-org/my_first_app/releases/tag/v1.0.4
  docker   git.splent.io/my-org/my_first_app:1.0.4, git.splent.io/my-org/my_first_app:stable
  docker   push complete
  my_first_app v1.0.4 released.
```

See [Build, deploy and release](/foundations/build-deploy-release) for how it differs from [`product:build`](/cli/product/build) and [`product:deploy`](/cli/product/deploy).

## What a release does

<figure class="splent-figure">
<svg viewBox="0 0 760 392" role="img" aria-labelledby="pr-fig-title">
  <title id="pr-fig-title">The steps of a product release and its three channels, in order</title>
  <defs>
    <marker id="pr-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="751" y="24" text-anchor="end" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">CHECKS, NOTHING CHANGES</text>
  <g text-anchor="middle">
    <rect x="20" y="36" width="164" height="66" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="102" y="64" font-size="13" font-weight="600" fill="var(--fg-strong)">Guards</text>
    <text x="102" y="84" font-size="12" fill="var(--fg-muted)">pinned, deployable</text>
    <rect x="209" y="36" width="164" height="66" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="291" y="64" font-size="13" font-weight="600" fill="var(--fg-strong)">Credentials</text>
    <text x="291" y="84" font-size="12" fill="var(--fg-muted)">set in the environment</text>
    <rect x="398" y="36" width="164" height="66" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="480" y="64" font-size="13" font-weight="600" fill="var(--fg-strong)">Channel gate</text>
    <text x="480" y="84" font-size="12" fill="var(--fg-muted)">then lint and tests</text>
    <rect x="587" y="36" width="164" height="66" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="669" y="64" font-size="13" font-weight="600" fill="var(--fg-strong)">Channel gate again</text>
    <text x="669" y="84" font-size="12" fill="var(--fg-muted)">the one that counts</text>
  </g>
  <line x1="186" y1="69" x2="205" y2="69" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pr-arrow)"/>
  <line x1="375" y1="69" x2="394" y2="69" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pr-arrow)"/>
  <line x1="564" y1="69" x2="583" y2="69" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pr-arrow)"/>
  <path d="M 669 104 V 122 H 132 V 148" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pr-arrow)"/>

  <text x="744" y="144" text-anchor="end" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">ON THIS MACHINE</text>
  <g text-anchor="middle">
    <rect x="20" y="152" width="224" height="66" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="132" y="180" font-size="13" font-weight="600" fill="var(--fg-strong)">Bump the version</text>
    <text x="132" y="200" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">[project].version</text>
    <rect x="270" y="152" width="224" height="66" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="382" y="180" font-size="13" font-weight="600" fill="var(--fg-strong)">Write the bundle</text>
    <text x="382" y="200" font-size="12" fill="var(--fg-muted)">deploy/, the pins, the lock</text>
    <rect x="520" y="152" width="224" height="66" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="632" y="180" font-size="13" font-weight="600" fill="var(--fg-strong)">Commit</text>
    <text x="632" y="200" font-size="12" fill="var(--fg-muted)">the release commit</text>
  </g>
  <line x1="246" y1="185" x2="266" y2="185" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pr-arrow)"/>
  <line x1="496" y1="185" x2="516" y2="185" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pr-arrow)"/>
  <path d="M 632 220 V 240 H 132 V 266" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pr-arrow)"/>

  <text x="744" y="262" text-anchor="end" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">CHANNELS, IN THIS ORDER</text>
  <g text-anchor="middle">
    <rect x="20" y="270" width="224" height="72" rx="12" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="132" y="300" font-size="14" font-weight="600" fill="var(--fg-strong)">PyPI</text>
    <text x="132" y="322" font-size="12" fill="var(--fg-muted)">the package, permanent</text>
    <rect x="270" y="270" width="224" height="72" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="382" y="300" font-size="14" font-weight="600" fill="var(--fg-strong)">Forge</text>
    <text x="382" y="322" font-size="12" fill="var(--fg-muted)">push main, tag, release page</text>
    <rect x="520" y="270" width="224" height="72" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="632" y="300" font-size="14" font-weight="600" fill="var(--fg-strong)">Image registries</text>
    <text x="632" y="322" font-size="12" fill="var(--fg-muted)">the version and stable tags</text>
  </g>
  <line x1="246" y1="306" x2="266" y2="306" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pr-arrow)"/>
  <line x1="496" y1="306" x2="516" y2="306" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pr-arrow)"/>

  <text x="20" y="374" font-size="12" fill="var(--fg-muted)">A failure after PyPI leaves the channels diverged, and <tspan font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">release:resume</tspan> finishes them without a new bump.</text>
</svg>
</figure>

Nothing changes until the second channel gate passes. PyPI goes first because a PyPI version can never be replaced.

### The release commit
{: #the-release-commit }

The release writes what [`product:build`](/cli/product/build#what-it-writes) writes, for the new version, and commits it with the bump. Files that were untracked when the release started stay out.

| What | Detail |
|------|--------|
| `deploy/` | The bundle. With an image, it runs `<registry>/<org>/<product>:stable` from the first release on |
| [`[tool.splent.runtime]`](/cli/product/build#toolsplentruntime-in-pyprojecttoml) | The framework and CLI the image installs |
| `splent.contracts.json`, `docker/spl/`, `docker/frontend.lock.json` | What the image reads and checks |
| [`docker/requirements.lock`](/cli/product/build#dockerrequirementslock) | Resolved afresh, so each release picks up PyPI's fixes. Left as it is with `--no-docker` |

### The image
{: #the-image }

The [image of `product:build`](/cli/product/build#docker-image), built from the commit at `HEAD`. A file git does not track never reaches it, and no `.env` file but the `*.example` templates does.

---

## Releasing while you develop
{: #development-checkout }

A release takes what is committed. When your checkout lists features with no version and `HEAD` pins them all, release as usual.

```
  checkout my_app has editable features, so this works from what HEAD holds (3f2a91c08b1d).
```

Your uncommitted changes stay in your checkout and out of the release. Afterwards the checkout moves forward to the release commit and keeps your `pyproject.toml`, with the new version in it. If it cannot move, because you changed a file the release changed too, it stays as it was and the release tells you what to run.

A setting in your `pyproject.toml` that `HEAD` does not have stays out too, with a warning. Commit it if production needs it.

The release's tests run in your development stack, your working copies included. The CI tests the pinned releases.

---

## Releasing in an emergency

```bash
splent product:release v1.0.5 --skip-checks
splent product:release v1.0.5 --skip-ui-audit
```

`--skip-checks` skips lint and tests. The guards and the channel gate still run.

`--skip-ui-audit` leaves out only the [`product:ui-audit`](/cli/product/ui-audit) that ends the tests of a product with `[tool.splent.ui_audit]`.

---

## Finishing a release that stopped

When a step after the PyPI upload fails, the release prints the command that finishes the rest, without a new bump.

```
  The channels have DIVERGED for this version. Finish it, without bumping the version, with
    splent release:resume product:my_first_app
```

Run it as printed, with the `--no-pypi`, `--no-forge` or `--no-docker` it carries. Until then, the gate refuses a new release of the product. `--allow-unfinished` releases anyway.

---

## Waiting out PyPI's new-project limit
{: #pypi-new-project-limits }

```bash
splent product:release --wait
```

PyPI limits how many projects you create per hour, and the first release of a product creates one. When the limit is spent, the release waits up to about an hour, or stops before changing anything and says when to come back. `--wait` waits however long it takes. See [PyPI new-project limits](/cli/release#pypi-new-project-limits).

---

## Fixing a refused release

Two guards run first, and a refusal leaves the product as it was.

### Every feature must be pinned
{: #feature-pinning-guard }

```
  Cannot release: the following features are editable (no version pinned):

    - splent-io/splent_feature_notes  (in [tool.splent].features)

  A product release must be reproducible. Pin all features first:
    splent feature:release <feature>
    splent feature:attach <feature> <version>
```

This covers `features`, `features_dev` and `features_prod`, and refuses only when `HEAD` has editable features (see [Releasing while you develop](#development-checkout)). Release the feature and pin it with [`feature:attach`](/cli/feature/attach), or pin every editable one with [`feature:pin`](/cli/feature/pin).

### A clone must be able to deploy
{: #deployable-guard }

Each refusal starts with `Cannot release` and says what to do.

| Fails when | Fix |
|------------|-----|
| The product does not pass the [checks of `product:build`](/cli/product/build#pre-flight-checks) | Fix what they report |
| A pinned feature is not in `.splent_cache` or not linked in `<product>/features/` | Run `splent product:resolve` |
| PyPI does not serve the workspace's framework or the running CLI | Release it first |
| `docker/Dockerfile.<product>.prod` cannot build from the repository | Run `splent product:sync-template <product> --docker` and commit it |
| `.gitignore` matches `deploy/`, `docker/requirements.lock`, `docker/frontend.lock.json`, `splent.contracts.json` or `docker/spl/` | Remove the rules that match |

It also warns, without refusing, about each image the release would deploy by a tag or `latest` instead of a digest. A newer release of the feature often pins it. [`feature:outdated`](/cli/feature/outdated) shows it and [`product:upgrade`](/cli/product/upgrade) takes it. [`check:images`](/cli/check/images) lists the same at any time.

---

## Image registries
{: #image-registries }

```toml
[tool.splent.release]
registries = ["forge"]
mirrors = ["dockerhub"]
```

The image goes to every registry in `registries`, `forge` by default, and to the `mirrors` it can reach. See [release channels](/cli/release#declaring-channels).

| Name | Image | Tags | Login |
|------|-------|------|-------|
| `forge` | In the registry of the host where the product's repository is, its `origin`. See the table below | `<version>`, `stable` | Your user and token of that host |
| `dockerhub` | `<DOCKERHUB_USERNAME>/<product>` | `<version>`, `stable`, `latest` | `DOCKERHUB_USERNAME` and `DOCKERHUB_PASSWORD` |

| `origin` is on | Image |
|----------------|-------|
| git.splent.io, or another Forgejo | `<host>/<org>/<product>` |
| github.com | `ghcr.io/<org>/<product>` |
| gitlab.com | `registry.gitlab.com/<org>/<repository>`, and `/<product>` after it when the two names differ |
| A GitLab of your own | The same on `registry.<host>`, or on the [`registry`](/foundations/feature-sources#hosts-that-need-more-detail) you set for it |

{: .note }
> GitHub creates the image of a new product as private. Make the package public in its settings, or log the server into ghcr.io, so it can download it.

| In | When it fails |
|----|---------------|
| `registries` | The [channel gate](/cli/release#the-channel-gate) blocks the release until it accepts the credentials and does not hold `<version>` yet |
| `mirrors` | It is left out with a warning and the release goes on |

The token needs the package write scope, `write:package` on Forgejo, `write:packages` on GitHub and `write_registry` on GitLab (see [the forge token](/cli/env/tokens#the-forge-token)).

```
  docker   blocked, git.splent.io rejected the credentials (HTTP 401)
           SPLENT_FORGE_TOKEN is invalid, expired or lacks the package scope. Run 'splent env:tokens' for instructions on obtaining tokens.
```

### The stable tag
{: #the-stable-tag }

`stable` moves only when a release publishes. The deploy bundle runs that tag by default, through [`SPLENT_IMAGE`](/cli/product/deploy#running-a-published-image) in `deploy/.env`.

---

## Publishing to an official repository
{: #official-repository }

When your product's public home is not the forge, a release can reach it too.

```toml
[tool.splent.release.source_mirror]
url = "https://github.com/org/repo"
branches = ["main", "develop"]
```

Before it pushes the image, the release moves those branches to the commit of its tag, pushes the tag and creates the release there. `branches` is `main` when you leave it out.

The push goes over SSH. When that host does not take your machine's key, it goes over HTTPS with `SPLENT_SOURCE_MIRROR_TOKEN`, or with [the token you set for that host](/cli/env/tokens).

A branch only moves forward. The [channel gate](/cli/release#the-channel-gate) blocks the release when a branch there has commits your repository lacks. Bring them in.

```bash
git fetch git@github.com:org/repo.git main
git merge FETCH_HEAD
```

Use `git merge -s ours FETCH_HEAD` when your repository's tree is the one that stands.

If that repository is down, leave it out and finish it later.

```bash
splent product:release --no-mirror
splent release:resume product:<product>
```

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `VERSION` | The version to release, such as `v1.2.1`. Without it the wizard asks |
| `--product NAME` | Release this product, and run its tests, instead of the selected one |
| `--skip-checks` | Skip lint and tests |
| `--skip-ui-audit` | Leave out the UI audit of the tests. Lint and every test still run |
| `--no-pypi` | Leave this version off PyPI for good. Asks you to confirm |
| `--no-forge` | Leave this version off the forge for good. Asks you to confirm. The commit and the tag stay on your machine |
| `--no-docker` | Build and push no image. The bundle of that version builds its image from the repository |
| `--no-mirror` | Do not publish to the [official repository](#official-repository) now |
| `--allow-unfinished` | Release even though the previous version never finished publishing |
| `--wait` | Wait however long PyPI's new-project limit takes |

It needs a selected product (`SPLENT_APP`) or `--product`, and Docker unless `--no-docker`.

### Credentials

| Variable | Needed | Description |
|----------|--------|-------------|
| `TWINE_USERNAME` or `PYPI_USERNAME` | Unless `--no-pypi` | PyPI user |
| `TWINE_PASSWORD` or `PYPI_PASSWORD` | Unless `--no-pypi` | PyPI API token |
| The token of the product's host | Unless `--no-forge`, and for the image while `forge` is a registry | `SPLENT_FORGE_TOKEN` on git.splent.io, `GITHUB_TOKEN` on github.com, `GITLAB_TOKEN` on gitlab.com. [Any other host](/foundations/feature-sources#tokens-for-each-host) has its own |
| The user of that host | No | `SPLENT_FORGE_USER`, `GITHUB_USER` or `GITLAB_USER` |
| `DOCKERHUB_USERNAME`, `DOCKERHUB_PASSWORD` | When `dockerhub` is a registry | Docker Hub login. A mirror without them is left out |

Check them before you release with `splent check:forge` and `splent check:pypi`.

### Errors

| Message | What to do |
|---------|------------|
| `Missing required environment variables` | Set the [credentials](#credentials) it lists |
| `no version under [project]` | Add `version` under `[project]` in `pyproject.toml` |
| `registries is empty`, or an unknown registry | Remove the key, or name `forge` or `dockerhub` |
| `the image's build stage did not build` | Nothing was committed. Undo the bump in `pyproject.toml`, or release again |
| `production Dockerfile not found` | Run `splent product:sync-template` |
| `could not log into <registry>`, `the push to <registry> failed` | Fix its credentials, then run `release:resume` |
| `mirror   blocked` | Follow what it says. Nothing has changed yet |
| `this product lives in <repository>, and its deploy/ runs <image>` | The repository is a copy that still deploys the original. Run the two commands it prints and release again. Nothing has changed yet |
| `origin is the product's source mirror` | The checkout was cloned from the [official repository](#official-repository). Point `origin` at the product's repository on the forge |
| `<tag> on <url>` and `DIVERGED` | Fix what it names, then run [`release:resume`](/cli/release/resume) |

A push or fetch never waits for a password and gives up after 10 minutes.
