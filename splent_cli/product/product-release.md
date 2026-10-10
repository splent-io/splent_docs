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

Release a product. Bump version, create the Git tag, publish the release on the forge (git.splent.io by default), publish to PyPI, and push the production Docker image to the [image registries](#image-registries) the product lists, the forge's own container registry by default.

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

The `...` line stands for the output of `product:test`, which runs in between. The `docker` lines come from the image channel, here with the default registry only, and the `index` line from the marketplace index refresh, best effort, after the release is already done.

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

1. **Guards. All features must be pinned** (no editable features allowed, in any of `features`, `features_dev` and `features_prod`). This runs before anything else, so a product with an editable feature is refused before credentials are even looked at.
2. Validates that the credentials are present (PyPI, and those of every registry in `registries`). A missing forge token only warns for the forge channel, which the channel gate then refuses, but with the default `registries = ["forge"]` the image needs it too, so the run stops here and lists `SPLENT_FORGE_TOKEN` under `Missing required environment variables` (with `SPLENT_FORGE_USER` when that is unset as well). A mirror's credentials are never required.
3. **[Channel gate](/cli/release#the-channel-gate)**, pass one, across all three channels. When the upload would create a new PyPI project, the new-project budget is checked here too, so a release that has to stop does so before the test run.
4. **[Pre-release gate](/cli/release#pre-release-gate-lint--tests)**. `ruff` lint + [`product:test`](/cli/product/test). The tests run as `splent product:test --product <product>`, so the product being released is tested even when another product is active. Aborts with no changes if either fails. Skip with `--skip-checks`.
5. **Channel gate**, pass two, and the new-project budget again. The binding one.
6. Bumps the version in `<product>/pyproject.toml`, stages and commits. Only `[project].version` is written. Other version keys, such as the SPL model pin in `[tool.splent.spl_model]`, are left alone. A `pyproject.toml` with no version under `[project]` is refused before anything is written, with `error: no version under [project] in <path>, so there is nothing to bump.`
7. Cleans build artifacts, builds, and **uploads the package to PyPI**.
8. Pushes `main`, creates and pushes the Git tag (`v<version>`), creates the release on the forge. The pushes and fetches never wait for a password or passphrase prompt, and they give up after 10 minutes (`error: the push to origin/main did not finish within 10 minutes.`). A push that fails or times out after the PyPI upload is reported as a divergence.
9. Logs into each [image registry](#image-registries), builds the production image once with every tag, `docker/Dockerfile.<product>.prod` with the workspace as build context, the same build as [`product:build`](/cli/product/build), and pushes it to each registry. With the default registry that is
   - `<forge host>/<org>/<product>:<version>`
   - `<forge host>/<org>/<product>:stable`

   The image carries no environment file. `Dockerfile.<product>.prod.dockerignore` keeps `docker/.env`, `docker/.env.deploy` and the other `docker/.env.*` files (all but the `*.example` templates) out of the build context, and the builder stage deletes any that still arrive, so neither development nor production secrets reach a registry. A product created with an older CLI gets the ignore file with `splent product:sync-template <product> --docker`.

   Before the build it stages the SPL's UVL model in `docker/spl/`, as `product:build` does, so the pushed image ships the model the product pins even from a clean clone where `product:build` never ran (see [The SPL model in the image](/cli/product/build#the-spl-model-in-the-image)).

   The framework in the image comes from the `splent_framework` checkout at the workspace root, whatever commit it is on, so check it out at the framework version the release should ship. The release does not write `splent.contracts.json`. The image carries the copy in the product directory, which `product:build` wrote, so run `product:build` again after changing the features.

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

Every registry gets the `stable` tag beside the version, and `stable` moves only when a release publishes. A production host that runs `<image>:stable` (through [`SPLENT_IMAGE`](/cli/product/deploy#running-a-published-image)) therefore only ever runs a version somebody released. Docker Hub also keeps `latest`, the tag it always had.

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
