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

Finishes a release that reached some channels and not others, **without bumping the version**. It reads the version already committed in `pyproject.toml`, asks each channel what is missing, and publishes only that. Running the release command again would burn a new version number and leave the broken one behind.

<figure class="splent-figure">
<svg viewBox="0 0 760 262" role="img" aria-labelledby="rr-fig-title">
  <title id="rr-fig-title">How release:resume finishes a release</title>
  <defs>
    <marker id="rr-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="30" width="220" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="130" y="57" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Read the version</text>
  <text x="130" y="78" text-anchor="middle" font-size="12" fill="var(--fg-muted)">pyproject.toml, never bumped</text>
  <rect x="270" y="30" width="220" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="380" y="57" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Ask every channel</text>
  <text x="380" y="78" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the gate, what is missing</text>
  <rect x="520" y="30" width="220" height="64" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="630" y="57" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Missing list</text>
  <text x="630" y="78" text-anchor="middle" font-size="12" fill="var(--fg-muted)">confirm, or pass --yes</text>
  <line x1="242" y1="62" x2="266" y2="62" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rr-arrow)"/>
  <line x1="492" y1="62" x2="516" y2="62" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rr-arrow)"/>

  <path d="M 630 96 V 114 H 74 V 144" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rr-arrow)"/>
  <text x="740" y="138" text-anchor="end" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">ONLY WHAT IS MISSING, IN ORDER</text>

  <g text-anchor="middle">
    <rect x="20" y="148" width="108" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="74" y="172" font-size="12" font-weight="600" fill="var(--fg-strong)">Push commit</text>
    <text x="74" y="190" font-size="11" fill="var(--fg-muted)">to origin/main</text>
    <rect x="142" y="148" width="108" height="56" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="196" y="172" font-size="12" font-weight="600" fill="var(--fg-strong)">Upload to PyPI</text>
    <text x="196" y="190" font-size="11" fill="var(--fg-muted)">built from the tag</text>
    <rect x="264" y="148" width="108" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="318" y="172" font-size="12" font-weight="600" fill="var(--fg-strong)">Push tag</text>
    <text x="318" y="190" font-size="11" fill="var(--fg-muted)">to the forge</text>
    <rect x="386" y="148" width="108" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="440" y="172" font-size="12" font-weight="600" fill="var(--fg-strong)">Forge release</text>
    <text x="440" y="190" font-size="11" fill="var(--fg-muted)">for the tag</text>
    <rect x="508" y="148" width="108" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="562" y="172" font-size="12" font-weight="600" fill="var(--fg-strong)">Docker image</text>
    <text x="562" y="190" font-size="11" fill="var(--fg-muted)">HEAD at the tag</text>
    <rect x="630" y="148" width="108" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="684" y="172" font-size="12" font-weight="600" fill="var(--fg-strong)">Snapshot</text>
    <text x="684" y="190" font-size="11" fill="var(--fg-muted)">features only</text>
  </g>
  <line x1="129" y1="176" x2="139" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rr-arrow)"/>
  <line x1="251" y1="176" x2="261" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rr-arrow)"/>
  <line x1="373" y1="176" x2="383" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rr-arrow)"/>
  <line x1="495" y1="176" x2="505" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rr-arrow)"/>
  <line x1="617" y1="176" x2="627" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#rr-arrow)"/>

  <text x="380" y="238" text-anchor="middle" font-size="12.5" fill="var(--fg)">A blocked channel skips its own steps. The other channels still finish.</text>
</svg>
<figcaption>Each step runs only when its channel lacks it, and your checkout is never moved.</figcaption>
</figure>

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

## Example

```
splent release:resume splent_feature_recipes

  Resuming splent-io/splent_feature_recipes v0.2.1
  The version is read from pyproject.toml and is never bumped here.

  Release gate (channels)
  forge    ready, v0.2.1 is tagged on splent-io/splent_feature_recipes, release missing
  pypi     ready, credentials accepted, splent_feature_recipes exists so this is a new version

  Missing
    - build and upload splent_feature_recipes 0.2.1 to PyPI
    - create the release for v0.2.1 on the forge

  Publish what is missing? [Y/n]
```

A channel that cannot be finished in this run is listed under `Cannot be finished in this run`, below the Missing block. When nothing is missing, it says so and does nothing.

```
  splent-io/splent_feature_recipes v0.2.1 is already complete on every channel it publishes to. Nothing to do.
```

## Options

