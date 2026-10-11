---
layout: default
title: Feature Discovery
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/discovery
nav_order: 2
---

# Feature Discovery

Commands to browse and understand features, in your product or on the forge. Use them to see what is declared, check lifecycle states, read the load order and compare contracts.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`feature:list`](/cli/feature/list) | List the features declared in the selected product's `pyproject.toml` |
| [`feature:status`](/cli/feature/status) | Show the lifecycle state of every feature, with `--integrity`, `--fix` and `--timeline` |
| [`feature:order`](/cli/feature/order) | Show the load order the UVL constraints resolve to |
| [`feature:search`](/cli/feature/search) | Search features in the marketplace index, or live on the forge |
| [`feature:info`](/cli/feature/info) | Show a feature's contract, dependencies and usage without cloning it |
| [`feature:versions`](/cli/feature/versions) | List the versions of a feature on the forge and PyPI |
| [`feature:xray`](/cli/feature/xray) | Inspect a feature's internal structure and metadata |
| [`feature:compat`](/cli/feature/compat) | Compare the contracts of two features |
| [`feature:impact`](/cli/feature/impact) | Show what a feature depends on and what depends on it |
| [`product:validate`](/cli/product/validate) | Check every feature contract of the product against the others |
