---
layout: default
title: Installing features
parent: SPLENT Marketplace
permalink: /marketplace/installing
nav_order: 3
---

# Installing features
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Search the index, read a feature's contract and install it into the selected product, all from the terminal.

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

A feature on SPLENT's own forge installs as `org/repo`. For any other host, put the host in front.

```bash
splent feature:install github.com/acme/splent_feature_notes
```

---

## Where the index comes from
{: #where-the-index-comes-from }

The CLI tries these in order.

1. The workspace copy, `.splent_cache/marketplace/index.json`. `--refresh` skips it.
2. `SPLENT_INDEX_URL`, when it is set. What it downloads becomes the workspace copy.
3. The forge, live. `feature:info` reads the feature's `pyproject.toml` at its latest tag, and `marketplace:search` lists the organization's repositories without filters.

To read the published index, set this in the workspace `.env`.

```
SPLENT_INDEX_URL=https://git.splent.io/splent-io/splent_index/raw/branch/main/index.json
```

You can also build your own copy. `--local` indexes the editable features and models of your workspace, offline.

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

Set the token of the feature's host in the workspace `.env`. See [Tokens setup](/cli/env/tokens).

| Host | Variable |
|------|----------|
| SPLENT's own forge | `SPLENT_FORGE_TOKEN` |
| GitHub | `SPLENT_TOKEN_github_com` or `GITHUB_TOKEN` |

A private feature is not in the public index. Install it by its reference, or build an index that covers your organization too.

```bash
splent marketplace:index --org splent-io --org my-company
```

{: .warning }
> Name `splent-io` as well, because an explicit `--org` replaces the default. The result overwrites the workspace index. To keep that one, write elsewhere with `--output`.
