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

The loading pipeline has 5 phases, each handled by a dedicated class.

```
FeatureManager                ← entry point (called from create_splent_app)
    │
    ├── 1. Parse     FeatureEntryParser       "org/name@vX.Y.Z" → FeatureRef
    ├── 2. Resolve   FeatureLoadOrderResolver  topological sort via UVL
    ├── 3. Validate  FeatureStructureValidator  check src/ layout
    ├── 4. Import    FeatureImporter           add to sys.path + import
    └── 5. Integrate FeatureIntegrator         wire into Flask app
```

---

## FeatureManager

**File**. `managers/feature_manager.py`

The public API. Called once per app startup.

```python
FeatureManager(app, strict=False).register_features()
```

### What it does

1. Clears the process-global registries (nav items, assets, settings schemas, file access resolvers, search sources), so a product only sees what its own features register.
2. Reads the features for the current `SPLENT_ENV` (`[tool.splent].features` plus `features_dev` or `features_prod`) from the active product's `pyproject.toml` via `PyprojectReader`.
3. Passes the raw feature strings to `FeatureLoadOrderResolver` to get a dependency-ordered list.
4. Reads every feature's `[tool.splent.contract.extensible]` and `[tool.splent.refinement]`, validates them and populates the `RefinementRegistry`.
5. Instantiates `FeatureLoader` and calls `load(ref)` for each `FeatureRef` in order.
6. Applies refiner template overrides.

### Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `app` | (required) | Flask application instance |
| `strict` | `True` (keyword only). `create_splent_app` passes `False` unless told otherwise | If `True`, a feature without `config.py`, `inject_config(app)`, `init_feature(app)` or any Blueprint, or with a Blueprint name that collides, raises `FeatureError`. If `False`, those are skipped. |

### Methods

| Method | Returns | Description |
|--------|---------|-------------|
| `register_features()` | `None` | Load and integrate all features into the Flask app |
| `get_features()` | `list[str]` | Return raw feature strings from `pyproject.toml` without loading |

---

## FeatureRef

**File**. `managers/feature_loader.py`

Immutable value object representing a single feature reference.

```python
@dataclass(frozen=True)
class FeatureRef:
    org: str        # "splent-io"  (forge org name, with dashes)
    org_safe: str   # "splent_io"  (filesystem-safe, underscores)
    name: str       # "splent_feature_auth"
    version: str    # "v1.2.7" or None (editable)
```

### `import_name()`

Returns the fully qualified Python import path.

```python
ref.import_name()  # → "splent_io.splent_feature_auth"
```

---

## Phase 1. Parse (`FeatureEntryParser`)

**File**. `managers/feature_loader.py`

Converts raw `pyproject.toml` entry strings into `FeatureRef` objects.

### Accepted formats

| Entry string | Parsed result |
|-------------|---------------|
| `splent_feature_auth@v1.2.7` | org=`splent-io`, name=`splent_feature_auth`, version=`v1.2.7` |
| `splent-io/splent_feature_auth@v1.2.7` | org=`splent-io`, name=`splent_feature_auth`, version=`v1.2.7` |
| `splent-io/splent_feature_auth` | org=`splent-io`, name=`splent_feature_auth`, version=`None` |
| `splent_feature_auth` | org defaults to `splent-io`, version=`None` |

The default namespace (`splent-io`) is used when no org is specified. Filesystem safety (`-` to `_`) is applied automatically to the org name.

An entry with a version is a pinned feature, read from a snapshot in the cache, and an entry without one is an editable working copy at the workspace root. See [Editable and pinned features](/foundations/editable-and-pinned).

---

## Phase 2. Resolve (`FeatureLoadOrderResolver`)

**File**. `managers/feature_order.py`

Reorders the raw feature list so that every dependency appears before the features that require it.

### Algorithm

1. Parse the UVL file to extract two things.
   - A `{short_name → package_name}` mapping (from feature attribute blocks)
   - Implication constraints (`A => B` means "A requires B")
2. Build a directed graph. If `A => B`, add edge `B → A` (B must come before A)
3. Run **stable Kahn's topological sort**.
   - Use a min-heap seeded with all zero-in-degree nodes to preserve original order for independent features
   - Detect cycles and raise `FeatureError` if found
4. Return the raw entry strings, reordered. `FeatureManager` parses each one into a `FeatureRef` just before loading it

### Where the UVL comes from

