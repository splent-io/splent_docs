---
layout: default
title: Publishing your feature
parent: SPLENT Marketplace
permalink: /marketplace/publishing
nav_order: 4
---

# Publishing your feature
{: .no_toc }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

There is no upload and no submission. Sign in once, release your feature, and the marketplace lists it and derives everything else from your released tag.

```bash
splent feature:release splent_feature_billing --bump patch
```

---

## 1. Make it a real SPLENT feature
{: #1-make-it-a-real-splent-feature }

The marketplace renders contracts, and contracts are generated. Follow the [feature anatomy](/foundations/feature-anatomy), and let [`feature:contract --write`](/cli/feature/contract) infer `[tool.splent.contract]` from your code. Set the fields it keeps once, `description`, `category`, `tags`, and `requires.features_manual` for dependencies analysis cannot see.

---

## 2. Release it
{: #2-release-it }

Rehearse first. `--dry-run` stops before changing anything. A real release offers to pin the new version in the selected product, so select one.

```bash
splent product:select my_app
splent feature:release splent_feature_billing --dry-run
splent feature:release splent_feature_billing --bump patch
```

[`feature:release`](/cli/feature/release) bumps the version, regenerates the contract, uploads the package to PyPI and then pushes a semver tag (`vX.Y.Z`) and a release to the forge. The tag is the publication. The marketplace reads your `pyproject.toml` at the latest released tag, never from `main`.

You need only your own forge and PyPI credentials, `SPLENT_FORGE_TOKEN` and `TWINE_USERNAME` and `TWINE_PASSWORD`, which [`splent env:set pypi`](/cli/env/set) writes. With a PyPI API token the username is `__token__`.

| Situation | What happens |
|-----------|--------------|
| A first release | It creates a new PyPI project, which PyPI rate-limits. The release paces itself. See [PyPI new-project limits](/cli/release#pypi-new-project-limits) |
| A channel would refuse | The release [refuses to start](/cli/release#the-channel-gate), so no version number is burned |
| A channel fails after the other accepted | [`release:resume`](/cli/release/resume) publishes what is missing without bumping again |

---

## 3. Get listed
{: #3-get-listed }

Sign in once, with the same account you use for product lines. From then on every release lists the feature.

```bash
splent login
splent feature:release splent_feature_billing --bump patch
```

```
  listing  github.com/your-org/splent_feature_billing listed in https://marketplace.splent.io
```

The release sends the marketplace only where the repository is. The next build of the index reads the contract at your latest tag, so a new version shows up within minutes, and a schedule every 6 hours catches the rest. See [the build pipeline](/marketplace/architecture#the-build-pipeline). The repository can live on any forge.

| Situation | What happens |
|-----------|--------------|
| You are not signed in | The release finishes and says so in one line. Sign in and release again |
| The feature is in `splent-io` | Nothing to list, the index reads that organisation in full |
| The repository cannot be read, has no released tag or a broken contract | The build skips it and reports it, and the rest of the index is written |

---

## 4. Publish your line's model
{: #4-publish-your-spls-model-if-you-maintain-a-line }

If you maintain a product line, you edit its UVL model in `splent_spl_<name>/` and publish it through the marketplace. This is the one thing that needs a marketplace login.

```bash
splent login
splent spl:publish my_spl
```

```
you --(splent CLI, bearer token)--> MARKETPLACE --(one key)--> UVLHub
```

[`spl:publish`](/cli/spl/publish) sends the model to the marketplace, which relays it to UVLHub, mints or versions the DOI, checks the published file byte for byte and answers with the DOI. The same bytes always get the same DOI back, so publishing again is safe.

{: .note }
> You never generate a UVLHub key. The marketplace holds one for everybody, so there is no `write_dataset` scope to request, no `UVLHUB_API_KEY` to export, and no uvlhub.io account to create.

Minting can take minutes, and `spl:publish` waits and reports progress. The DOI goes into your model's `metadata.toml`. Point each product at it with [`spl:pin`](/cli/spl/pin), since publishing moves no product. See [Waiting for the DOI](/cli/spl/publish#waiting-for-the-doi).

[`spl:fetch`](/cli/spl/fetch) needs no login. It downloads models by DOI from UVLHub. See [`login`](/cli/marketplace/login) for where the token is stored.

---

## What does not exist, on purpose
{: #what-does-not-exist-on-purpose }

| Missing | Why |
|---------|-----|
| An upload form for features | The index is a cache over released tags. An upload would be a second source of truth |
| A submission step | `feature:release` lists the feature. Your marketplace account only says who listed it |
| A UVLHub key of your own | The marketplace holds one for everybody |
| Manual index edits | A wrong index is fixed in a contract or a tag, then rebuilt |

If your feature belongs to a line, run [`check:contracts`](/cli/check/contracts) before releasing, so your contract and the line's constraints agree.
