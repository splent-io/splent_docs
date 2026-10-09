---
layout: default
title: Installing features
parent: Marketplace
permalink: /marketplace/installing
nav_order: 3
---

# Installing features
{: .no_toc }

Consume the marketplace without leaving the terminal. Search the index,
inspect a contract, install into the active product.

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## The three commands

| Command | What it does |
|---------|-------------|
| [`feature:search`](/cli/feature/search) | Search the index by text, category, archetype, tag, or by what a feature provides/requires. Instant and offline once an index is available. |
| [`feature:info`](/cli/feature/info) | The full contract card of a feature (provides, requires, used-by, PyPI state) without cloning it. Tells you the exact install command for the active product. |
| [`feature:install`](/cli/feature/install) | Clone, register, configure and start the feature in the active product, resolving hard dependencies recursively. |

A typical session looks like this.

```
splent feature:search --requires auth
splent feature:info signup
splent feature:install splent-io/splent_feature_signup
```

## Where the index comes from

The CLI resolves the index **local-first**.

1. The workspace copy at `.splent_cache/marketplace/index.json`.
2. The URL in `SPLENT_INDEX_URL`, when set.

   ```
   SPLENT_INDEX_URL=https://git.splent.io/splent-io/splent_index/raw/branch/main/index.json
   ```

3. The live forge. `feature:info` reads the feature's `pyproject.toml`
   live at its latest tag whenever the index has no entry for it, so a
   feature missing from the index is still found. `feature:search` goes
   live only when there is no index at all. It then lists the
   organisation's repositories (`splent-io` on `git.splent.io` by
   default), and filters such as `--requires` and `--category` are
   ignored, because they need an index.

Build the local copy yourself whenever you want. By default
`marketplace:index` reads every feature contract at its latest tag on the
forge and the product lines from the marketplace, so it needs the
network. `--local` indexes the editable features and the SPL models the
workspace knows instead. Features are read without the network, and an
SPL model missing from disk is downloaded by DOI when possible and
skipped with a warning otherwise.

```
splent marketplace:index
splent marketplace:index --local
```

See [`marketplace:index`](/cli/marketplace/index) for all sources and
options.

## Dev versus prod

- **Development** installs from **git tags on the forge**. `feature:install` fetches
  the released tags, caches the chosen version under `.splent_cache/`, and
  registers it in the product (or clones it editable at the workspace
  root). PyPI is not involved.
- **Production** installs from **PyPI**, with the **git tag** as the
  fallback. [`product:build`](/cli/product/build) builds the production
  image by `pip install`-ing every pinned feature, from PyPI when the
  release is there and from its tag on the forge otherwise. Its pre-flight
  checks both channels. It fails only when a feature has no version, or
  when a pinned version is on neither channel. A feature found only as a
  tag is reported and the build goes on. Releasing to PyPI is part of
  [`feature:release`](/cli/feature/release).

## Private features

Features in private repositories on the forge work through the same flow. Set
`SPLENT_FORGE_USER` (your forge username) and `SPLENT_FORGE_TOKEN` in the
workspace `.env` (`GITHUB_USER` and `GITHUB_TOKEN` are still read as
fallbacks) so
`feature:install`, `feature:clone` and the live search can authenticate
(a token also raises the API rate limit for public repos). See
[Tokens setup](/cli/tokens-setup). A private feature will not appear in
the public index. Install it by its `org/repo` name directly, or build an
index that covers your own org as well.

```
splent marketplace:index --org splent-io --org my-company
```

Name `splent-io` too. An explicit `--org` replaces the default
organisation, and the result overwrites the workspace index, so
`--org my-company` alone would hide every official feature from
`feature:search`. To build a private index without touching the
workspace one, write it to another file with `--output`.
