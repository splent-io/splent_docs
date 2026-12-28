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
| [`product:missing`](/cli/product/missing) | List the features the model requires and the product lacks, or add them |
| [`product:compare`](/cli/product/compare) | Compare two products by their features |
| [`product:diagram`](/cli/product/diagram) | Draw the product as a PlantUML diagram |
| [`product:locust`](/cli/product/locust) | Start or stop a Locust load test |
| [`product:frontend-audit`](/cli/product/frontend-audit) | Audit the npm packages the features' bundles ship against npm's advisories |
| [`product:ui-audit`](/cli/product/ui-audit) | Look at every page in a real browser, at every width and in both themes |
| [`product:test`](/cli/product/test) | Run the features' tests, then the product's own, for one or more products |
| [`product:test-profile`](/cli/product/test-profile) | Show where the tests spend their time, and what to change |
| [`product:drift`](/cli/product/drift) | Show which SPLENT-owned files have drifted from the current templates |
| [`product:sync-template`](/cli/product/sync-template) | Apply template updates to SPLENT-owned product files |
| [`product:signals`](/cli/product/signals) | Show all feature signals and their listeners |
| [`product:clean`](/cli/product/clean) | Full reset, stopping containers, wiping volumes, resetting the database and clearing files |
| [`product:commands`](/cli/product/commands) | List the CLI commands of the features and of the product itself |
| [`check:product`](/cli/check/product) | Validate env vars, symlinks, config overwrites, blueprint registration, and contracts |
