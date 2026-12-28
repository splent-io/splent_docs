---
layout: default
title: Feature Discovery
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/discovery
nav_order: 2
---

# Feature Discovery

These commands show what your product has and what the forge offers. Use them to see what is declared, where each feature stands, the load order and how two contracts compare.

| Command | What it does |
|---------|--------------|
| [`feature:list`](/cli/feature/list) | Lists the features the selected product declares |
| [`feature:status`](/cli/feature/status) | Shows where every feature stands in its lifecycle |
| [`feature:order`](/cli/feature/order) | Shows the order the features load in |
| [`marketplace:search`](/cli/marketplace/search) | Searches the marketplace index, or the forge live |
| [`feature:info`](/cli/feature/info) | Shows a feature's contract without cloning it |
| [`feature:versions`](/cli/feature/versions) | Lists a feature's versions on the forge and PyPI |
| [`feature:xray`](/cli/feature/xray) | Shows a feature's structure, refinements and hook use |
| [`feature:compat`](/cli/feature/compat) | Compares the contracts of two features |
| [`feature:impact`](/cli/feature/impact) | Shows what a feature depends on and what depends on it, and which products a release would break |
| [`product:validate`](/cli/product/validate) | Checks every contract of the product against the others |
