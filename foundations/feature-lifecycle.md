---
layout: default
title: Feature lifecycle
parent: Foundations
has_children: true
permalink: /foundations/feature-lifecycle
nav_order: 1
---

# Feature lifecycle

A feature goes through explicit states, from code on disk to a running part of the app. CLI commands, the container's startup scripts and the Flask application factory move it forward, and `splent.manifest.json` records where it stands.

```
(absent) → [cached] → [declared] → [installed] → [migrated] → [active]
```

| Layer | State | System | Who updates the manifest |
|-------|-------|--------|--------------------------|
| Configuration | declared | `pyproject.toml` and symlinks | `feature:add`, `feature:attach`, `product:resolve` |
| Environment | installed | The Python environment, pip | `00_install_features.sh` |
| Persistence | migrated | The database schema (Alembic) | `db:upgrade`, `db:reset` |
| Runtime | active, disabled | The Flask app, its blueprints | `FeatureManager.register_features()` |

- [States](/foundations/feature-lifecycle/states). What each state means and how to reach it
- [State guards](/foundations/feature-lifecycle/state-guards). Blocked operations and automatic transitions
- [Signals](/foundations/feature-lifecycle/signals). Decoupling features through business events
- [Manifest](/foundations/feature-lifecycle/manifest). How `splent.manifest.json` is inspected and kept clean
