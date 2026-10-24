---
layout: default
title: Product Inspection
parent: SPLENT CLI
has_children: true
permalink: /cli/product/inspection
nav_order: 10
---

# Product Inspection

Commands that show the state of a product. They print its configuration and routes, validate it against its SPL model, run its tests, and compare its scaffold files with the current templates.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`product:config`](/cli/product/config) | Show the resolved configuration with origin tracing |
| [`product:params`](/cli/product/params) | Show each parameter of the product's features, its value and the layer it comes from |
| [`product:routes`](/cli/product/routes) | Show all HTTP routes with feature attribution |
| [`product:validate`](/cli/product/validate) | Validate product configuration against the SPL |
| [`product:missing`](/cli/product/missing) | List features required by UVL but not declared |
| [`product:auto-require`](/cli/product/auto-require) | Add missing required features to pyproject |
| [`product:test`](/cli/product/test) | Run the features' tests, then the product's own, for one or more products |
| [`product:drift`](/cli/product/drift) | Show which SPLENT-owned files have drifted from the current templates |
| [`product:sync-template`](/cli/product/sync-template) | Apply template updates to SPLENT-owned product files |
| [`product:signals`](/cli/product/signals) | Show all feature signals and their listeners |
| [`product:clean`](/cli/product/clean) | Full reset (stop containers, wipe volumes, reset DB, clear files) |
| [`product:commands`](/cli/product/commands) | List all CLI commands contributed by features |
| [`check:product`](/cli/check/product) | Validate env vars, symlinks, config overwrites, blueprint registration, and contracts |
