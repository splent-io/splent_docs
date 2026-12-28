---
layout: default
title: Workspace
parent: SPLENT CLI
has_children: true
permalink: /cli/workspace
nav_order: 25
---

# Workspace
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

These commands work on every folder at the workspace root at once.

| Command | What it does |
|---------|--------------|
| [`workspace:status`](/cli/workspace/status) | Shows the products, features and product lines, and how each product uses each feature |
| [`workspace:sync`](/cli/workspace/sync) | Updates every checkout and clones what the marketplace offers that the workspace lacks |

---

## What each folder is
{: #what-each-folder-is }

Every command reads what a folder holds and ignores the folder's name.

| A folder is | When it holds | Its name is |
|-------------|---------------|-------------|
| A feature | A `pyproject.toml` with `[tool.splent.contract]` | Its package, the folder under `src/<namespace>/` |
| A product | A `pyproject.toml` whose `[tool.splent]` lists `features` or names an `spl` | Its `[project].name` |
| A product line | A `metadata.toml` with an `[spl]` table | Its `[spl].name` |
| The toolchain | A `pyproject.toml` named `splent_framework` or `splent_cli` | That name |

A repository called `hub` can hold the product `hub_app`, and one called `OFELIA` the feature `ofelia`. A product refers to a feature by its namespace and package, as in `acme/ofelia@v1.0.0`, whatever folder its checkout is in.

A feature's short name drops `splent_feature_` when it has it, so `splent_feature_accounts` is `accounts` and `ofelia` stays `ofelia`. A short name the CLI does not find among the features in reach is read as SPLENT's own, so `accounts` means `splent_feature_accounts`.

### Names Docker takes
{: #docker-names }

Containers, images and Compose projects allow only lower case letters, digits, `_`, `-` and `.`. A product's name is converted when it breaks that rule, so a product called `POPEYE` runs in the container `popeye_web` and the image `popeye:latest`.

### A product in a folder of another name
{: #product-folder }

A product can be cloned into any folder. `SPLENT_APP` names the product and `SPLENT_APP_DIR` its folder, and [`product:select`](/cli/product/select) writes both. The production image needs neither, since it copies the product into a folder called like it.
