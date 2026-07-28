---
layout: default
title: Sources of truth
parent: Foundations
has_children: true
permalink: /foundations/sources-of-truth
nav_order: 2
---

# Sources of truth

SPLENT does not scatter configuration across dozens of files. Four artefacts define the full state of a product. They cover what it is made of, how those pieces relate, where each piece stands in the lifecycle, and how they connect at runtime.

| Source | File | What it governs |
|--------|------|-----------------|
| [pyproject.toml](/foundations/sources-of-truth/pyproject) | `<product>/pyproject.toml` | Identity, versions, feature list, contracts, UVL pointer |
| [UVL feature model](/foundations/sources-of-truth/uvl) | `splent_spl_<core>/<spl>.uvl`, or `.splent_cache/spls/` when it is only being consumed | Variability structure, mandatory/optional features, cross-tree constraints (shared across products) |
| [Feature state](/foundations/sources-of-truth/feature-state) | `<product>/splent.manifest.json` | Lifecycle state of every feature (declared → installed → migrated → active) |
| [Environment files](/foundations/sources-of-truth/env-files) | `docker/.env*` | Runtime configuration (hostnames, ports, credentials, service URLs) |

The first three define **what** a product is. Environment files define **how it runs**. Every CLI command and framework subsystem reads from one or more of these files. Understanding them is essential to understanding how SPLENT works.
