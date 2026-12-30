---
layout: default
title: Marketplace
parent: SPLENT CLI
has_children: true
permalink: /cli/marketplace
nav_order: 12
---

# Marketplace
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

These commands build and search the feature index, and log you in to publish SPL models. The web catalog, the UVL configurator and third-party publishing are in the [Marketplace](/marketplace) section.

| Command | What it does |
|---------|--------------|
| [`marketplace:index`](/cli/marketplace/index) | Builds `index.json` from the forge, a registry file or your workspace |
| [`marketplace:search`](/cli/marketplace/search) | Searches the index, or lists a forge organisation live |
| [`marketplace:status`](/cli/marketplace/status) | Shows what everything published was proven with, and what is behind |
| [`marketplace:upgrade`](/cli/marketplace/upgrade) | Has the lines and products that are behind catch up |
| [`login`](/cli/marketplace/login) | Logs in to a marketplace and stores the token |
| [`whoami`](/cli/marketplace/whoami) | Shows who you are and which token is in use |
| [`logout`](/cli/marketplace/logout) | Revokes the token and removes it |
| [`feature:info`](/cli/feature/info) | Shows a feature's contract without cloning it |
| [`check:contracts`](/cli/check/contracts) | Checks that contracts and UVL constraints agree on dependencies |

---

## The model
{: #the-model }

| What | How it gets there |
|------|-------------------|
| A feature, yours or a third party's | [`feature:release`](/cli/feature/release) tags the repository, uploads to the forge and PyPI and, when you are signed in, lists the feature in the marketplace |
| An SPL model | [`spl:publish`](/cli/spl/publish) sends the `.uvl` to the marketplace, which publishes it on UVLHub with its own key and returns the DOI |
| The index | [`marketplace:index`](/cli/marketplace/index) builds it from each feature's contract at its latest tag and from the SPL lines the marketplace publishes |

`marketplace:search` and `feature:info` read `.splent_cache/marketplace/index.json` when it exists. They fetch `SPLENT_INDEX_URL` only when that copy is missing or with `--refresh`, and keep the download. The published build is at `https://git.splent.io/splent-io/splent_index/raw/branch/main/index.json`.

---

## Choosing the marketplace

| Variable | Effect |
|----------|--------|
| `SPLENT_MARKETPLACE_URL` | The marketplace to talk to, `https://marketplace.splent.io` by default. `login`, `whoami` and `logout` also take `--registry URL` |
| `SPLENT_MARKETPLACE_TOKEN` | A token that wins over the stored one, handy in CI |
| `SPLENT_CREDENTIALS` | The path of the credential store, see [where the token is stored](/cli/marketplace/login#where-the-token-is-stored) |

Tokens are kept per marketplace. A local one answers at `http://splent_marketplace_app_web:5000` from inside `splent_cli_container` and at `http://localhost:5818` from the host.

{: .note }
> The `--registry` of `marketplace:index` is something else, the path of a `registry.toml`.
