---
layout: default
title: Product Inspection
parent: SPLENT CLI
has_children: true
permalink: /cli/product/inspection
nav_order: 10
---

# Product Inspection

These commands show you the state of your product. They print its configuration, parameters, routes and signals, validate it against its SPL model, run its tests, and compare its scaffold files with the current templates.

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
| [`product:frontend-audit`](/cli/product/frontend-audit) | Audit the npm packages the features' bundles ship against npm's advisories |
| [`product:ui-audit`](/cli/product/ui-audit) | Look at every page in a real browser, at every width and in both themes |
| [`product:test`](/cli/product/test) | Run the features' tests, then the product's own, for one or more products |
| [`product:test-matrix`](/cli/product/test-matrix) | Test a sample of the products a line allows, and find which feature a failure depends on |
| [`product:test-profile`](/cli/product/test-profile) | Show where the tests spend their time, and what to change |
| [`product:drift`](/cli/product/drift) | Show which SPLENT-owned files have drifted from the current templates |
| [`product:sync-template`](/cli/product/sync-template) | Apply template updates to SPLENT-owned product files |
| [`product:signals`](/cli/product/signals) | Show all feature signals and their listeners |
| [`product:clean`](/cli/product/clean) | Full reset, stopping containers, wiping volumes, resetting the database and clearing files |
| [`product:commands`](/cli/product/commands) | List the CLI commands of the features and of the product itself |
| [`check:product`](/cli/check/product) | Validate env vars, symlinks, config overwrites, blueprint registration, and contracts |
