---
layout: default
title: Product
parent: SPLENT overview
permalink: /overview/product
nav_order: 3
---

# Product
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A product is one configuration of a product line. It holds the features it selects, the version of each, and its own name, settings and base templates. Almost all of its behavior comes from its features.

```
<product>/
├── pyproject.toml          the features, their versions, the model's DOI, settings
├── src/<product>/          config.py, base templates, static files
├── docker/                 Compose files and Dockerfiles, development and production
├── deploy/                 the deploy bundle, written by product:build
└── splent.manifest.json    the state of each feature in this product
```

| In `pyproject.toml` | Holds |
|---|---|
| `features`, `features_dev`, `features_prod` | The features |
| `[tool.splent.spl_model]` | The version of the model it derives from |
| `[tool.splent.config]` | The product's settings |
| `[tool.splent.runtime]` | The framework and CLI versions its image installs |

The selection must satisfy the model, and is checked before it is applied. The product's only code at startup is a call to `create_splent_app`.

## Commands

| Command | What it does |
|---|---|
| [`product:create`](/cli/product/create) | Creates a product of a line |
| [`product:configure`](/cli/product/configure) | Chooses its features, checked against the model |
| [`product:resolve`](/cli/product/resolve) | Fetches and links the pinned features |
| [`product:validate`](/cli/product/validate) | Checks the configuration and the contracts |
| [`product:env`](/cli/product/env) | Writes its environment from every layer's settings |

## See also

- [`pyproject.toml`](/foundations/sources-of-truth/pyproject)
- [Sources of truth](/foundations/sources-of-truth)
