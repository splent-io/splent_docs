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

Publishes a version of the product. It bumps the version, commits the deploy bundle written for that version, and publishes the package to PyPI, the tag and a release page to the forge, and the production image to the product's [image registries](#image-registries). A clone of the tag deploys with `docker compose` alone.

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
<figcaption>Nothing changes until the second gate passes. PyPI goes first because a PyPI version can never be replaced.</figcaption>
</figure>

{: .note }
> [Build, deploy and release](/foundations/build-deploy-release) tells this command apart from `product:build` and `product:deploy`.

---

## Example

```bash
splent product:release
```

```
  validate UVL configuration is satisfiable
  contract no conflicts detected
  features  all 7 feature(s) versioned and on PyPI
  Reading the current version...
  Current version: v1.0.3

  Bump type:
    [1] patch  v1.0.4   bug fixes, no new features
    [2] minor  v1.1.0   new features, backward compatible
    [3] major  v2.0.0   breaking changes
    [4] cancel

  Choice: 1

  Will release as v1.0.4
  Proceed? [y/N]: y

  Releasing my_first_app v1.0.4

  Release gate (channels)
  forge    ready, my-org/my_first_app accepts push, tag and release as drorganvidez
  pypi     ready, credentials accepted, my_first_app exists so this is a new version
  docker   ready, credentials accepted for git.splent.io/my-org/my_first_app

  Pre-release checks (lint + tests)
  checks   ruff (lint + format)...
  checks   lint OK
  checks   tests...
  ...
  checks   tests OK

  Re-checking the channels, right before publishing
  forge    ready, my-org/my_first_app accepts push, tag and release as drorganvidez
  pypi     ready, credentials accepted, my_first_app exists so this is a new version
  docker   ready, credentials accepted for git.splent.io/my-org/my_first_app

  version  1.0.4 written to pyproject.toml
📦 Generating deploy/.env.example...
✅ Created: /workspace/my_first_app/deploy/.env.example

🐳 Generating deploy/docker-compose.yml...
✅ Created: /workspace/my_first_app/deploy/docker-compose.yml
✅ Pinned splent_framework 1.20.0, splent_cli 1.36.0, gunicorn >=23,<24 in pyproject.toml [tool.splent.runtime]
✅ Created: /workspace/my_first_app/splent.contracts.json
✅ Staged the UVL model: /workspace/my_first_app/docker/spl/sample_splent_spl/sample_splent_spl.uvl
  lock     resolving the third-party packages...
  lock     45 third-party package(s) pinned in docker/requirements.lock
  commit   changes committed locally
  pypi     building package...
  pypi     uploading...
  pypi     upload complete
  push     origin/main updated
  tag      v1.0.4 created
  tag      v1.0.4 pushed to origin
  forge    release created https://git.splent.io/my-org/my_first_app/releases/tag/v1.0.4
  docker   logging into git.splent.io...
  docker   building image...
  docker   pushing to git.splent.io...
  docker   git.splent.io/my-org/my_first_app:1.0.4, git.splent.io/my-org/my_first_app:stable
  docker   push complete

  index    marketplace index rebuild requested, so this version appears there within a couple of minutes.
  my_first_app v1.0.4 released.
```

