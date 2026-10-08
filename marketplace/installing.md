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

3. With no index at all, `feature:info` falls back to reading the
   feature's `pyproject.toml` live from the forge at its latest tag, and
   `feature:search` falls back to listing the organisation's repositories
   live on the forge (`splent-io` on `git.splent.io` by default).

Build the local copy yourself whenever you want. By default
`marketplace:index` reads every feature contract at its latest tag on the
forge and the product lines from the marketplace, so it needs the
network. `--local` is the offline path. It indexes the editable features
and the SPL models already in the workspace instead.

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
the public index; install it by its `org/repo` name directly, or build a
private index over your own org with
`splent marketplace:index --org my-company`.