`FeatureManager` asks `splent_framework.utils.uvl_resolver.resolve_product_uvl()` for the model, and `MigrationManager` uses the same function, so migrations run in the same order features load. It looks **on disk only**, never downloads, in the same order as the CLI.

1. The working copy, `<workspace>/splent_spl_<name without _spl>/` (or `splent_spl_<name>/`).
2. The cache, `<workspace>/.splent_cache/spls/<name>@<version or DOI slug>/`, keyed on the product's `[tool.splent].spl` and `[tool.splent.spl_model]` pin. A cached copy whose `metadata.toml` records a different DOI is skipped.
3. **(Legacy)** `[tool.splent.uvl].file`, read from `<product>/uvl/<file>`.

See [UVL feature model](/foundations/sources-of-truth/uvl#location).

### Fallback

If no UVL file exists or the file contains no applicable constraints, the original `pyproject.toml` declaration order is returned unchanged.

### Cycle detection

```
Circular dependency detected among features: ['auth', 'profile'].
   Review the 'constraints' section in your .uvl file.
```

### Example

Suppose the UVL has these constraints.

```uvl
constraints
    profile => auth
    confirmemail => mail
    reset => mail
```

And suppose `pyproject.toml` declares this order.

```
redis, public, mail, confirmemail, auth, profile, reset
```

The resolved load order follows.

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

## Phase 3. Validate (`FeatureStructureValidator`)

For each feature, checks that the resolved directory contains the following layout.

```
<feature_dir>/
└── src/
    └── <org_safe>/
        └── <name>/
```

Returns `(src_root, org_ns_dir, pkg_dir)`. Raises `FeatureError` if the layout is wrong.

---

## Phase 4. Import (`FeatureImporter`)

1. **Resolve symlink** (`FeatureLinkResolver`). Looks for the feature directory under the product's `features/<org_safe>/` directory. With a version it expects `<name>@<version>`; without one, `<name>`. When that path does not exist it takes the first `<name>@*` entry in sorted order, logging a warning if that is a different version. A pinned entry never falls back to the bare `<name>`. When nothing matches at all, or the layout check of phase 3 fails, `FeatureLoader` does not stop. It assumes the feature is pip-installed, as in a deployed image, skips the `sys.path` step and goes straight to the import, which works because pip already placed the package in `site-packages`.
2. **Add to sys.path**. Inserts `src_root` into `sys.path` so that `import splent_io.splent_feature_auth` works.
3. **Import the package**. Imports the feature root package via `importlib.import_module(ref.import_name())`.
4. **Import submodules**. Attempts to import conventional submodules in order (`routes`, `models`, `hooks`, `signals`). A submodule that does not exist is skipped, in either mode. A submodule that exists but fails to import (for example `routes.py` importing a package nobody installed) raises `FeatureError` naming the missing module.

---

## Phase 5. Integrate (`FeatureIntegrator`)

The integration phase wires each feature into the running Flask app. `FeatureIntegrator.integrate()` runs these steps in this fixed order.

### 5a. Config injection (`inject_config`)

Calls `<feature>.config.inject_config(app)` if a `config.py` exists. This lets features set `app.config` values before anything else runs. Every key it adds or changes is traced (`app.extensions["splent_config_trace"]`), which is what [`product:config`](/cli/product/config) shows.

### 5b. Model extensions

Applies the model mixins that refinement features declared for this feature (`[tool.splent.refinement.extends].models`), importing each mixin from the refiner's `models` module. This is how refinement features add columns or methods to models owned by other features without modifying the original code.

### 5c. Feature init (`init_feature`)

Calls `<feature>.init_feature(app)` if the function is present in `__init__.py`. This is the feature's main startup hook, used to register services, template hooks and navigation, and to initialize extensions.

### 5d. Service overrides

Logs the service overrides this feature makes when it is a refiner. The override itself already happened in 5c: the refiner's `init_feature()` calls `register_service()` with the same name as the base, and load order guarantees the refiner runs after the base.

### 5e. Blueprint registration

Finds all `Blueprint` instances in the feature's root module and its already-imported submodules and registers them with `app.register_blueprint(bp)`.

### 5f. Context variables, translations and commands

Collects `inject_context_vars` (called later, on every render), registers the feature's `translations/` directory with Flask-Babel, and registers the CLI commands the feature contributes.

---

## RefinementRegistry

The `RefinementRegistry` is populated by `FeatureManager` **after** the load order is resolved and **before** any feature is loaded, and it is read **during** the integrate phase (steps 5b and 5d) and after it (template overrides).

For every feature in the product, the framework reads `[tool.splent.contract.extensible]` and `[tool.splent.refinement]` from its `pyproject.toml`, validates the refinements against the extensible contracts (see [Validation](/foundations/extensibility/validation)), and refuses to start with `FeatureError` if any rule fails.

The registry is read-only during loading. No feature can modify it at runtime.

---

## Service locator

The framework provides a lightweight service locator for cross-feature service resolution.

| Function | Description |
|----------|-------------|
| `register_service(app, name, cls)` | Register a service class under a string name |
| `get_service_class(app, name)` | Look up the current class for a service name |
| `service_proxy(name)` | A lazy proxy that resolves the service on first use, inside a request |

Features register their services during `init_feature(app)`.

```python
from splent_framework.services.service_locator import register_service

def init_feature(app):
    register_service(app, "AuthenticationService", AuthenticationService)
```

Other features (or the product) retrieve the class by name.

```python
from flask import current_app
from splent_framework.services.service_locator import get_service_class

AuthService = get_service_class(current_app, "AuthenticationService")
```

When a refinement feature overrides a service (by registering its replacement under the same name), the locator transparently returns the refined class. Callers do not need to know whether a refinement is active.

---

## Template override

Features can override templates from other features (or the product) by placing a file at the same relative path in their own `templates/` directory.

Flask searches blueprint template folders in registration order, so the first registered wins, and a refiner loads **after** its base. For every template override declared in `[tool.splent.refinement.overrides]`, the framework therefore prepends the refiner's templates folder to the app's Jinja loader once all features are loaded, so the refiner's copy is resolved first.

---

## Feature hooks reference

These are the hooks the framework calls during feature loading. Define them in your feature's `__init__.py` and `config.py`.

### `__init__.py`

```python
from splent_framework.blueprints.base_blueprint import create_blueprint

# Expected: at least one Blueprint (a warning without it, an error with strict=True)
auth_bp = create_blueprint(__name__)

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

`create_blueprint(__name__)` names the blueprint after the feature (`splent_io.splent_feature_auth` becomes `auth`), which is the name every `url_for("auth.login")` call, the `auth.assets` route and the refiner template overrides rely on. Constructing `BaseBlueprint("splent_feature_auth", __name__)` by hand gives it another name and breaks all three.

### `config.py`

```python
# Called before init_feature, before blueprints are registered
# (required when strict=True)
def inject_config(app):
    app.config["SESSION_TYPE"] = "redis"
    app.config["SESSION_REDIS"] = redis.from_url(os.getenv("REDIS_URL"))
```

### Hook call order

```
inject_config(app)            ← config.py              (5a)
model mixins applied          ← RefinementRegistry      (5b)
init_feature(app)             ← __init__.py             (5c)
service overrides logged      ← RefinementRegistry      (5d)
register_blueprint(bp)        ← framework, per Blueprint (5e)
inject_context_vars(app)      ← __init__.py, called later on every render (5f)
```

`inject_context_vars` is not called during feature loading. It is collected into `app.context_processors` and called with `app` on every render as part of the context processor pipeline.

---

## Error handling

All errors during feature loading raise `FeatureError` (importable from `splent_framework.managers.feature_loader`).

```python
from splent_framework.managers.feature_loader import FeatureError
```

In `strict=False` mode, `FeatureError` is raised only for hard failures (a feature that is neither linked under `features/` nor importable as a pip-installed package, an import error, an exception inside `inject_config` or `init_feature`, a refinement that fails validation). A missing `config.py` or `init_feature` is skipped, and a feature with no Blueprint loads with a warning in the log.

In `strict=True` mode, a missing `config.py`, `inject_config(app)`, `init_feature(app)`, a feature with no Blueprint, or a Blueprint name collision also raises `FeatureError`. A missing conventional submodule (`routes`, `models`, `hooks`, `signals`) is never an error.

---

## See also

- [`feature:order`](/cli/feature/order). CLI command that uses `FeatureLoadOrderResolver`
- [`feature:xray`](/cli/feature/xray). Inspect extension points, hooks, and refinements
- [`db:seed`](/cli/database/seed). Runs seeders in the same topological order
- [Application initialization](/framework/application-initialization). Where `FeatureManager` is called
- [Architecture layers](/framework/architecture-layers). `BaseBlueprint` used in every feature
- [Extensibility](/foundations/extensibility). Refinement features, service overrides, template hooks
- [`feature:contract`](/cli/feature/contract). Update `inject_context_vars` and contract at any time during development
