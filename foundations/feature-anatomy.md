---
layout: default
title: Feature anatomy
parent: Foundations
has_children: true
permalink: /foundations/feature-anatomy
nav_order: 2
---

# Feature anatomy

A feature in SPLENT is an **independent, self-contained Python package** that adds a specific capability to a product. It ships its own models, routes, templates, migrations, assets, tests, and configuration.

- [Archetypes](/foundations/feature-anatomy/archetypes) — the four feature types (full, light, config, service)
- [Directory structure](/foundations/feature-anatomy/directory-structure) — files, folders, and Docker infrastructure
- [Key files](/foundations/feature-anatomy/key-files) — what each file does, with real examples
- [Contract and dependencies](/foundations/feature-anatomy/contract) — the feature contract, extension points, dependency rules, naming conventions

A feature is **not** a plugin or a loose collection of files. It is a formally defined variability unit in a Software Product Line, with declared dependencies, a versioned API surface, and an observable [lifecycle](/foundations/feature-lifecycle).
