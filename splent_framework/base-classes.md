---
layout: default
title: Architecture layers
parent: SPLENT Framework
has_children: true
permalink: /framework/architecture-layers
nav_order: 5
---

# Architecture layers

Every SPLENT feature follows a layered architecture. Each layer has a clear responsibility:

```
Route (HTTP)  →  Service (logic)  →  Repository (data)  →  Model (DB)
```

- [Blueprints](/framework/architecture-layers/blueprints) — HTTP routing and asset serving
- [Services](/framework/architecture-layers/services) — business logic, no HTTP concerns
- [Repositories](/framework/architecture-layers/repositories) — database access, one per model
- [Seeders](/framework/architecture-layers/seeders) — initial and test data population

Each layer only talks to the one below it. Routes never touch the DB directly. Services never produce HTTP responses. Repositories never contain business rules.
