---
layout: default
title: Workspace and CLI
parent: SPLENT overview
permalink: /overview/workspace-and-cli
nav_order: 7
---

# Workspace and CLI
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

The workspace is the directory where you work, and the CLI is the tool you work with. A server that only runs a product needs neither.

## The workspace

```
splent_workspace/
├── splent_framework/          the framework
├── splent_cli/                the CLI
├── splent_feature_<name>/     a feature you are editing
├── splent_spl_<name>/         a product line you are editing
├── <product>/                 your products
├── .splent_cache/             read-only snapshots of pinned features, and downloaded models
└── .env                       your tokens and workspace settings
```

## The CLI

`make setup` in `splent_cli/` builds the CLI's container and opens its shell, with the workspace mounted at `/workspace`. Run every `splent` command there.

| Commands | Work on |
|---|---|
| `spl:*` | Product lines |
| `feature:*` | Features |
| `product:*` | Products and their containers |
| `feature:release`, `product:release`, `release:*` | Delivery |
| `splent doctor` | The whole workspace |

`product:create`, `feature:create` and the deploy bundle use the templates of the CLI that runs. That is the `splent_cli/` checkout in the container `make setup` builds, or the installed package when the CLI comes from PyPI. In that case a `splent_cli` checkout in the workspace is ignored.

## Sources of truth

Four files hold the state of a product, and the CLI reads and writes them for you.

| File | Holds |
|---|---|
| `pyproject.toml` | The product's features, versions and settings |
| The UVL model | What the line allows |
| `splent.manifest.json` | The state of each feature in the product |
| The env files | How the product runs on this machine |

## See also

- [Getting started](/getting-started)
- [Sources of truth](/foundations/sources-of-truth)
- [The cache](/cache)
