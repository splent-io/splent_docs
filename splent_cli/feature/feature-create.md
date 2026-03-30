---
layout: default
title: feature:create
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/create
nav_order: 1
---

# feature:create
{: .no_toc }

Scaffold a new feature at the workspace root.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent feature:create <namespace>/<feature_name>
```

---

## Example

```
splent feature:create splent-io/splent_feature_notes
```

---

## Description

Scaffolds a complete SPLENT feature at the **workspace root** (`/workspace/splent_feature_notes/`). All files are generated from Jinja templates — no manual setup required.

The feature is created locally and is **not** automatically added to any product. Use `feature:add` to link it to a product.

---

## Generated structure

```
splent_feature_notes/                     ← workspace root (editable)
├── pyproject.toml
├── MANIFEST.in
├── src/
│   └── <namespace>/
│       └── splent_feature_notes/
│           ├── __init__.py               ← Blueprint + inject_context_vars
│           ├── routes.py
│           ├── models.py
│           ├── forms.py
│           ├── repositories.py
│           ├── services.py
│           ├── hooks.py                  ← Bundle registration via layout.scripts
│           ├── config.py                 ← Feature-specific configuration
│           ├── signals.py                ← Signal definitions and connections
│           ├── seeders.py
│           ├── templates/
│           │   └── splent_feature_notes/
│           │       └── index.html
│           ├── translations/
│           │   └── .gitkeep
│           ├── assets/
│           │   └── js/
│           │       ├── scripts.js
│           │       └── webpack.config.js
│           ├── migrations/
│           │   ├── alembic.ini
│           │   ├── env.py
│           │   ├── script.py.mako
│           │   └── versions/
│           └── tests/
│               ├── conftest.py
│               ├── unit/
│               │   └── test_services.py
│               ├── integration/
│               │   └── test_repositories.py
│               ├── functional/
│               │   └── test_routes.py
│               ├── e2e/
│               │   └── test_browser.py
│               └── load/
│                   └── locustfile.py
```

---

## What is generated

### `__init__.py` — Blueprint and framework hooks

```python
from splent_framework.blueprints.base_blueprint import BaseBlueprint

<feature_name>_bp = BaseBlueprint('<feature_name>', __name__, template_folder='templates')

def init_feature(app):
    pass

def inject_context_vars(app):
    return {}
```

### `pyproject.toml` — Package definition and contract

```toml
[project]
name = "splent_feature_<feature_name>"
version = "0.0.1"
requires-python = ">=3.13"

[tool.splent.contract]
description = "<feature_name> feature"

[tool.splent.contract.provides]
routes     = ["/<feature_name>"]
blueprints = ["<feature_name>_bp"]
models     = []
commands   = []
hooks      = []
services   = []
docker     = []

[tool.splent.contract.requires]
features  = []
env_vars  = []
```

### `hooks.py` — Bundle registration

```python
from splent_framework.hooks.template_hooks import register_template_hook
from flask import render_template

def <feature_name>_scripts():
    return render_template("hooks/scripts.html")

register_template_hook("layout.scripts", <feature_name>_scripts)
```

Registers the feature's compiled JS bundle via the `layout.scripts` hook. The product's `base_template.html` renders all registered scripts automatically -- features never hardcode `{% raw %}{% block scripts %}{% endraw %}` in their own templates. See [Extensibility: bundle registration](/foundations/extensibility#bundle-registration-via-layoutscripts) for details.

### `config.py` — Feature-specific configuration

Holds configuration constants and defaults for the feature. When the contract is inferred (via `feature:contract --write` or `feature:release`), the command checks if `config.py` is missing or stale and offers to regenerate it with `feature:inject-config`.

### Test structure

Tests are scaffolded with the layered structure:

- `unit/test_services.py` — placeholder for unit tests (mocked dependencies)
- `integration/test_repositories.py` — placeholder for DB integration tests
- `functional/test_routes.py` — basic route smoke test
- `e2e/test_browser.py` — Selenium browser test scaffold
- `load/locustfile.py` — Locust load test scaffold

See [`feature:test`](/cli/feature/test) for how to run tests at each level.

---

## Requirements

- The `<namespace>/<feature_name>` format is mandatory.
- The feature must not already exist at the workspace root.

---

## See also

- [`feature:add`](/cli/feature/add) — link the new feature to the active product
- [`feature:release`](/cli/feature/release) — publish the feature and auto-update its contract
- [Feature anatomy](/foundations/feature-anatomy) — full directory structure reference
- [Feature lifecycle](/foundations/feature-lifecycle)
