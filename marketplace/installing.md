---
layout: default
title: Installing features
parent: SPLENT Marketplace
permalink: /marketplace/installing
nav_order: 3
---

# Installing features
{: .no_toc }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

You use the marketplace from the terminal too. Search the index, read a feature's contract, and install it into the selected product.

```bash
splent marketplace:search --requires notes
splent feature:info reports
splent feature:install splent-io/splent_feature_reports
```

| Command | What it does |
|---------|--------------|
| [`marketplace:search`](/cli/marketplace/search) | Searches by text, category, archetype, tag, or what a feature provides or requires |
| [`feature:info`](/cli/feature/info) | Shows a feature's contract card and the install command, without cloning it |
| [`feature:install`](/cli/feature/install) | Clones, registers, configures and starts the feature, with its dependencies |

Every feature in the index says where its code lives. A feature on SPLENT's own forge installs as `org/repo`, and one on any other host keeps the host in front, the way the marketplace shows it.

```bash
splent feature:install github.com/acme/splent_feature_notes
```

---

## Where the index comes from
{: #where-the-index-comes-from }

The CLI reads the workspace copy first, `.splent_cache/marketplace/index.json`. Without it, or with `--refresh`, it fetches `SPLENT_INDEX_URL`.

```
SPLENT_INDEX_URL=https://git.splent.io/splent-io/splent_index/raw/branch/main/index.json
```

Failing both, it asks the forge live. `feature:info` then reads the feature's `pyproject.toml` at its latest tag, and `marketplace:search` lists the organisation's repositories without filters.

Build your own copy whenever you like. `--local` indexes the editable features and models of your workspace, offline.

```bash
splent marketplace:index
splent marketplace:index --local
```

See [`marketplace:index`](/cli/marketplace/index).

---

## Where a feature is installed from
{: #dev-and-prod }

| Environment | Installs from |
|-------------|---------------|
| Development | Git tags on the forge, cached under `.splent_cache/`, or an editable clone at the workspace root |
| Production | PyPI, with the git tag as fallback. [`product:build`](/cli/product/build) fails only when a feature has no version, or a pinned version is on neither |

---

## Installing a private feature
{: #private-features }

Set the token of the host the feature lives on in the workspace `.env`, `SPLENT_FORGE_TOKEN` for SPLENT's own forge and `SPLENT_TOKEN_github_com` or `GITHUB_TOKEN` for GitHub, and `feature:install` and the live search authenticate. See [Tokens setup](/cli/env/tokens). A private feature is not in the public index, so install it by its reference, or build an index that covers your organisation too.

```bash
splent marketplace:index --org splent-io --org my-company
```

{: .warning }
> Name `splent-io` as well. An explicit `--org` replaces the default, and the result overwrites the workspace index. To keep the workspace index, write elsewhere with `--output`.
