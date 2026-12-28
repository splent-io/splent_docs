---
layout: default
title: Features
parent: SPLENT overview
permalink: /overview/features
nav_order: 2
---

# Features
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A feature is a versioned Python package that adds one capability to your product. The products of a line share the same released features.

| Part | Files |
|---|---|
| Contract | `pyproject.toml`, what the feature provides, requires and lets others extend |
| Code | `models.py`, `services.py`, `routes.py`, `hooks.py` and the rest |
| Interface | `templates/`, `assets/`, `translations/` |
| Data | `migrations/`, `seeders.py` |
| Server | `docker/`, optional, the feature's own containers, such as Redis or Nginx |

A product lists the feature in its `pyproject.toml` in one of two ways.

| | What it is |
|---|---|
| **Editable** | A checkout at the workspace root, while you work on it |
| **Pinned** | A read-only snapshot of a release, in the cache. Production only takes pinned features |

A feature extends another only through what that one declares, with template hooks, services, signals or a refiner. The contracts are checked before the app starts.

## Commands

| Command | What it does |
|---|---|
| [`feature:create`](/cli/feature/create) | Scaffolds a new feature |
| [`feature:add`](/cli/feature/add), [`feature:attach`](/cli/feature/attach) | Add it to the product, editable or pinned |
| [`feature:refine`](/cli/feature/refine) | Makes it extend another feature |
| [`feature:test`](/cli/feature/test) | Runs its tests in the product |
| [`feature:release`](/cli/feature/release) | Publishes a version |

## See also

- [Feature anatomy](/foundations/feature-anatomy)
- [Editable and pinned features](/foundations/editable-and-pinned)
- [Extensibility](/foundations/extensibility)
