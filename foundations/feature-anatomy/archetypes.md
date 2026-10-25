---
layout: default
title: Archetypes
parent: Feature anatomy
grand_parent: Foundations
permalink: /foundations/feature-anatomy/archetypes
nav_order: 1
---

# Feature archetypes
{: .no_toc }

Not every feature needs models, migrations and a full UI. SPLENT recognises four archetypes, and `feature:create --type <type>` scaffolds each one. The default is `full`.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Overview

| Type | Purpose | Examples | Key files |
|------|---------|----------|-----------|
| **full** | Domain features with CRUD, UI and database | notes, shop, recipes | models, routes, services, repositories, hooks, signals, commands, seeders, templates, assets, migrations |
| **light** | UI without tables of its own | dashboard, landing, help | routes, hooks, templates |
| **config** | Infrastructure that only injects configuration | cache, proxy, cdn | `config.py` only |
| **service** | Backend logic without UI | mailer, indexer | services, config, commands, signals |

[`feature:contract`](/cli/feature/contract) infers the archetype from the source and records it in the contract.

---

## full

Owns a database table and has a user-facing UI, so it needs models, migrations, routes, templates and the full test suite. The usual type for domain features. `splent_feature_notes` (notes and the screens to write them, the `Notes` model) and `splent_feature_shop` (a content type with public pages and admin screens) are full.

---

## light

Adds UI (routes, templates, hooks) without owning tables. It may build on another feature's data or serve view-only pages. `splent_feature_dashboard` (a page that shows what other features count) and `splent_feature_landing` (a front page built from the slots other features fill) are light.

---

## config

Configures an external service. It only needs `config.py` with `inject_config()` to put env vars into `app.config`, and may ship a compose file for the service. `splent_feature_cache` (the Redis URL), `splent_feature_proxy` (the reverse proxy) and `splent_feature_cdn` (the address assets are served from) are config.

---

## service

Provides backend logic without a UI, such as sending mail, processing queues or calling APIs. It has services, config, signals and CLI commands, and no routes or templates. `splent_feature_mailer` (SMTP) and `splent_feature_indexer` (a search engine with a Docker stack of its own) are service features.

---

## See also

- [Directory structure](/foundations/feature-anatomy/directory-structure). What each archetype generates
- [`feature:create`](/cli/feature/create). Scaffold a new feature
