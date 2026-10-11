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
| **full** | Domain features with CRUD, UI and database | auth, events, team | models, routes, services, repositories, hooks, signals, commands, seeders, templates, assets, migrations |
| **light** | UI without tables of its own | signup, admin, search | routes, hooks, templates |
| **config** | Infrastructure that only injects configuration | redis, session_redis, nginx | `config.py` only |
| **service** | Backend logic without UI | mail, elasticsearch | services, config, commands, signals |

[`feature:contract`](/cli/feature/contract) infers the archetype from the source and records it in the contract.

---

## full

Owns a database table and has a user-facing UI, so it needs models, migrations, routes, templates and the full test suite. The usual type for domain features. `splent_feature_auth` (sign-in, the `User` model) and `splent_feature_events` (a content type with public pages and admin screens) are full.

---

## light

Adds UI (routes, templates, hooks) without owning tables. It may build on another feature's data or serve view-only pages. `splent_feature_signup` (self-registration on top of auth's `User`) and `splent_feature_admin` (the admin shell that renders what other features register) are light.

---

## config

Configures an external service. It only needs `config.py` with `inject_config()` to put env vars into `app.config`, and may ship a compose file for the service. `splent_feature_redis` (the Redis URL), `splent_feature_session_redis` (the session backend) and `splent_feature_nginx` (the reverse proxy) are config.

---

## service

Provides backend logic without a UI, such as sending mail, processing queues or calling APIs. It has services, config, signals and CLI commands, and no routes or templates. `splent_feature_mail` (SMTP) and `splent_feature_elasticsearch` (the engine behind `search`, with a Docker stack of its own) are service features.

---

## See also

- [Directory structure](/foundations/feature-anatomy/directory-structure). What each archetype generates
- [`feature:create`](/cli/feature/create). Scaffold a new feature