Without a version, the wizard offers the next patch, minor and major version. The first three lines are the [deployable guard](#deployable-guard), and `...` stands for the output of [`product:test`](/cli/product/test).

Pass the version to skip the wizard, and `--product` to release another product than the selected one.

```bash
splent product:release v1.0.4
splent product:release v1.0.4 --product other_app
```

## Options

| Option | Description |
|--------|-------------|
| `<version>` | The version to release, such as `v1.2.1`. Without it the semver wizard asks. |
| `--product NAME` | Release this product instead of `SPLENT_APP`. A product must still be selected. |
| `--skip-checks` | Skip lint and tests, for emergencies. The channel gate still runs. |
| `--no-pypi` | Do not publish to PyPI. The product will not exist there for this version. Asks you to confirm. |
| `--no-forge` | Push nothing to the forge. The commit and the tag stay on this machine. Asks you to confirm. `--no-github` means the same. |
| `--no-docker` | Do not build or push the image. A warning says so. |
| `--allow-unfinished` | Release even though the previous version never finished publishing. |
| `--wait` | When PyPI's new-project limit is spent, wait however long it takes. See [PyPI new-project limits](#pypi-new-project-limits). |

---

## What it does

Steps 1 to 5 change nothing, so a refusal there leaves the product as it was.

1. **Guards.** Refuses a product with an editable feature ([pinning guard](#feature-pinning-guard)) or one a clone could not deploy ([deployable guard](#deployable-guard)).
2. **Credentials.** Checks that the variables in [Requirements](#requirements) are set, and lists the missing ones under `Missing required environment variables`. A mirror's are never required.
3. **[Channel gate](/cli/release#the-channel-gate).** Checks that the forge, PyPI and every registry would accept this version. When the upload creates the PyPI project, it checks the [new-project budget](#pypi-new-project-limits) too.
4. **Lint and tests.** `ruff`, then `splent product:test --product <product>`, which runs the features' tests and then the product's own under `tests/`, so the released product is tested even when another one is selected. `--skip-checks` skips this step.
5. **Channel gate again**, with the budget, right before publishing. This pass is the one the release acts on.
6. **Bumps the version.** Only `[project].version` in `pyproject.toml` is written. See [The version bump](/cli/release#the-version-bump).
7. **Writes the deploy bundle, the pins and the lock** for the new version. See [The release commit](#the-release-commit).
8. **Commits** them with the bump. Files that were untracked before the release started stay out.
9. **Uploads the package to PyPI.**
10. **Publishes to the forge.** It pushes `main`, creates and pushes the tag `v<version>`, and creates the release page. See [Pushes and fetches](/cli/release#pushes-and-fetches).
11. **Publishes the image** to every registry. See [The image](#the-image).
12. **Asks the marketplace to rebuild its index**, best effort, after the release is done.

PyPI goes before anything is pushed, because a PyPI version can never be replaced or removed. If a later step fails, the run says the channels have diverged and prints the [`release:resume`](/cli/release/resume) command, which finishes what is missing, image included, without a new bump.

```
    splent release:resume product:my_first_app
```

The command names the product, also one given with `--product`, and carries `--no-pypi`, `--no-forge` and `--no-docker` when the run used them.

### The release commit
{: #the-release-commit }

The release writes the files [`product:build`](/cli/product/build#what-it-writes) writes, from the releases the product pins, and the commit carries them with the version bump.

| What | Detail |
|------|--------|
| `deploy/` | The compose file, `.env.example`, `features/`, `README.md`, and `docker-compose.build.yml` when the image is published |
| [`[tool.splent.runtime]`](/cli/product/build#toolsplentruntime-in-pyprojecttoml) | The framework and CLI the image installs |
| `splent.contracts.json` and `docker/spl/` | The contracts and the UVL model the image reads |
| [`docker/requirements.lock`](/cli/product/build#dockerrequirementslock) | Resolved afresh, so every release picks up the fixes PyPI has and its tag pins exactly what its image runs |

When the release publishes the image, the bundle runs `<registry>/<org>/<product>:stable`, even on the first release, before the tag exists. With `--no-docker` the bundle builds the image from the repository and the lock stays as it is.

### The image
{: #the-image }

The release builds the image once with every tag and pushes it to each registry. It is the build of [`product:build`](/cli/product/build#docker-image), `docker/Dockerfile.<product>.prod` with the product's repository as its only context, run on the commit at `HEAD`, exported with `git archive`. A file git does not track, or a change not committed, never reaches the image, and the pins and the model are not written again, so the image a registry serves is the image a clone of the tag builds.

The image carries no environment file. `Dockerfile.<product>.prod.dockerignore` keeps every `.env` and `.env.*` file out of the build context, except the `*.example` templates in `docker/`, and the builder stage deletes any `docker/.env*` file that still arrives.

### PyPI new-project limits
{: #pypi-new-project-limits }

The first release of a product creates its PyPI project, and PyPI limits project creation on its own, 20 new projects per hour per user. SPLENT stops 2 short of that. When the budget is spent, the release waits with a countdown if the wait is about an hour or less, and otherwise stops before changing anything and says when to come back. `--wait` waits however long it takes. A new version of an existing project never waits. See [PyPI new-project limits](/cli/release#pypi-new-project-limits) for the ledger and its settings.

---

## Guards

Both guards run first, before the credentials are read.

### Feature pinning guard
{: #feature-pinning-guard }

A release must be reproducible, so every feature in `features`, `features_dev` and `features_prod` must be pinned to a version.

```
  Cannot release: the following features are editable (no version pinned):

    - splent-io/splent_feature_notes  (in [tool.splent].features)

  A product release must be reproducible. Pin all features first:
    splent feature:release <feature>
    splent feature:attach <feature> <version>
```

### Deployable guard
{: #deployable-guard }

A clone of the tag has to deploy with `docker compose` alone and build the image the release pushed. The guard refuses, with a `Cannot release` line, what would stop that.

| Check | Fails when |
|-------|------------|
| The product validates | The pre-flight of `product:build` fails for this product. The prod selection must satisfy the UVL model, contracts and refiners must agree, and every pinned feature must be on PyPI or tagged on the forge |
| Pins are resolved | A pinned feature is not in `.splent_cache` or not linked in `<product>/features/`, as for [`product:build`](/cli/product/build#pre-flight-checks) |
| PyPI serves the runtime | PyPI says it does not serve the workspace's framework or the running CLI. When PyPI cannot be asked, the check passes |
| The Dockerfile builds from the repository | `docker/Dockerfile.<product>.prod` copies `splent_framework/` from the workspace or installs `docker/requirements.prod.txt`, so a clone could not build it |
| `.gitignore` keeps nothing out | It matches `deploy/`, `docker/requirements.lock`, `splent.contracts.json` or `docker/spl/` |

```
  Cannot release: the product does not validate (see above).

  Cannot release: the deploy bundle is written from the pinned releases, and these are not resolved in this workspace.
    splent_feature_apikeys@v0.2.1  not in .splent_cache
  Run splent product:resolve and release again.

  Cannot release: PyPI does not serve splent_framework==1.20.0, and the image installs it from there. Release it first.

  Cannot release: docker/Dockerfile.my_first_app.prod comes from an older CLI, it installs docker/requirements.prod.txt, which [tool.splent.runtime] in pyproject.toml replaces. Run splent product:sync-template my_first_app --docker, commit it and release again.

  Cannot release: .gitignore leaves out splent.contracts.json, docker/spl/, which a clone needs to deploy and to build the image. Remove the rules that match them from the product's .gitignore.
```

---

## Image registries
{: #image-registries }

The image goes to the container registries the product lists in `pyproject.toml`, in the table of its [release channels](/cli/release#declaring-channels).

```toml
[tool.splent.release]
registries = ["forge"]       # the default
mirrors = ["dockerhub"]
```

A product that lists none publishes to the forge's registry only.

| Name | Image | Tags | Login |
|------|-------|------|-------|
| `forge` | `<forge host>/<org>/<product>`, in the forge's own registry, with the organization of the `origin` remote lowercased, such as `git.splent.io/my-org/my_first_app` | `<version>`, `stable` | `docker login <forge host>` with `SPLENT_FORGE_TOKEN` as the password. The user is `SPLENT_FORGE_USER`, or the account the token belongs to |
| `dockerhub` | `<DOCKERHUB_USERNAME>/<product>` | `<version>`, `stable`, `latest` | `docker login` with `DOCKERHUB_USERNAME` and `DOCKERHUB_PASSWORD` |

**`registries` are required.** The image must reach every one of them. The [channel gate](/cli/release#the-channel-gate) checks that the credentials are set and accepted and that `<version>` is not in the registry yet, and a registry that is not ready blocks the whole release, with nothing changed. For the forge it asks `https://<forge host>/v2/token` for a token scoped to `repository:<org>/<product>:pull,push`, the exchange `docker login` makes, which pushes nothing. A token that is wrong, expired or without the package write scope (`write:package` on Forgejo, see [the forge token](/cli/tokens-setup#the-forge-token)) is refused.

```
  docker   blocked, git.splent.io rejected the credentials (HTTP 401)
           SPLENT_FORGE_TOKEN is invalid, expired or lacks the package scope. Run 'splent tokens:setup' for instructions on obtaining tokens.
```

**`mirrors` are best effort.** A mirror that is not ready never stops the release. The gate names it and the release goes on without it.

```
  docker   ready, credentials accepted for git.splent.io/my-org/my_first_app
           The Docker Hub mirror is left out of this release, Docker Hub credentials are not set.
```

When the image is pushed, a mirror whose login or push fails is left out with a warning. A required registry that refuses the login or the push stops the run, after PyPI and the forge are published, so the run reports the divergence and `release:resume` pushes the image later.

```
  error: could not log into <registry>. Check <user variable> and <token variable>.
  error: the push to <registry> failed.
```

A name in both keys counts as a registry. An empty `registries`, a value that is not a list of names, or an unknown name is refused before the gate, with nothing changed.

```
  error: [tool.splent.release] registries is empty, so the image would be published nowhere. Remove the key to publish to the forge, or release with --no-docker.
  error: [tool.splent.release] mirrors names an unknown registry: quay. Known registries are forge, dockerhub.
```

### The stable tag
{: #the-stable-tag }

Every registry gets `stable` beside the version, and `stable` moves only when a release publishes, so a host that runs `<image>:stable` only runs released versions. The deploy bundle runs that tag by default, and [`SPLENT_IMAGE`](/cli/product/deploy#running-a-published-image) in `deploy/.env` names it. Docker Hub also gets `latest`.

---

## Special cases

- **No version under `[project]`.** Refused before anything is written, with `error: no version under [project] in <path>, so there is nothing to bump.`
- **A push that hangs.** Pushes and fetches never wait for a password prompt and give up after 10 minutes. After the PyPI upload, that is reported as a divergence.
- **The previous version never finished.** The gate refuses a new release and prints the `release:resume` command for it. `--allow-unfinished` releases anyway.
- **The lock does not resolve.** When the image's build stage fails, the release stops before the commit. The version bump stays in `pyproject.toml`, to undo or to release again.
- **No production Dockerfile.** The image step stops and says to run `splent product:sync-template`.

## Requirements

A product must be selected, even with `--product`.

| Variable | Required | Description |
|----------|----------|-------------|
| `TWINE_USERNAME` / `PYPI_USERNAME` | Unless `--no-pypi` | PyPI user |
| `TWINE_PASSWORD` / `PYPI_PASSWORD` | Unless `--no-pypi` | PyPI API token |
| `SPLENT_FORGE_TOKEN` | Unless `--no-forge`, and for the image while `forge` is in `registries` | Forge token, also the password of the forge's registry, so it needs the package write scope (`write:package` on Forgejo). `GITHUB_TOKEN` is read when it is unset. It also keeps the semver wizard off the anonymous rate limit |
| `SPLENT_FORGE_USER` | No | The account of the forge registry login. When unset, the account the token belongs to |
| `DOCKERHUB_USERNAME` / `DOCKERHUB_PASSWORD` | When `dockerhub` is in `registries` | Docker Hub login. For a mirror they are optional, and without them the mirror is left out |

Check the credentials before you release.

```bash
splent check:forge
splent check:pypi
```

## See also

- [`feature:release`](/cli/feature/release) releases one feature.
- [`feature:attach`](/cli/feature/attach) pins a released feature to the product, and [`feature:pin`](/cli/feature/pin) pins every editable one.
- [`release:resume`](/cli/release/resume) finishes a release that stopped halfway.
- [`release:cli`](/cli/release/cli) and [`release:framework`](/cli/release/framework) release the CLI and the framework.
