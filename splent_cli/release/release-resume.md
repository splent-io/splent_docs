---
layout: default
title: release:resume
parent: Release
grand_parent: SPLENT CLI
permalink: /cli/release/resume
nav_order: 3
---

# release:resume
{: .no_toc }

Finish a release that reached one channel and not the other, **without
bumping the version**.

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent release:resume <target> [--yes] [--no-pypi] [--no-forge] [--no-docker] [--wait]
```

| Target | Resolves to |
|--------|-------------|
| `cli` | `splent_cli` |
| `framework` | `splent_framework` |
| `product` | The selected product. |
| `product:<name>` | The product in that workspace directory, whatever product is selected. The name must be the exact directory name, not a symlink. This is the form `product:release` prints. |
| A feature reference | `splent_feature_auth`, or `splent-io/splent_feature_auth`. The namespace and the name are each a single path component, as in [`feature:release`](/cli/feature/release#feature-reference). |

`splent_cli` and `splent_framework` are accepted as aliases of `cli` and
`framework`.

---

## Options

| Option | Description |
|--------|-------------|
| `--yes` | Do not ask for confirmation before publishing what is missing. |
| `--no-pypi` | Do not touch PyPI, even if something is missing there. |
| `--no-forge` | Do not touch the forge, even if something is missing there. `--no-github`, the old name, still works. |
| `--no-docker` | Products only. Do not build or push the Docker image. |
| `--wait` | If PyPI's [new-project limit](/cli/release#pypi-new-project-limits) is spent, wait for it however long it takes instead of stopping. |

A product released with some channels off is resumed with the same flags (`--no-pypi`, `--no-forge`, `--no-docker`). The hints `product:release` prints already include them.

The release it creates on the forge gives the PyPI install line (`pip install <package>==<version>`) whenever the package declares the PyPI channel in `[tool.splent.release]`, or declares nothing, which means the forge and PyPI. Otherwise it says the version is not published on PyPI and gives a `pip install git+...` line for the tag instead. That holds even in a run with `--no-pypi`. A `--no-pypi` resume skips PyPI for that run only, and the version stays unfinished until the upload is done.

---

## Why it exists

The [release gate](/cli/release#the-channel-gate) lowers the odds of a mid
flight failure, it does not remove them. When a channel refuses after
another one has accepted, the version is stuck. Re-running
`feature:release` would **bump the version again** and burn a number while
leaving the broken one behind. That is exactly how several features
reached `v0.2.1` without ever reaching PyPI.

This command is the other path. It never bumps. It reads the version that
is already committed in `pyproject.toml`, asks each channel what is
actually missing, and publishes only that.

---

## Two rules that make it usable

It exists for a workspace where something is already wrong, so it is built
for that state.

- **A channel that is blocked never stops a channel that is not.** If
  the forge answers 401 and PyPI is the only thing missing, the PyPI half
  runs. Refusing to do the reachable half is how thirteen features became
  unrecoverable behind one unrelated token. The blocked channel is
  reported, the command exits non zero, and you run it again once that is
  fixed.
- **It never moves your checkout.** When the tag is not at `HEAD`, the
  package is built from a temporary `git worktree` of the tag, which is
  removed afterwards. In a SPLENT workspace a feature directory is
  symlinked into the running product, and checking out a tag there would
  silently change what the product serves. The Docker image of a product
  is not built from a worktree. Its build context is the product's
  own checkout, so it is only built while `HEAD` is at the tag (see below).

---

## What it can finish

| Step | When it runs |
|------|--------------|
| Push the release commit to origin/main | The tag is not on the remote and origin/main does not contain the commit the tag describes. Only that commit is pushed, never `HEAD` past it, and only as a fast-forward |
| Build and upload to PyPI | The version is not on PyPI and PyPI is reachable. When the upload would create the project, the [new-project budget](/cli/release#pypi-new-project-limits) is checked first, before anything is built or pushed |
| Push the tag to origin | The tag is not on the remote |
| Create the release on the forge | The tag has no release |
| Build and push the Docker image | Products only, when a registry the product lists in `registries` does not have `<image>:<version>` yet, `HEAD` is at the tag and the working tree is clean |
| Create the local snapshot | Features only, when `.splent_cache/features/<org>/<name>@<tag>` is missing and the tag is on the remote |

The snapshot is a clone of the tag from the forge, so it can only be created
once the tag is actually there. A feature release whose original run died
before that step leaves a version that is published and still unusable
locally, so finishing the job includes creating it.

The steps run in that order. The commit goes to origin/main first. When
the tag does not exist yet, nothing is built from a commit that main
refuses. PyPI comes before the tag, for the same reason as in a release.

### When origin/main has diverged

When origin/main has diverged from the commit the tag describes, the
forge is reported as still incomplete with `origin/main and the commit
vX.Y.Z describes have diverged, so the tag was not pushed`. The tag and
the release are not published. When the tag does not exist locally yet,
the PyPI package and the Docker image are not built either. They are
reported as `not built, there is no vX.Y.Z to build it from`, because
the tag would describe a different commit once main is reconciled. The
command exits non zero.

In the Missing list the push reads `push <sha> to origin/main, the
commit vX.Y.Z describes`. Git network calls never prompt and give up
after 10 minutes. A timeout of the fetch or of the push to main leaves
the forge as still incomplete. A timeout pushing a tag that already
exists locally stops the run with `error: could not push vX.Y.Z, origin
did not answer within 10 minutes.`

### When the forge has the tag and this checkout does not

This happens with a release made from another clone, or when tags were
never fetched. Nothing is built from `HEAD`. The pypi and docker
channels are reported as `not built, vX.Y.Z is on the forge but not in
this checkout`. Run `git fetch origin tag vX.Y.Z` and run the command
again. The release on the forge is still created.

### The Docker image

The image is built from the commit at `HEAD`, exported from the product's checkout, not from a worktree of the
tag, with the same `docker build` as
[`product:build`](/cli/product/build#docker-image). Nothing is written
before it, so it installs the framework and the CLI that the tag's
`docker/requirements.prod.txt` pins, and ships the `splent.contracts.json`
and `docker/spl/` the release committed. When `HEAD` is not at the tag,
or the tree has uncommitted changes, the docker channel is reported as
still incomplete with `not built, HEAD is not at vX.Y.Z` or `not built,
the working tree has uncommitted changes`. To finish it, check out the
tag with nothing uncommitted, run the command again, then switch back.

The image goes where `product:release` sends it, the
[registries and mirrors](/cli/product/release#image-registries) in the
product's `[tool.splent.release]`, with the same tags (`<version>` and
`stable`, and `latest` on Docker Hub). The gate checks every registry in
`registries` and asks each whether the version is already there, and the
image is pushed when one of them lacks it. A mirror that is not ready is
named in a hint and left out, as in a release. In the Missing list the
step reads `build and push the Docker image <image>:<version>`, with one
name per registry and mirror, for example `build and push the Docker image
git.splent.io/my-org/my_first_app:1.0.4`. A blocked registry, missing or
rejected forge credentials for instance, stops only the docker channel.
The other channels still finish.

### Uncommitted changes

The package is never built from uncommitted changes. When the tag does
not exist yet, it will be created at `HEAD`, so the command refuses to
start on a dirty tree. When the tag is at `HEAD` and the package still
has to be uploaded, it also refuses a dirty tree.

```
  error: the working tree has uncommitted changes.
  vX.Y.Z is at HEAD, so the package would be built from this tree and would not match vX.Y.Z. Commit or stash first.
```

When `HEAD` has moved past the tag, the package comes from the worktree
of the tag and the state of this tree does not matter.

---

## Example

```
splent release:resume splent_feature_team

  Resuming splent-io/splent_feature_team v0.2.1
  The version is read from pyproject.toml and is never bumped here.

  Release gate (channels)
  forge    ready, v0.2.1 is tagged on splent-io/splent_feature_team, release missing
  pypi     ready, credentials accepted, splent_feature_team exists so this is a new version

  Missing
    - build and upload splent_feature_team 0.2.1 to PyPI
    - create the release for v0.2.1 on the forge

  Publish what is missing? [Y/n]
```

A channel that cannot be finished in this run is listed below the
Missing block, under the heading `Cannot be finished in this run`.

When everything is already in place the command says so and does nothing.

```
  splent-io/splent_feature_team v0.2.1 is already complete on every channel it publishes to. Nothing to do.
```

When every channel is unreachable it refuses, because nothing can be
finished. On success it asks the marketplace index to rebuild and points
at [`check:releases`](/cli/check/releases) to confirm the whole workspace.

---

## See also

- [`check:releases`](/cli/check/releases). Find every package that needs this
- [Release](/cli/release). The pipeline and the channel gate
