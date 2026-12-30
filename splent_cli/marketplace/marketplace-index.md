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

`marketplace:index` builds the marketplace index, one `index.json` with the contract of every released feature, every published SPL model and every released product. [`marketplace:search`](/cli/marketplace/search), [`feature:info`](/cli/feature/info) and the marketplace web app read it. It is a cache you can rebuild at any time.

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

| Source | Command |
|--------|---------|
| The `splent-io` organisation and the marketplace | `splent marketplace:index` |
| Your workspace, offline | `splent marketplace:index --local` |
| Another organisation, on any host | `splent marketplace:index --org github.com/acme` |
| One more feature | `splent marketplace:index --repo gitlab.com/other/splent_feature_billing` |
| One more product | `splent marketplace:index --product github.com/acme/campus_site` |
| A list of sources in a file | `splent marketplace:index --registry registry.toml` |

---

## What it reads

| Entry | Read from |
|-------|-----------|
| Feature | Each `splent_feature_*` repository, at its latest released tag |
| SPL | Each line the marketplace publishes, at the DOI it publishes. Its [releases](/foundations/line-releases) from the tags of `splent_spl_*` in the `splent-io` organisation |
| Product | Each repository that declares `[tool.splent].features` and is not a feature. Version, features and line from its latest released tag, description and `README.md` from its default branch |

Without `--local`, it also reads the features listed in the marketplace at `SPLENT_MARKETPLACE_URL`, from its public `/api/v1/features`. [`feature:release`](/cli/feature/release#listing-in-the-marketplace) adds them, and `sources.listed` in the index names them. One that cannot be indexed never stops the build.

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

Without a host in front, the name belongs to the default forge. The token for each host comes from its own variable, see [Tokens setup](/cli/env/tokens).

Each entry of the index records its `host` and the `ref` to install it by, so `feature:install` fetches the feature from where it lives.

The products of an organisation are found on their own. One added with `--product` is read with `git`, so the API limit of its host never stops the build, and one that does not answer keeps the entry it had.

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

The registry file names the sources the index always reads.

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

[The token of each host](/cli/env/tokens#other-hosts) raises its rate limit and reaches private repositories. `--no-pypi` saves many network calls.

### What the index holds

| For each | It holds |
|----------|----------|
| Feature | The contract (provides, requires, extensible, docker), the archetype, description, category, tags, the settings of `[tool.splent.config]`, the latest tag, PyPI presence, `used_by` and the repository |
| SPL | The DOI, the parsed UVL (mandatory and optional features, alternative groups, constraints) and each release, with its features and what it changed |
| Product | Its line, the release it follows, its features, the latest tag, the description, the `README.md` and the repository |
| Index | The collisions, features that provide the same route, service or model |

### Errors

It exits 1 on these, and leaves the previous index as it was.

| Message | What to do |
|---------|------------|
| `Org '<org>' not found or not accessible.` | Check the name, `splent-io` and not `splent_io`, and that your token can see it |
| `Forge API rate limit exceeded.` | Set `SPLENT_FORGE_TOKEN` and run it again |
| `Could not read the SPL lines. ...` | Check that the marketplace at `SPLENT_MARKETPLACE_URL` answers |
| `Could not read the listed features. ...` | The same |

A repository that cannot be read, has no released tag or has a broken contract is listed under `source(s) could not be indexed` and skipped. An SPL line whose name is not lowercase letters, digits and underscores is skipped with a warning.

[Marketplace](/cli/marketplace#the-model) explains when the CLI reads the local copy and when `SPLENT_INDEX_URL`.
