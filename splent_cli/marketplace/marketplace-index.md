---
layout: default
title: marketplace:index
parent: Marketplace
grand_parent: SPLENT CLI
permalink: /cli/marketplace/index
nav_order: 1
---

# marketplace:index
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`marketplace:index` builds the marketplace index, one `index.json` with the contract of every released feature, every published SPL model and every released product. [`marketplace:search`](/cli/marketplace/search), [`feature:info`](/cli/feature/info) and the marketplace web app read it. It is a cache, so when in doubt, rebuild it.

```bash
splent marketplace:index
```

```
  marketplace:index
  ────────────────────────────────────────────────────────────
  source   git.splent.io/splent-io
  index    indexing splent-io/splent_feature_accounts
  index    indexing splent-io/splent_feature_notes
  spls     marketplace: https://marketplace.splent.io

  features   2
  spls       1

  ✅ Index written to /workspace/.splent_cache/marketplace/index.json
```

It reads each `splent_feature_*` repository's contract at its latest released tag, and each SPL line the marketplace publishes at the DOI it publishes.

A repository of the organisation that declares `[tool.splent].features` and is not a feature is a product. Its version, its features and its line come from its latest released tag, and its description and `README.md` from its default branch, so the marketplace shows the same text as the repository.

---

## Indexing your workspace offline

```bash
splent marketplace:index --local
```

`--local` indexes the editable features at the workspace root and every SPL model the workspace knows, from working copies, the cache, product pins and the sample SPL. A model missing from disk is downloaded by DOI when possible, and otherwise indexed without its parsed model, with a warning.

---

## Indexing other organisations

```bash
splent marketplace:index --org my-org --repo other-org/splent_feature_billing
```

Both can be repeated. `--repo` adds one repository outside the organisations, such as a third-party feature.

Features can live on any host. Write the host in front, as in a product's feature list.

```bash
splent marketplace:index --org github.com/acme --repo gitlab.com/other/splent_feature_billing
```

Each entry of the index records its `host` and the `ref` to install it by. The marketplace shows the host on every card and sheet, and its install command uses that `ref`, so `feature:install` fetches the feature from where it lives. The token for each host comes from its own variable, see [Tokens setup](/cli/tokens-setup).

```bash
splent marketplace:index --product github.com/acme/campus_site
```

`--product` adds one product outside the organisations. Theirs are found on their own. It is read with `git`, so the API limit of its host never stops the build, and one that does not answer keeps the entry it had.

---

## Building the published index

```bash
splent marketplace:index --registry registry.toml --output ./public/index.json
```

```toml
[registry]
orgs  = ["splent-io", "github.com/acme"]
repos = ["gitlab.com/some-org/splent_feature_billing"]
products = ["github.com/acme/campus_site"]
```

The registry file names the sources the index always reads, such as the official organisation.

Without `--local`, the build also reads the features listed in the marketplace at `SPLENT_MARKETPLACE_URL`, from its public `/api/v1/features`. [`feature:release`](/cli/feature/release#listing-in-the-marketplace) adds them. `sources.listed` in the index names them. A listed repository that cannot be read, has no released tag or has a broken contract is reported under `source(s) could not be indexed` and never stops the build, since anyone can list one.

---

## Advanced

{: .note }
> Set `SPLENT_FORGE_TOKEN`, or `GITHUB_TOKEN`, to raise the forge's API rate limit and to reach private repositories. `--no-pypi` skips the check of each feature on PyPI, which saves many network calls.

{: .note }
> A build that hits a rate limit, a missing organisation or an unreadable marketplace stops before writing, so a good index is never replaced by a partial one. The file is written atomically for the same reason.

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `--org ORG` | A forge organisation to index. Repeatable. Defaults to `SPLENT_DEFAULT_ORG`, then `splent-io` |
| `--repo ORG/REPO` | One more repository to index. Repeatable |
| `--product ORG/REPO` | One more product to index. Repeatable |
| `--registry FILE` | A `registry.toml` with the `orgs`, `repos` and `products` to index |
| `--local` | Index the workspace instead of the forge and the marketplace |
| `--output PATH` | Where to write. Defaults to `.splent_cache/marketplace/index.json` |
| `--no-pypi` | Skip the PyPI check |

### What the index holds

| For each | It holds |
|----------|----------|
| Feature | The contract (provides, requires, extensible, docker), the archetype, description, category, tags, the settings of `[tool.splent.config]`, the latest tag, PyPI presence, `used_by` and the repository |
| SPL | The DOI and the parsed UVL (mandatory and optional features, alternative groups, constraints) |
| Product | Its line, its features, the latest tag, the description, the `README.md` and the repository |
| Index | The collisions, features that provide the same route, service or model |

### Errors

It exits 1, and writes nothing, on these.

| Message | What to do |
|---------|------------|
| `Org '<org>' not found or not accessible.` | Check the name, `splent-io` and not `splent_io`, and that your token can see it |
| `Forge API rate limit exceeded.` | Set `SPLENT_FORGE_TOKEN` and run it again |
| `Could not read the SPL lines. ...` | Check that the marketplace at `SPLENT_MARKETPLACE_URL` answers |
| `Could not read the listed features. ...` | The same |

A repository with no released tag is listed under `source(s) could not be indexed` and skipped. An SPL line whose name is not lowercase letters, digits and underscores is skipped with a warning.

---

## See also

- [Marketplace](/cli/marketplace#the-model) explains how the CLI picks the local copy or `SPLENT_INDEX_URL`.
- [`marketplace:search`](/cli/marketplace/search) searches the index.
