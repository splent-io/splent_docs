---
layout: default
title: Architecture layers
parent: SPLENT Framework
has_children: true
permalink: /framework/architecture-layers
nav_order: 5
---

# Architecture layers

Every SPLENT feature is built in layers, and each one talks only to the layer below it.

```
Route (HTTP)  →  Service (logic)  →  Repository (data)  →  Model (DB)
```

| Layer | Base | Does |
|-------|------|------|
| [Blueprints](/framework/architecture-layers/blueprints) | `create_blueprint` | HTTP routing and asset serving |
| [Services](/framework/architecture-layers/services) | `BaseService` | Business logic, no HTTP concerns |
| [Repositories](/framework/architecture-layers/repositories) | `BaseRepository` | Database access, one per model |
| [Seeders](/framework/architecture-layers/seeders) | `BaseSeeder` | Initial and test data, run by `db:seed` |

Routes never touch the database directly, services never produce HTTP responses, and repositories never contain business rules.
