---
layout: default
title: Product Inspection
parent: SPLENT CLI
has_children: true
permalink: /cli/product/inspection
nav_order: 10
---

# Product Inspection

These commands help you understand the current state of a product. Use them to review resolved configuration, list registered routes, validate the product against its SPL model, run tests, and detect drift between scaffold files and the latest templates.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`product:config`](/cli/product/config) | Show the resolved configuration with origin tracing |
| [`product:routes`](/cli/product/routes) | Show all HTTP routes with feature attribution |
| [`product:validate`](/cli/product/validate) | Validate product configuration against the SPL |
| [`product:missing`](/cli/product/missing) | List features required by UVL but not declared |
| [`product:auto-require`](/cli/product/auto-require) | Add missing required features to pyproject |
| [`product:test`](/cli/product/test) | Run all feature tests for one or more products |
| [`product:drift`](/cli/product/drift) | Show which SPLENT-owned files have drifted from the current templates |
| [`product:sync-template`](/cli/product/sync-template) | Apply template updates to SPLENT-owned product files |
| [`product:signals`](/cli/product/signals) | Show all feature signals and their listeners |
| [`product:clean`](/cli/product/clean) | Full reset (stop containers, wipe volumes, reset DB, clear files) |
| [`product:commands`](/cli/product/commands) | List all CLI commands contributed by features |
| [`check:product`](/cli/check/product) | Validate env vars, symlinks, config overwrites, blueprint registration, and contracts |
