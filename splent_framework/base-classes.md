---
layout: default
title: Architecture layers
parent: SPLENT Framework
has_children: true
permalink: /framework/architecture-layers
nav_order: 5
---

# Architecture layers

## Introduction

Every feature is built in layers, and each layer talks only to the one below it. Routes never query the database, services never answer HTTP, and repositories hold no business rules.

```
Route (HTTP)  →  Service (rules)  →  Repository (queries)  →  Model (table)
```

| Layer | Start from | What it does |
|-------|------------|--------------|
| [Blueprints](/framework/architecture-layers/blueprints) | `create_blueprint` | Routes, templates and assets |
| [Services](/framework/architecture-layers/services) | `BaseService` | Business rules, no HTTP |
| [Repositories](/framework/architecture-layers/repositories) | `BaseRepository` | Queries, one repository per model |
| [Seeders](/framework/architecture-layers/seeders) | `BaseSeeder` | Sample and starting data, run by `db:seed` |
