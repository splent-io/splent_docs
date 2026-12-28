---
layout: default
title: Publishing your feature
parent: SPLENT Marketplace
permalink: /marketplace/publishing
nav_order: 4
---

# Publishing your feature
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Sign in once and release your feature. The marketplace lists it and reads the rest from your released tag.

```bash
splent login
splent feature:release splent_feature_billing --bump patch
```

---

## 1. Check the contract
{: #1-make-it-a-real-splent-feature }

The marketplace shows your contract, `[tool.splent.contract]`. [`feature:contract --write`](/cli/feature/contract) infers it from your code. Set these fields by hand, and it keeps them.

- `description`, `category` and `tags`
- `requires.features_manual`, for dependencies the analysis cannot see

If your feature belongs to a line, run [`check:contracts`](/cli/check/contracts) too, so your contract and the line's constraints agree.

---

## 2. Release it
{: #2-release-it }

Rehearse first. `--dry-run` stops before changing anything. A real release offers to pin the new version in the selected product, so select one.

```bash
splent product:select my_app
splent feature:release splent_feature_billing --dry-run
splent feature:release splent_feature_billing --bump patch
```

[`feature:release`](/cli/feature/release) bumps the version, regenerates the contract, uploads the package to PyPI and then pushes a semver tag (`vX.Y.Z`) and a release to the forge. The marketplace reads your `pyproject.toml` at the latest released tag, never from `main`.

You need your own forge and PyPI credentials, `SPLENT_FORGE_TOKEN`, `TWINE_USERNAME` and `TWINE_PASSWORD`. [`splent env:set pypi`](/cli/env/set) writes the PyPI ones. With a PyPI API token the username is `__token__`.

| Situation | What happens |
|-----------|--------------|
| A first release | It creates a new PyPI project, which PyPI rate-limits. The release paces itself. See [PyPI new-project limits](/cli/release#pypi-new-project-limits) |
| A channel would refuse | The release [refuses to start](/cli/release#the-channel-gate), so no version number is used up |
| A channel fails after the other accepted | [`release:resume`](/cli/release/resume) publishes what is missing without bumping again |

---

## 3. Get listed
{: #3-get-listed }

Once you are signed in, every release lists the feature. The repository can live on any forge.

```
  listing  github.com/your-org/splent_feature_billing listed in https://marketplace.splent.io
```

The new version shows up within minutes, or within the hour if the release could not start [the index build](/marketplace/architecture#the-build-pipeline).

| Situation | What happens |
|-----------|--------------|
| You are not signed in | The release finishes and says so in one line. Sign in and release again |
| The feature is in `splent-io` | Nothing to list, the index reads that organization in full |
| The repository cannot be read, has no released tag or a broken contract | The build skips it and reports it |

---

## 4. Publish your line's model
{: #4-publish-your-spls-model-if-you-maintain-a-line }

If you maintain a product line, edit its UVL model in `splent_spl_<name>/` and publish it.

```bash
splent login
splent spl:publish my_spl
```

[`spl:publish`](/cli/spl/publish) sends the model to the marketplace, which publishes it on UVLHub, checks the published file and answers with the DOI. The DOI goes into your model's `metadata.toml`. This can take minutes, see [Waiting for the DOI](/cli/spl/publish#waiting-for-the-doi). Publishing the same model again is safe and returns the same DOI.

No product moves to the new version until you point it there with [`spl:pin`](/cli/spl/pin).

{: .note }
> You never generate a UVLHub key. The marketplace holds one for everybody, so you need no uvlhub.io account, no `write_dataset` scope and no `UVLHUB_API_KEY`.

[`spl:fetch`](/cli/spl/fetch) needs no login. See [`login`](/cli/marketplace/login) for where the token is stored.
