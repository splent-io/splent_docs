---
layout: default
title: Foundations
has_children: true
permalink: /foundations
nav_order: 3
---

# Foundations

Core concepts that underpin the SPLENT ecosystem. Understanding these is essential before working with the CLI or the framework.

- [Feature anatomy](/foundations/feature-anatomy). What a feature is, archetypes, directory structure, key files, contracts
- [Feature lifecycle](/foundations/feature-lifecycle). States, transitions, guards, signals, manifest
- [Extensibility](/foundations/extensibility). Refine, extend or compose, template hooks, refinement, service locator, extension points, validation
- [Feature testing](/foundations/feature-testing). Test environment, fixtures, test levels, running tests
- [Sources of truth](/foundations/sources-of-truth). `pyproject.toml`, UVL, and `splent.manifest.json`
- [Editable and pinned features](/foundations/editable-and-pinned). Working copies versus released versions, how to switch between them, and what production accepts
- [Build, deploy and release](/foundations/build-deploy-release). The three production commands, what each one reads and writes, and how they fit together
- [Port offset](/foundations/port-offset). Automatic port adjustment per product to avoid collisions
- [Env placeholders](/foundations/env-placeholders). `__PRODUCT__` and `__FEATURE_HOST_DIR__` automatic substitutions during merge
