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

Release a product. Bump version, commit the deploy bundle written for that version, create the Git tag, publish the release on the forge (git.splent.io by default), publish to PyPI, and push the production Docker image to the [image registries](#image-registries) the product lists, the forge's own container registry by default. A clone of the tag deploys with `docker compose` alone.

{: .note }
> [Build, deploy and release](/foundations/build-deploy-release) tells this command apart from `product:build` and `product:deploy` and shows how the three fit together.

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent product:release [<version>] [--product <name>] [--skip-checks]
                      [--no-forge] [--no-pypi] [--no-docker]
                      [--allow-unfinished] [--wait]
```

| Argument / Option | Description |
|-------------------|-------------|
| `<version>` | Optional. Version to release (e.g. `v1.2.1`). If omitted, the semver wizard runs. |
| `--product` | Override `SPLENT_APP`. Some product must still be selected, because the command refuses to run with none. |
| `--skip-checks` | Bypass the [pre-release gate](/cli/release#pre-release-gate-lint--tests) (lint + tests), for emergencies only. It does **not** bypass the channel gate. |
| `--no-forge` | Publish to PyPI only. Nothing is pushed to the forge. The commit and the tag stay on this machine. |
| `--no-pypi` | Publish to the forge only. The product will not exist on PyPI for this version. |
| `--no-docker` | Do not build or push the Docker image for this version (a warning says so). |
| `--allow-unfinished` | Release even though the previous version never finished publishing. |
| `--wait` | If PyPI's new-project limit is spent, wait for it however long it takes. See [PyPI new-project limits](#pypi-new-project-limits). |

`--no-forge` turns off the channel that pushes to whichever forge the workspace uses. It was called `--no-github`, and that name still works.

A product publishes to **three** channels, and the Docker image is the last one, after the forge and PyPI are already irreversible. That makes it the channel most able to diverge, so the [channel gate](/cli/release#the-channel-gate) verifies every registry the image goes to with the others, before anything moves.

---

## Examples

Interactive (recommended).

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
✅ Created: /workspace/my_first_app/splent.contracts.json
✅ Staged the UVL model: /workspace/my_first_app/docker/spl/sample_splent_spl/sample_splent_spl.uvl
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

The first lines are the validation of the [deployable guard](#deployable-guard). The `...` line stands for the output of `product:test`, which runs in between. The lines after the version bump are the deploy bundle and the pins being written for `1.0.4`, which the commit then carries. The `docker` lines come from the image channel, here with the default registry only, and the `index` line from the marketplace index refresh, best effort, after the release is already done.

Explicit version.

```bash
splent product:release v1.0.4
```

Override the product.

```bash
splent product:release v1.0.4 --product other_app
```

---

## Pipeline

1. **Guards.** **All features must be pinned** (no editable features allowed, in any of `features`, `features_dev` and `features_prod`), and **a clone of the release must be able to deploy**, which the [deployable guard](#deployable-guard) checks. Both run before anything else, so such a product is refused before credentials are even looked at.
2. Validates that the credentials are present (PyPI, and those of every registry in `registries`). A missing forge token only warns for the forge channel, which the channel gate then refuses, but with the default `registries = ["forge"]` the image needs it too, so the run stops here and lists `SPLENT_FORGE_TOKEN` under `Missing required environment variables` (with `SPLENT_FORGE_USER` when that is unset as well). A mirror's credentials are never required.
3. **[Channel gate](/cli/release#the-channel-gate)**, pass one, across all three channels. When the upload would create a new PyPI project, the new-project budget is checked here too, so a release that has to stop does so before the test run.
4. **[Pre-release gate](/cli/release#pre-release-gate-lint--tests)**. `ruff` lint + [`product:test`](/cli/product/test). The tests run as `splent product:test --product <product>`, so the product being released is tested even when another product is active. Aborts with no changes if either fails. Skip with `--skip-checks`.
5. **Channel gate**, pass two, and the new-project budget again. The binding one.
6. Bumps the version in `<product>/pyproject.toml`. Only `[project].version` is written. Other version keys, such as the SPL model pin in `[tool.splent.spl_model]`, are left alone. A `pyproject.toml` with no version under `[project]` is refused before anything is written, with `error: no version under [project] in <path>, so there is nothing to bump.`
7. **Writes the deploy bundle and the pins for the new version**, the same files [`product:build`](/cli/product/build#what-it-writes) writes, from the releases the product pins. That is `deploy/` (the compose file, `.env.example`, `features/`, `README.md`, and `docker-compose.build.yml` when the image is published), the framework and CLI pins in [`[tool.splent.runtime]`](/cli/product/build#toolsplentruntime-in-pyprojecttoml) of `pyproject.toml`, `splent.contracts.json` and the UVL model in `docker/spl/`. When the release publishes the image (the docker channel is on), the bundle runs the image this release pushes, `<registry>/<org>/<product>:stable`, even for the first release, before any tag exists, and the third-party packages are resolved afresh. The image's build stage is built without the current [`docker/requirements.lock`](/cli/product/build#dockerrequirementslock) and what it installed is written into it (`lock     45 third-party package(s) pinned in docker/requirements.lock`). Every release therefore picks up the fixes PyPI has, and its tag pins exactly what its image runs. With `--no-docker` it builds the image from the repository instead and leaves the lock as it is. Every file is staged, and the release commit carries them with the version bump, so a clone of the tag deploys with `docker compose` alone.
8. Cleans build artifacts, builds, and **uploads the package to PyPI**.
9. Pushes `main`, creates and pushes the Git tag (`v<version>`), creates the release on the forge. The pushes and fetches never wait for a password or passphrase prompt, and they give up after 10 minutes (`error: the push to origin/main did not finish within 10 minutes.`). A push that fails or times out after the PyPI upload is reported as a divergence.
10. Logs into each [image registry](#image-registries), builds the production image once with every tag, `docker/Dockerfile.<product>.prod` with the product's own repository as its only build context, the same build as [`product:build`](/cli/product/build#docker-image), and pushes it to each registry. With the default registry that is
    - `<forge host>/<org>/<product>:<version>`
    - `<forge host>/<org>/<product>:stable`

    The image is built from what the release committed. The release exports the commit at `HEAD` (`git archive`) to a temporary directory and builds from there, so a file git does not track, or a change not committed, never reaches the image. The pins, `splent.contracts.json` and the UVL model in `docker/spl/` were written in step 7 and are not written again, so the image a registry serves is the image a clone of the tag builds (see [The SPL model in the image](/cli/product/build#the-spl-model-in-the-image)). The framework and the CLI come from PyPI at the versions `[tool.splent.runtime]` of the committed `pyproject.toml` pins, which is why the guard refuses a version PyPI does not serve.

    The image carries no environment file. `Dockerfile.<product>.prod.dockerignore` keeps every `.env` and `.env.*` file (all but the `docker/` `*.example` templates) out of the build context, and the builder stage deletes any `docker/.env*` file that still arrives, so neither development nor production secrets reach a registry. A product created with an older CLI gets the current Dockerfile and ignore file with `splent product:sync-template <product> --docker`. Until it does, the [deployable guard](#deployable-guard) refuses the release.

PyPI goes before anything is pushed, because a PyPI version can never be replaced or removed. If a later step fails, the run says the channels have diverged and prints the [`release:resume`](/cli/release/resume) command, which finishes what is missing (Docker image included) without bumping the version. The hint names the released product, also one given with `--product`, as `splent release:resume product:<name>`. After a run with `--no-docker` it is `splent release:resume product:<name> --no-docker`, and `--no-pypi` and `--no-forge` are carried the same way, each flag once. The hint of the guard that refuses a new release while the previous one never finished carries the same flags.

### PyPI new-project limits

The first release of a product creates its project on PyPI, and PyPI rate limits project creation separately from uploads (20 new projects per hour per user, with SPLENT stopping 2 short of that). When the budget is spent, the release waits with a countdown if the wait is at most about an hour, and otherwise stops before changing anything and says when to come back. Pass `--wait` to wait however long it takes. A new version of a product that already exists on PyPI never waits. See [PyPI new-project limits](/cli/release#pypi-new-project-limits) for the ledger and the environment variables.

### Feature pinning guard

A product release must be reproducible. If any feature is editable (no version pinned) in `features`, `features_dev` or `features_prod`, the command refuses to proceed and lists the offending features. This is the first check of the pipeline, before the credentials and the channel gate.

```
  Cannot release: the following features are editable (no version pinned):

    - splent-io/splent_feature_notes

  A product release must be reproducible. Pin all features first:
    splent feature:release <feature>
    splent feature:attach <feature> <version>
```

### Deployable guard
{: #deployable-guard }

A clone of the release tag has to deploy with `docker compose` alone and build the image the release pushed. Right after the pinning guard, and before anything changes, the release checks what would stop that, and refuses with a `Cannot release` line naming the problem.

- **The product validates.** It runs the same pre-flight as `product:build`, for the product being released. The prod selection has to be satisfiable under the UVL model, the contracts and refiners have to agree, and every pinned feature has to be published, on PyPI or as a tag on the forge.

  ```
    Cannot release: the product does not validate (see above).
  ```
- **Every pinned feature is resolved in this workspace.** The bundle is written from the releases the product pins, so they must be in `.splent_cache` and linked in `<product>/features/`, as for [`product:build`](/cli/product/build#the-pinned-releases-on-disk).

  ```
    Cannot release: the deploy bundle is written from the pinned releases, and these are not resolved in this workspace.
      splent_feature_apikeys@v0.2.1  not in .splent_cache
    Run splent product:resolve and release again.
  ```
- **PyPI serves the framework and the CLI** at the versions the image will install, the workspace's framework and the running CLI. A version PyPI says it does not serve is refused. When PyPI cannot be asked, the check passes.

  ```
    Cannot release: PyPI does not serve splent_framework==1.18.2, and the image installs it from there. Release it first.
  ```
- **The production Dockerfile is current.** A Dockerfile from an older CLI either copies `splent_framework/` from the workspace, which the product's own build context does not have, or installs `docker/requirements.prod.txt`, which [`[tool.splent.runtime]`](/cli/product/build#toolsplentruntime-in-pyprojecttoml) replaced. A clone could not build the image with either.

  ```
    Cannot release: docker/Dockerfile.my_first_app.prod comes from an older CLI, it installs docker/requirements.prod.txt, which [tool.splent.runtime] in pyproject.toml replaces. Run splent product:sync-template my_first_app --docker, commit it and release again.
  ```
- **The `.gitignore` keeps nothing out** of what the release commits, `deploy/`, `docker/requirements.lock`, `splent.contracts.json` and `docker/spl/`. The `.gitignore` of a product created before the bundle sometimes ignored some of them.

  ```
    Cannot release: .gitignore leaves out splent.contracts.json, docker/spl/, which a clone needs to deploy and to build the image. Remove the rules that match them from the product's .gitignore.
  ```

---

## Image registries
{: #image-registries }

The image goes to the container registries the product lists in its `pyproject.toml`, in the same table as its [release channels](/cli/release#declaring-channels).

```toml
[tool.splent.release]
registries = ["forge"]       # the default
mirrors = ["dockerhub"]
```

A product that says nothing publishes to the forge's registry only. Two names are known.

| Name | Image | Tags | Login |
|------|-------|------|-------|
| `forge` | `<forge host>/<org>/<product>`, in the container registry of the forge itself, with the organization of the product's `origin` remote lowercased. For example `git.splent.io/my-org/my_first_app` | `<version>`, `stable` | `docker login <forge host> -u <user> --password-stdin`, with `SPLENT_FORGE_TOKEN` as the password. The user is `SPLENT_FORGE_USER`, or when that is unset the account the token belongs to, as the forge reports it |
| `dockerhub` | `<DOCKERHUB_USERNAME>/<product>` | `<version>`, `stable`, `latest` | `docker login -u <DOCKERHUB_USERNAME> --password-stdin`, with `DOCKERHUB_PASSWORD` |

**`registries` are required.** The image must reach every one of them. Before anything is published the [channel gate](/cli/release#the-channel-gate) checks each. The credentials have to be present and accepted, and the gate asks whether `<version>` is already in the registry. For the forge it exchanges the credentials for a registry token scoped to `repository:<org>/<product>:pull,push` at `https://<forge host>/v2/token`, the exchange `docker login` makes, which pushes nothing. Docker Hub, when it is listed as a registry, gets a credential probe and the same tag lookup. A registry that is not ready blocks the docker channel and so the whole release, with nothing changed. When the forge rejects the credentials (a wrong or expired token, or one without the package write scope, which is `write:package` on Forgejo, see [the forge token](/cli/tokens-setup#the-forge-token)), the gate prints the following.

```
  docker   blocked, git.splent.io rejected the credentials (HTTP 401)
           SPLENT_FORGE_TOKEN is invalid, expired or lacks the package scope. Run 'splent tokens:setup' for instructions on obtaining tokens.
```

**`mirrors` are best effort.** A mirror that is not ready never stops the release. The gate names it in a hint and the release goes on without it.

```
  docker   ready, credentials accepted for git.splent.io/my-org/my_first_app
           The Docker Hub mirror is left out of this release, Docker Hub credentials are not set.
```

When the image is pushed, a mirror whose login fails or whose credentials are not set is skipped with `the Docker Hub mirror is left out, its login failed or DOCKERHUB_USERNAME / DOCKERHUB_PASSWORD are not set`, and a push to a mirror that fails only warns, `the push to the Docker Hub mirror failed and is left out`. A required registry that refuses the login stops the run with `error: could not log into <registry>. Check <user variable> and <token variable>.`, and one that refuses the push with `error: the push to <registry> failed.` At that point the other channels are already published, so the run reports the divergence and prints the [`release:resume`](/cli/release/resume) command, which pushes the image to the same registries.

A name listed in both keys counts as a registry. An empty `registries`, a value that is not a list of names, or an unknown name is refused before the gate runs, with nothing changed.

```
  error: [tool.splent.release] registries is empty, so the image would be published nowhere. Remove the key to publish to the forge, or release with --no-docker.
  error: [tool.splent.release] mirrors names an unknown registry: quay. Known registries are forge, dockerhub.
```

### The stable tag

Every registry gets the `stable` tag beside the version, and `stable` moves only when a release publishes. A production host that runs `<image>:stable` therefore only ever runs a version somebody released. The deploy bundle of a product whose releases publish an image runs that tag by default, and [`SPLENT_IMAGE`](/cli/product/deploy#running-a-published-image) in `deploy/.env` names it too. Docker Hub also keeps `latest`, the tag it always had.

---

## Requirements

| Variable | Required | Description |
|----------|----------|-------------|
| `TWINE_USERNAME` / `PYPI_USERNAME` | Unless `--no-pypi` | PyPI authentication |
| `TWINE_PASSWORD` / `PYPI_PASSWORD` | Unless `--no-pypi` | PyPI API token |
| `SPLENT_FORGE_TOKEN` | Unless `--no-forge`, and for the image unless `--no-docker` while `forge` is in `registries` (the default) | Forge token (`GITHUB_TOKEN` is read as a fallback). Without it the channel gate refuses the forge channel, because a push, a tag and a release cannot be verified. It is also the password of the forge's container registry, so it needs the package write scope (`write:package` on Forgejo). Also what keeps the semver wizard off the anonymous rate limit |
| `SPLENT_FORGE_USER` | No | The account the forge registry login uses. When unset, the account the token belongs to, as the forge reports it |
| `DOCKERHUB_USERNAME` / `DOCKERHUB_PASSWORD` | When `dockerhub` is in `registries` | Docker Hub login. For a `dockerhub` mirror they are optional, and without them the mirror is left out |

Verify credentials before releasing.

```bash
splent check:forge
splent check:pypi
```

---

## See also

- [`feature:release`](/cli/feature/release). Release an individual feature
- [`feature:attach`](/cli/feature/attach). Pin a released feature version to a product
- [`feature:pin`](/cli/feature/pin). Pin all editable features at once
- [`release:cli`](/cli/release/cli). Release the CLI package
- [`release:framework`](/cli/release/framework). Release the framework package
- [`release:resume`](/cli/release/resume). Finish an interrupted product release, Docker image included
