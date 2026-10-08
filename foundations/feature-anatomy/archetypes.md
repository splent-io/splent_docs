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

Not every feature needs models, migrations, and a full UI. SPLENT recognizes four archetypes.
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
| **full** | Domain features with CRUD, UI, and database | auth, events, team | models, routes, services, repositories, hooks, signals, commands, seeders, templates, assets, migrations |
| **light** | UI features without their own database tables | signup, admin, search | routes, hooks, templates |
| **config** | Infrastructure that only injects configuration | redis, session_redis, nginx | config.py only |
| **service** | Backend services without UI | mail, elasticsearch | services, config, commands, signals |

Use `feature:create --type <type>` to scaffold. Default is `full`.

---

## full

Your feature owns a database table and has a user-facing UI. It needs models, migrations, routes, templates, and the full test suite. This is the most common type for domain features.

Real examples include `splent_feature_auth` (login, user model) and `splent_feature_events` (a content type with public pages and admin screens).

---

## light

Your feature adds UI (routes, templates, hooks) but doesn't own database tables. It might extend another feature's UI or provide view-only pages.

Real examples include `splent_feature_signup` (public self-registration on top of auth's User model) and `splent_feature_admin` (the admin panel shell, which renders what other features register).

---

## config

Your feature configures an external service. It only needs `config.py` with `inject_config()` to push env vars into `app.config`. May include a `docker-compose.yml` for the service.

Real examples include `splent_feature_redis` (Redis connection URL), `splent_feature_session_redis` (session backend) and `splent_feature_nginx` (reverse proxy).

---

## service

Your feature provides backend logic without a user interface. Think email sending, queue processing, API integrations. It has services, config, signals, and CLI commands. No routes or templates.

Real examples include `splent_feature_mail` (SMTP sending) and `splent_feature_elasticsearch` (the engine behind `search`, with a Docker stack of its own).

---

## See also

- [Directory structure](/foundations/feature-anatomy/directory-structure). What each archetype generates
- [`feature:create`](/cli/feature/create). Scaffold a new feature
