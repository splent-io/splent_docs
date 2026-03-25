---
layout: default
title: feature:create
parent: Working with features
grand_parent: SPLENT CLI
permalink: /cli/feature/create
nav_order: 1
---

# feature:create
{: .no_toc }

Scaffold a new feature locally in the SPLENT cache.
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

Scaffolds a complete SPLENT feature inside `.splent_cache`. All files are generated from Jinja templates — no manual setup required.

The feature is created locally and is **not** automatically added to any product. Use `feature:add` or `feature:attach` to link it to a product.

---

## Generated structure

```
.splent_cache/features/<namespace>/<feature_name>/
├── pyproject.toml
├── MANIFEST.in
├── src/
│   └── <namespace>/
│       └── <feature_name>/
│           ├── __init__.py         ← Blueprint + inject_context_vars
│           ├── routes.py
│           ├── models.py
│           ├── forms.py
│           ├── repositories.py
│           ├── services.py
│           ├── seeders.py
│           ├── templates/
│           │   └── <feature_name>/
│           │       └── index.html
│           └── assets/
│               └── js/
│                   ├── scripts.js
│                   └── webpack.config.js
└── tests/
    ├── test_unit.py
    ├── test_selenium.py
    └── locustfile.py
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

`inject_context_vars` is the hook called by the framework at startup to inject Jinja2 globals into every template. Return a dict of variables to make them available in all templates of this feature.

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

The contract section documents what the feature provides to and requires from the product.

- **During development** — run `splent feature:contract <feature_name> --write` after adding routes, hooks, services or dependencies to keep the contract current without a release.
- **At release time** — `feature:release` re-infers and rewrites the full contract automatically. You do not need to maintain it by hand.

---

## Requirements

- The `<namespace>/<feature_name>` format is mandatory.
- The feature must not already exist in the cache.

---

## See also

- [`feature:add`](/cli/feature/add) — link the new feature to the active product (editable)
- [`feature:release`](/cli/feature/release) — publish the feature and auto-update its contract
- [Feature lifecycle](/foundations/feature-lifecycle)
