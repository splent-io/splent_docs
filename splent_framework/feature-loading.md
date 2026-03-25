---
layout: default
title: Feature loading
parent: SPLENT Framework
permalink: /framework/feature-loading
nav_order: 3
---

# Feature loading
{: .no_toc }

The feature loading subsystem is responsible for taking the raw list of feature identifiers in `pyproject.toml`, sorting them into the correct dependency order, and integrating each one into the running Flask app.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Overview

Three classes work together:

```
FeatureManager                ← entry point (called from create_app)
    │
    ├── FeatureLoadOrderResolver  ← sorts features topologically
    │
    └── FeatureLoader             ← loads one feature at a time
            │
            ├── FeatureEntryParser      parse "org/name@vX.Y.Z" → FeatureRef
            ├── FeatureLinkResolver     locate symlink on filesystem
            ├── FeatureStructureValidator  validate src/ layout
            ├── FeatureImporter         add to sys.path + import
            └── FeatureIntegrator       register blueprints + call hooks
```

---

## FeatureManager

**File:** `managers/feature_manager.py`

The public API. Called once per app startup.

```python
FeatureManager(app, strict=False).register_features()
```

### What it does

1. Reads `[project.optional-dependencies].features` from the active product's `pyproject.toml` via `PyprojectReader`.
2. Passes the raw feature strings to `FeatureLoadOrderResolver` to get a dependency-ordered list.
3. Instantiates `FeatureLoader` and calls `load(ref)` for each `FeatureRef` in order.

### Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `app` | — | Flask application instance |
| `strict` | `False` | If `True`, raise `FeatureError` on any missing optional submodule. If `False`, missing `routes`, `models`, `hooks` are silently ignored. |

### Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `register_features()` | `None` | Load and integrate all features into the Flask app |
| `get_features()` | `list[str]` | Return raw feature strings from `pyproject.toml` without loading |

---

## FeatureRef

**File:** `managers/feature_loader.py`

Immutable value object representing a single feature reference.

```python
@dataclass(frozen=True)
class FeatureRef:
    org: str        # "splent-io"  (GitHub org name, with dashes)
    org_safe: str   # "splent_io"  (filesystem-safe, underscores)
    name: str       # "splent_feature_auth"
    version: str    # "v1.2.1" or None (editable)
```

### `import_name()`

Returns the fully qualified Python import path:

```python
ref.import_name()  # → "splent_io.splent_feature_auth"
```

---

## FeatureEntryParser

**File:** `managers/feature_loader.py`

Converts raw `pyproject.toml` entry strings into `FeatureRef` objects.

### Accepted formats

| Entry string | Parsed result |
|-------------|---------------|
| `splent_feature_auth@v1.2.1` | org=`splent-io`, name=`splent_feature_auth`, version=`v1.2.1` |
| `splent-io/splent_feature_auth@v1.2.1` | org=`splent-io`, name=`splent_feature_auth`, version=`v1.2.1` |
| `splent-io/splent_feature_auth` | org=`splent-io`, name=`splent_feature_auth`, version=`None` |
| `splent_feature_auth` | org defaults to `splent-io`, version=`None` |

The default namespace (`splent-io`) is used when no org is specified. Filesystem safety (`-` → `_`) is applied automatically to the org name.

---

## FeatureLoadOrderResolver

**File:** `managers/feature_order.py`

Reorders the raw feature list so that every dependency appears before the features that require it.

### Algorithm

1. Parse the UVL file to extract:
   - A `{short_name → package_name}` mapping (from feature attribute blocks)
   - Implication constraints (`A => B` means "A requires B")
2. Build a directed graph: if `A => B`, add edge `B → A` (B must come before A)
3. Run **stable Kahn's topological sort**:
   - Use a min-heap seeded with all zero-in-degree nodes to preserve original order for independent features
   - Detect cycles and raise `FeatureError` if found
4. Return the reordered `FeatureRef` list

### Fallback

If no UVL file exists or the file contains no applicable constraints, the original `pyproject.toml` declaration order is returned unchanged.

### Cycle detection

```
❌ Circular dependency detected among features: ['auth', 'profile'].
   Review the 'constraints' section in your .uvl file.
```

### Example

Given these UVL constraints:

```uvl
constraints
    profile => auth
    confirmemail => mail
    reset => mail
```

And this `pyproject.toml` order:

```
redis, public, mail, confirmemail, auth, profile, reset
```

The resolved load order is:

```
1  redis
2  public
3  mail
4  confirmemail    ← after mail
5  auth
6  profile         ← after auth
7  reset           ← after mail
```

This is the same order shown by `splent feature:order` and used by `db:seed`.

---

## FeatureLoader pipeline

**File:** `managers/feature_loader.py`

`FeatureLoader.load(ref)` runs a five-stage pipeline for a single feature:

### Stage 1 — Resolve symlink (`FeatureLinkResolver`)

Looks for the feature directory under the product's `features/<org_safe>/` directory:

1. First tries `<name>@<version>` (exact versioned path)
2. Falls back to `<name>` (editable / unversioned)
3. Falls back to any directory whose name starts with `<name>`

Follows symlinks to get the real path. Raises `FeatureError` if nothing is found.

### Stage 2 — Validate structure (`FeatureStructureValidator`)

Checks that the resolved directory contains:

```
<feature_dir>/
└── src/
    └── <org_safe>/
        └── <name>/
```

Returns `(src_root, org_ns_dir, pkg_dir)`. Raises `FeatureError` if the layout is wrong.

### Stage 3 — Add to sys.path (`FeatureImporter`)

Inserts `src_root` into `sys.path` so that `import splent_io.splent_feature_auth` works.

### Stage 4 — Import (`FeatureImporter`)

- Imports the feature root package via `importlib.import_module(ref.import_name())`
- Attempts to import conventional submodules in order: `routes`, `models`, `hooks`
- Missing submodules are silently ignored in lenient mode (`strict=False`), or raise `FeatureError` in strict mode

### Stage 5 — Integrate (`FeatureIntegrator`)

Runs Flask integration hooks in this order:

1. **Config injection** — calls `<feature>.config.inject_config(app)` if a `config.py` exists
2. **Feature init** — calls `<feature>.init_feature(app)` if the function is present in `__init__.py`
3. **Blueprint registration** — finds all `Blueprint` instances defined in the module and registers them with `app.register_blueprint(bp)`

---

## Feature hooks reference

These are the hooks the framework calls during feature loading. Define them in your feature's `__init__.py` and `config.py`.

### `__init__.py`

```python
from splent_framework.blueprints.base_blueprint import BaseBlueprint

# Required: at least one Blueprint
splent_feature_auth_bp = BaseBlueprint(
    "splent_feature_auth", __name__, template_folder="templates"
)

# Optional: one-time setup
def init_feature(app):
    # initialize extensions, configure services, etc.
    pass

# Optional: template globals
def inject_context_vars(app):
    return {
        "auth_enabled": True,
    }
```

### `config.py`

```python
# Optional: called before init_feature, before blueprints are registered
def inject_config(app):
    app.config["SESSION_TYPE"] = "redis"
    app.config["SESSION_REDIS"] = redis.from_url(os.getenv("REDIS_URL"))
```

### Hook call order

```
inject_config(app)       ← config.py
init_feature(app)        ← __init__.py
register_blueprint(bp)   ← framework, for each Blueprint in module
inject_context_vars(app) ← __init__.py, called later by JinjaManager
```

`inject_context_vars` is not called during feature loading — it is collected by `JinjaManager` and called on every request as part of the context processor pipeline.

---

## Error handling

All errors during feature loading raise `FeatureError` (importable from `splent_framework.managers.feature_loader`):

```python
from splent_framework.managers.feature_loader import FeatureError
```

In `strict=False` mode, `FeatureError` is raised only for hard failures (missing symlink, broken structure, import error). Missing optional submodules are silently skipped.

In `strict=True` mode, any missing submodule or hook raises `FeatureError` immediately.

---

## See also

- [`feature:order`](/cli/feature/order) — CLI command that uses `FeatureLoadOrderResolver`
- [`db:seed`](/cli/database/seed) — runs seeders in the same topological order
- [Application initialization](/framework/application-initialization) — where `FeatureManager` is called
- [Base classes](/framework/base-classes) — `BaseBlueprint` used in every feature
- [`feature:contract`](/cli/feature/contract) — update `inject_context_vars` and contract at any time during development