| Target | Resolves to |
|--------|-------------|
| `cli` or `splent_cli` | `splent_cli` |
| `framework` or `splent_framework` | `splent_framework` |
| `product` | The selected product |
| `product:<name>` | The product in that workspace directory, whatever product is selected. The exact directory name, not a symlink. `product:release` prints this form |
| A feature reference | `splent_feature_notes` or `splent-io/splent_feature_notes`. The namespace and the name are one path component each, as in [`feature:release`](/cli/feature/release#feature-reference) |

| Option | Description |
|--------|-------------|
| `--yes` | Publish what is missing without asking. |
| `--no-pypi` | Leave PyPI alone, even if something is missing there. The version stays unfinished until the upload is done. |
| `--no-forge` | Leave the forge alone, even if something is missing there. `--no-github` is an alias. |
| `--no-docker` | Products only. Do not build or push the image. |
| `--wait` | When PyPI's [new-project limit](/cli/release#pypi-new-project-limits) is spent, wait however long it takes instead of stopping. |

Resume a release made with channels off with the same flags. The command the release prints already carries them.

---

## What it does

1. Reads the version committed in `pyproject.toml`.
2. Runs the [channel gate](/cli/release#the-channel-gate) and asks each channel what it lacks for that version.
3. Lists what is missing and asks for confirmation, unless `--yes`.
4. Runs the steps below that are missing, in this order.
5. On success, asks the marketplace index to rebuild and points at [`check:releases`](/cli/check/releases) to confirm the whole workspace.

| Step | Runs when |
|------|-----------|
| Push the release commit to origin/main | The tag is not on the remote and origin/main lacks the commit the tag describes. Only that commit is pushed, as a fast-forward, never `HEAD` past it |
| Build and upload to PyPI | The version is not on PyPI and PyPI answers. When the upload would create the project, the [new-project budget](/cli/release#pypi-new-project-limits) is checked first, before anything is built or pushed |
| Push the tag | The tag is not on the remote |
| Create the release on the forge | The tag has no release |
| Build and push the Docker image | Products only, when a registry in `registries` lacks `<image>:<version>`, `HEAD` is at the tag and the tree is clean |
| Create the local snapshot | Features only, when `.splent_cache/features/<org>/<name>@<tag>` is missing and the tag is on the remote. The snapshot is a clone of the tag, so it needs the tag there first |

The commit goes first, so nothing is built from a commit main refuses. PyPI comes before the tag, as in a release.

The forge release gives the PyPI install line (`pip install <package>==<version>`) when the package declares the PyPI channel in `[tool.splent.release]`, or declares nothing. Otherwise it says the version is not on PyPI and gives a `pip install git+...` line for the tag. That holds in a `--no-pypi` run too.

### Two rules

- **A blocked channel never stops another.** If the forge answers 401 and only PyPI is missing, the PyPI half runs. The blocked channel is reported, the command exits non-zero, and you run it again once that is fixed. When every channel is unreachable it refuses, since nothing can be finished.
- **It never moves your checkout.** A feature directory is linked into the running product, so checking out a tag there would change what the product serves. When the tag is not at `HEAD`, the package is built from a temporary `git worktree` of the tag, removed afterwards.

---

## The Docker image

The image is built from the commit at `HEAD`, exported from the product's checkout, with the same `docker build` as [`product:build`](/cli/product/build#docker-image). Nothing is written first, so it installs the framework and CLI the tag's `[tool.splent.runtime]` pins and ships the `splent.contracts.json` and `docker/spl/` the release committed.

It goes where `product:release` sends it, the [registries and mirrors](/cli/product/release#image-registries) of `[tool.splent.release]`, with the same tags (`<version>` and `stable`, plus `latest` on Docker Hub). The gate asks every registry in `registries` whether it has the version, and the image is pushed when one lacks it. A mirror that is not ready is named in a hint and left out. In the Missing list the step reads `build and push the Docker image <image>:<version>`, one name per registry and mirror, such as `git.splent.io/my-org/my_first_app:1.0.4`. A blocked registry, for instance with rejected forge credentials, stops only the docker channel.

When `HEAD` is not at the tag, or the tree has uncommitted changes, the docker channel stays incomplete with `not built, HEAD is not at vX.Y.Z` or `not built, the working tree has uncommitted changes`. Check out the tag with nothing uncommitted, run the command again, then switch back.

---

## Special cases

- **origin/main has diverged from the tagged commit.** The forge stays incomplete with `origin/main and the commit vX.Y.Z describes have diverged, so the tag was not pushed`, and neither the tag nor the release is published. When the tag does not exist locally yet, the package and image are not built either (`not built, there is no vX.Y.Z to build it from`), since the tag would describe another commit once main is reconciled. It exits non-zero. In the Missing list the push reads `push <sha> to origin/main, the commit vX.Y.Z describes`.
- **The forge has the tag and this checkout does not**, after a release from another clone or when tags were never fetched. Nothing is built from `HEAD`. pypi and docker read `not built, vX.Y.Z is on the forge but not in this checkout`. Run `git fetch origin tag vX.Y.Z` and run the command again. The forge release is still created.
- **Uncommitted changes.** The package is never built from them. When the tag does not exist yet it would be created at `HEAD`, so a dirty tree is refused. When the tag is at `HEAD` and the package still has to be uploaded, a dirty tree is refused too. When `HEAD` has moved past the tag, the package comes from the worktree and the tree does not matter.
  ```
    error: the working tree has uncommitted changes.
    vX.Y.Z is at HEAD, so the package would be built from this tree and would not match vX.Y.Z. Commit or stash first.
  ```
- **A git network call that hangs.** None prompts, and each gives up after 10 minutes. A timeout of the fetch or of the push to main leaves the forge incomplete. A timeout pushing a tag that exists locally stops the run with `error: could not push vX.Y.Z, origin did not answer within 10 minutes.`

## See also

- [`check:releases`](/cli/check/releases) finds every package that needs this.
- [Release](/cli/release) explains the pipeline and the channel gate.
