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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`release:resume` finishes a release that reached some channels and not others, without bumping the version. It reads the version in `pyproject.toml`, asks each channel what it lacks, and publishes only that. Run it when a release prints `The channels have DIVERGED`.

```bash
splent release:resume splent_feature_notes
```

```
  Resuming splent-io/splent_feature_notes v1.4.0
  The version is read from pyproject.toml and is never bumped here.

  Release gate (channels)
  forge    ready, v1.4.0 is tagged on splent-io/splent_feature_notes, release missing
  pypi     ready, credentials accepted, splent_feature_notes exists so this is a new version

  Missing
    - build and upload splent_feature_notes 1.4.0 to PyPI
    - create the release for v1.4.0 on the forge

  Publish what is missing? [Y/n]
```

---

## How it finishes a release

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
    <text x="74" y="190" font-size="11" fill="var(--fg-muted)">to the branch</text>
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

A blocked channel never stops another, so a rejected forge token does not stop the PyPI upload. Your checkout never moves either. When `HEAD` is not at the tag, the package is built from a temporary worktree of the tag.

---

## Choosing what to resume

```bash
splent release:resume product:my_first_app
```

| Target | Resumes |
|--------|---------|
| `cli` or `splent_cli` | `splent_cli` |
| `framework` or `splent_framework` | `splent_framework` |
| `product` | The selected product |
| `product:<name>` | That product directory, whatever is selected. `product:release` prints this form |
| A feature reference | `splent_feature_notes` or `splent-io/splent_feature_notes`, as in [`feature:release`](/cli/feature/release#feature-reference) |

---

## Leaving a channel alone

```bash
splent release:resume splent_feature_notes --no-pypi
```

`--no-pypi`, `--no-forge` and `--no-docker` leave that channel untouched. The command a release prints already carries its flags. With `--no-pypi` the version stays unfinished until you upload it.

---

## Resuming from a checkout in development

When only your checkout has editable features, the command works from what `HEAD` holds, as [`product:release`](/cli/product/release#development-checkout) does.

---

## Resuming in CI

```bash
splent release:resume splent_feature_notes --yes --wait
```

`--yes` skips the question. `--wait` waits however long PyPI's [new-project limit](/cli/release#pypi-new-project-limits) asks, which is checked before anything is built or pushed.

---

## Finishing a product image

```
    docker   not built, HEAD is not at v1.0.4
```

The image is built from your checkout, as [`product:build`](/cli/product/build#docker-image) does, and goes to the [registries](/cli/product/release#image-registries) `product:release` uses. Check out the tag with a clean tree, run the command again, then switch back.

---

## Advanced

### What each step needs

| Step | Runs when |
|------|-----------|
| Push the release commit | The tag is not on the forge and the branch lacks its commit. Only a fast-forward |
| Upload to PyPI | The version is not on PyPI |
| Push the tag | The tag is not on the forge |
| Create the forge release | The tag has no release |
| Build and push the image | A registry lacks `<image>:<version>` |
| Create the local snapshot | A feature's `.splent_cache` snapshot is missing and the tag is on the forge |

### When it cannot finish

What is stuck is listed under `Cannot be finished in this run`. The rest is published and the command exits 1.

| Message | What to do |
|---------|------------|
| `origin/main and the commit vX.Y.Z describes have diverged` | Reconcile the branch |
| `not built, vX.Y.Z is on the forge but not in this checkout` | `git fetch origin tag vX.Y.Z` |
| `the working tree has uncommitted changes` | Commit or stash |
| `no channel can be reached` | Fix the credentials the gate names |
| `... did not answer within 10 minutes` | Check the network |

Then run the command again.

---

## Reference

| Option | Description |
|--------|-------------|
| `--yes` | Publish what is missing without asking |
| `--no-pypi` | Leave PyPI alone |
| `--no-forge` | Leave the forge alone |
| `--no-docker` | Products only. Do not build or push the image |
| `--wait` | Wait for PyPI's new-project limit however long it takes |

It exits 0 when every channel has the version.

---

## Requirements

- The version in `[project].version`, and an `origin` remote.
- For the `product` target, a selected product (`SPLENT_APP`).

---

## See also

- [`check:releases`](/cli/check/releases) finds every package that needs this.
- [Release](/cli/release) explains the pipeline and the [channel gate](/cli/release#the-channel-gate).
