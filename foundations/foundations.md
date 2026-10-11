---
layout: default
title: Foundations
has_children: true
permalink: /foundations
nav_order: 3
---

# Foundations

The concepts the CLI and the framework are built on. Read them before working with either.

**Features**

- [Feature anatomy](/foundations/feature-anatomy). What a feature is, its archetypes, files and contract
- [Feature lifecycle](/foundations/feature-lifecycle). States, transitions, guards, signals and the manifest
- [Extensibility](/foundations/extensibility). Compose, extend or refine, template hooks, the service locator and validation
- [Feature testing](/foundations/feature-testing). Test environment, fixtures, test levels and running tests
- [Feature settings](/foundations/feature-settings). Where a feature declares what it reads, and how a product overrides it
- [Features that run a server](/foundations/feature-docker-services). One instance of a feature's containers per product

**Products**

- [Sources of truth](/foundations/sources-of-truth). `pyproject.toml`, the UVL model, `splent.manifest.json` and the env files
- [Editable and pinned features](/foundations/editable-and-pinned). Working copies, released versions, and what production accepts
- [Build, deploy and release](/foundations/build-deploy-release). The three production commands and how they fit together
- [Continuous delivery](/foundations/continuous-delivery). Checks on every push, upgrade pull requests and automatic deployment
- [Port offset](/foundations/port-offset). A host port per product, derived from its name
- [Env placeholders](/foundations/env-placeholders). `__PRODUCT__` and `__FEATURE_HOST_DIR__`, filled in during the merge

**Content**

- [Translations](/foundations/translations). The product's language, translatable strings and shipping catalogues
- [Markdown and code](/foundations/markdown). One sanitised renderer for written material, with server-side highlighting
