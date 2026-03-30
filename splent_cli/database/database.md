---
layout: default
title: Database
parent: SPLENT CLI
has_children: true
permalink: /cli/database
nav_order: 12
---

# Database

Commands for managing per-feature database migrations.

SPLENT uses a per-feature Alembic migration system. Each feature owns its own `migrations/` directory and tracks its state independently. A central `splent_migrations` table records the last applied migration for each feature.
