---
layout: default
title: Home
nav_order: 1
description: "SPLENT is a modular ecosystem for Software Product Line development, deployment, and automation in Python."
permalink: /
---

# SPLENT
{: .fs-9 }

A toolkit for building, composing, and shipping feature-based Python applications.
{: .fs-5 .fw-300 }

[Get started](getting-started){: .btn .btn-primary .fs-5 .mb-4 .mb-md-0 .mr-2 }
[GitHub](https://github.com/diverso-lab){: .btn .fs-5 .mb-4 .mb-md-0 }

---

## What is SPLENT

SPLENT is a Software Product Line (SPL) toolkit for Python. It lets you decompose an application into independently versioned **features** — each owning its own routes, models, migrations, templates, and assets — and compose them into deployable **products**.

The core idea: a product is a thin shell that declares which features it includes. SPLENT handles the rest.

## Components

**{% include splent_framework.html %}**
The runtime core. Defines how features are discovered, composed, and orchestrated inside a Flask application. Handles configuration layering, template overrides, and per-feature migration tracking.

**{% include splent_cli.html %}**
The command-line interface. Manages the full feature and product lifecycle: scaffolding, versioning, cache management, Docker orchestration, database migrations, and deployments.

**{% include splent_cache.html %}**
Local storage for all feature versions, organised by namespace. Keeps editable clones and versioned snapshots side by side so products can reference either at any time.

## How it works

```
# 1. Create or clone a feature
splent feature:create splent_io/splent_feature_auth

# 2. Develop, then release it
splent feature:release splent_io/splent_feature_auth v1.0.0

# 3. Attach it to a product
splent feature:attach splent_feature_auth v1.0.0

# 4. Sync, start, and run
splent product:sync
splent product:up --dev
splent product:run --dev
```

## Project

SPLENT is developed by [DiversoLab](https://diverso-lab.github.io) at the University of Seville.
Repositories: [splent_cli](https://github.com/diverso-lab/splent_cli) · [splent_framework](https://github.com/diverso-lab/splent_framework) · [splent_docs](https://github.com/diverso-lab/splent_docs)

[getting-started]: {% link getting-started.md %}
