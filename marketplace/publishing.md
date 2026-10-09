---
layout: default
title: Publishing your feature
parent: Marketplace
permalink: /marketplace/publishing
nav_order: 4
---

# Publishing your feature
{: .no_toc }

There is no upload. You release your feature in your own organisation on
the forge, open
one pull request to get listed, and the marketplace derives everything
else from your released tag.

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## 1. Make it a real SPLENT feature

The marketplace renders contracts, so your feature must have one, and
contracts are generated, not written.

- Follow the [feature anatomy](/foundations/feature-anatomy) and naming
  conventions (`splent_feature_*`, `src/` layout, contract in
  `pyproject.toml`).
- Let [`feature:contract --write`](/cli/feature/contract) infer
  `[tool.splent.contract]` from your code. Set the preserved fields once,
  meaning `description`, `category`, `tags`, and `requires.features_manual`
  for dependencies static analysis cannot see. See
  [pyproject.toml](/foundations/sources-of-truth/pyproject) for every
  field.

## 2. Release it

The feature must sit in your workspace as an editable checkout. Rehearse
with `--dry-run` first. It stops before changing anything and works in
any mode. A real release ends by offering to pin the new version in the
selected product, so it needs a product selected.

```
splent product:select my_app
splent feature:release splent_feature_billing --dry-run
splent feature:release splent_feature_billing --bump patch
```

[`feature:release`](/cli/feature/release) bumps the version, regenerates
the contract and commits both. It uploads the package to PyPI, which
production builds install from, and only then pushes a **semver tag**
(`vX.Y.Z`) and publishes the release on the forge. PyPI goes first
because a PyPI version can never be replaced, while a tag that was never
pushed costs nothing. The reference page lists the other options. The tag
is the publication. The marketplace always reads your `pyproject.toml` **at the
latest released tag**, never from `main`. An unreleased feature is
invisible, and reported as such by the indexer.

No account and no token beyond your own forge and PyPI credentials.
That means `SPLENT_FORGE_TOKEN`, plus `TWINE_USERNAME` and
`TWINE_PASSWORD`, which [`splent env:set pypi`](/cli/env/set) writes for
you. With a PyPI API token the username is `__token__`. There is nothing
to sign into for this.

The first release of a feature creates a **new project** on PyPI, and
PyPI limits how many new projects an account may create per hour. The
release paces itself under that limit, waiting or stopping before
anything is changed; see
[PyPI new-project limits](/cli/release#pypi-new-project-limits).

The release [refuses to start](/cli/release#the-channel-gate) unless both
channels would accept it right now, so a version number is never burned on
a token that was going to fail. If one channel does fail after the other
has accepted, finish it with
[`release:resume`](/cli/release/resume), which publishes what is missing
without bumping the version, and check the whole workspace with
[`check:releases`](/cli/check/releases).

## 3. Get listed

Being indexed is a curated, one-line change, the Homebrew-tap model.
The index is built against one forge, `git.splent.io`, so the repository
you list has to live there.
Open a pull request against
[`splent-io/splent_index`](https://git.splent.io/splent-io/splent_index)
adding your org or repo to `registry.toml`.

```toml
[registry]
orgs  = ["splent-io"]
repos = ["your-org/splent_feature_billing"]
```

Once merged, CI rebuilds `index.json`. The workflow runs on a push to
`main` (the commit of `index.json` itself does not count), every 6 hours,
and on demand. Every later `feature:release`, `release:resume` and
`spl:publish` asks for that on-demand rebuild as its last step, so a new
version shows up within a couple of minutes. The request is best effort.
It needs `SPLENT_FORGE_TOKEN` with write access to `splent_index`, and
when it cannot be sent the command says so and the 6-hour schedule picks
the change up. The build runs
[`marketplace:index`](/cli/marketplace/index), which validates at index
time. It resolves your latest semver tag, parses the contract there, and
skips (and reports) repos with no released tag or a broken contract. You
never push data into the marketplace. The index pulls from you.

## 4. Publish your SPL's model (if you maintain a line)

Product lines carry a UVL variability model. You edit it in your own
`splent_spl_<name>/` repository and publish it with one command.
`spl:publish` works on the line, not on a product, so it runs in
detached mode.

```
splent product:deselect
splent login
splent spl:publish my_spl
```

This is the one thing in SPLENT that **does** go through the marketplace,
and the reason it has a login at all.

```
you --(splent CLI, bearer token)--> MARKETPLACE --(one key)--> UVLHub
```

[`spl:publish`](/cli/spl/publish) sends the model to the marketplace,
which relays it to UVLHub on its own key, mints or versions the DOI,
verifies the published file byte for byte against what you sent, and
answers with the DOI it recorded. Identical bytes it has already published
get that same DOI back rather than a second one.

**You never generate a UVLHub API key.** The marketplace holds one for
everybody, so there is no `write_dataset` scope to request, no
`UVLHUB_API_KEY` to export, and nothing on uvlhub.io you need an account
for. If you set that variable in an older workspace, nothing reads it any
more.

The DOI that comes back is written into your model's `metadata.toml`, and
into each product with [`spl:pin`](/cli/spl/pin). `spl:pin` works on one
product, so select each product in turn and pin it there. Publishing does
not move any product onto the new version, and `spl:publish` names the
ones still on the old one.

The upload waits up to 60 seconds for the marketplace to answer. When the
upload was sent but no answer came back in time, the release may still
have completed, so the command does not claim the marketplace was
unreachable. It prints this message instead.

```
The upload of my_spl was sent to the marketplace at <url> but no answer came back within 60 seconds. The release may have completed, so check the product line page on the marketplace before publishing again.
```

For now the CLI prints that message under the generic headline
`Unexpected marketplace error (no status).` and follows it with the
generic advice to retry. Do not retry straight away. Check the product
line page first, and run `spl:publish` again only when the new version is
not there.

The reverse direction, [`spl:fetch`](/cli/spl/fetch), is not
authenticated. It downloads models by DOI straight from UVLHub, which is
how CI and fresh workspaces obtain the `.uvl` files with no account and no
login.

See [`login`](/cli/marketplace/login) for where the token is stored, and
[`whoami`](/cli/marketplace/whoami) for which credential is in use.

## What deliberately does not exist

| Missing on purpose | Why |
|--------------------|-----|
| Upload form / publish API for features | The index is a regenerable cache over released tags. An upload channel would create a second source of truth that can drift from your repo, the exact failure mode SPLENT is designed against. |
| An account to publish a feature | The forge and PyPI already are the distribution and identity layer. `feature:release` is the only publish action for a feature, and there is nothing to sign into. The marketplace login exists for exactly one thing, publishing a variability model, because that is the one operation somebody has to hold a UVLHub key for. |
| A UVLHub key of your own | The marketplace holds one for everybody. Handing every developer a `write_dataset` key was handing out the exact credential the marketplace exists to replace. |
| Manual index edits | If the index is wrong, the fix is in a contract or a tag. Regenerate and it is correct again. Editing `index.json` would only hide the real bug until the next rebuild. |
| Push-based listing | Curation by reviewed pull request keeps the registry auditable and the barrier honest. Releasing well-formed, contracted features is the whole submission process. |

Run [`check:contracts`](/cli/check/contracts) before releasing if your
feature participates in an SPL. It verifies your contract and the UVL
constraints tell the same dependency story.
