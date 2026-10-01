---
layout: default
title: Feature Discovery
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/discovery
nav_order: 2
---

# Feature Discovery

These commands help you browse and understand the features in your product. Use them to inspect what is declared, check lifecycle states, explore load order, and compare contracts across features.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`feature:list`](/cli/feature/list) | List features declared in the active product's `pyproject.toml` |
| [`feature:status`](/cli/feature/status) | Show lifecycle state of all features. Supports `--integrity`, `--fix`, and `--timeline` flags. |
| [`feature:order`](/cli/feature/order) | Show the topological load order resolved by UVL constraints |
| [`feature:search`](/cli/feature/search) | Search features in the marketplace index, or live on the forge |
| [`feature:versions`](/cli/feature/versions) | List all available versions of a feature on the forge and PyPI |
| [`feature:xray`](/cli/feature/xray) | Deep-inspect a feature's internal structure and metadata |
| [`product:validate`](/cli/product/validate) | Compare feature contracts across the product and report conflicts |
