---
layout: default
title: Foundations
has_children: true
permalink: /foundations
nav_order: 3
---

# Foundations

The concepts the CLI and the framework are built on. Read them before you work with either, and come back when something surprises you.

**Features**

- [Feature anatomy](/foundations/feature-anatomy), what a feature is, its archetypes, files and contract
- [Feature lifecycle](/foundations/feature-lifecycle), states, transitions, guards, signals and the manifest
- [Extensibility](/foundations/extensibility), compose, extend or refine, template hooks, the service locator and validation
- [Feature testing](/foundations/feature-testing), test environment, fixtures, test levels and running tests
- [Feature settings](/foundations/feature-settings), where a feature declares what it reads, and how a product overrides it
- [Features that run a server](/foundations/feature-docker-services), one instance of a feature's containers per product

**Products**

- [Sources of truth](/foundations/sources-of-truth), `pyproject.toml`, the UVL model, `splent.manifest.json` and the env files
- [Editable and pinned features](/foundations/editable-and-pinned), working copies, released versions, and what production accepts
- [Features from any forge](/foundations/feature-sources), GitHub, GitLab, Gitea and Forgejo features in one product
- [Build, deploy and release](/foundations/build-deploy-release), the three production commands and how they fit together
- [Continuous delivery](/foundations/continuous-delivery), checks on every push, upgrade pull requests and automatic deployment
- [Testing a whole product line](/foundations/testing-a-line), finding what breaks only in some products, explained from scratch
- [Port offset](/foundations/port-offset), a host port per product, derived from its name
- [Env placeholders](/foundations/env-placeholders), `__PRODUCT__` and `__FEATURE_HOST_DIR__`, filled in during the merge

**Content**

- [Translations](/foundations/translations), the product's language, translatable strings and shipping catalogues
- [Markdown and code](/foundations/markdown), one sanitised renderer for written material, with server-side highlighting
