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
    ├── 2. Resolve   FeatureLoadOrderResolver  topological sort via UVL and refines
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
3. Reads every feature's `[tool.splent.contract.extensible]` and `[tool.splent.refinement]` once (from the feature's `pyproject.toml`, or from the product's `splent.contracts.json` in a built image).
4. Passes the raw feature strings and what each refiner refines to `FeatureLoadOrderResolver` to get a dependency-ordered list.
5. Validates the declarations and populates the `RefinementRegistry`.
6. Checks the refiners against each other and against their bases with `find_conflicts` (see [Collisions between refiners](#collisions-between-refiners)), before any feature loads.
7. Instantiates `FeatureLoader` and calls `load(ref)` for each `FeatureRef` in order.
8. Applies refiner template overrides, then the hook replacements that waited for the load to finish, and warns about declared hook overrides nobody applied.
9. When `splent_cli` is installed, records each loaded feature as `active` in `splent.manifest.json`, only now that the whole boot has succeeded (see [Feature state](/foundations/sources-of-truth/feature-state)).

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
| `FeatureManager.read_refines(product_dir, entries)` | `dict[str, str]` | Static. `{refiner package: base package}` for the given entries, read from the same sources as the boot, for callers that order features without booting (the CLI's `feature:order`, `db:seed`, `product:up`) |

---

## FeatureRef

**File**. `managers/feature_loader.py`

Immutable value object representing a single feature reference.

```python
@dataclass(frozen=True)
class FeatureRef:
    org: str        # "splent-io"  (forge org name, with dashes)
    org_safe: str   # "splent_io"  (filesystem-safe: '-' and '.' become '_', same as the CLI)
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

Reorders the raw feature list so that every dependency appears before the features that require it, and every refiner after the feature it refines.

```python
FeatureLoadOrderResolver().resolve(features, uvl_path, refines={"splent_feature_editions": "splent_feature_events"})
```

`refines` is keyword only and optional. `FeatureManager` fills it from the refinement metadata, and so does `MigrationManager`, so migrations run in the order features load.

### Algorithm

1. Parse the UVL file to extract two things.
   - A `{short_name → package_name}` mapping (from feature attribute blocks)
   - Implication constraints (`A => B` means "A requires B")
2. Build a directed graph. If `A => B`, add edge `B → A` (B must come before A). For each refiner in `refines`, add an edge from its base to it, with or without a UVL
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

If no UVL file exists or the file contains no applicable constraints, the original `pyproject.toml` declaration order is kept, except that a refiner listed before its base still moves after it.

When the product names its SPL (`[tool.splent].spl`) and no model is found on disk, nor a product copy at `<product>/uvl/<[tool.splent.uvl].file>`, the resolver logs a WARNING saying features load in `pyproject.toml` order. A production image ships the model the product pins. `product:build` stages it in `docker/spl/` and the production Dockerfile copies it into `.splent_cache/spls/`, where this lookup finds it, as [The SPL model in the image](/cli/product/build#the-spl-model-in-the-image) explains. In an image the warning therefore only appears when the build could not stage a model, or for a product whose Dockerfile predates that step, which `splent product:sync-template <product> --docker` adds.

### Cycle detection

```
Circular dependency detected among features: ['auth', 'profile']. Review the 'constraints' section in your .uvl file.
```

When refinements take part in the cycle, the message adds a sentence naming them. The same feature declared twice is reported as such, not as a cycle.

```
Duplicate features in the product: <package> is declared more than once: [entries]. Keep one entry per feature in pyproject.toml.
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

1. **Resolve symlink** (`FeatureLinkResolver`). Looks for the feature directory under the product's `features/<org_safe>/` directory. With a version it expects `<name>@<version>`; without one, `<name>`. When that path does not exist it takes the first `<name>@*` entry in sorted order, logging a warning if that is a different version. A pinned entry never falls back to the bare `<name>`. When nothing matches at all, or the layout check of phase 3 fails, `FeatureLoader` does not stop. It assumes the feature is pip-installed, as in a deployed image, skips the `sys.path` step and goes straight to the import, which works because pip already placed the package in `site-packages`. If that import fails too, the error names both causes, for example `Cannot import splent_io.splent_feature_auth: No module named ... No usable local copy either: Missing src/ in feature: <link path>`. After the import the loader checks which copy ran. If the package came from a local directory other than the product link (a broken link, or another copy imported first, such as the editable checkout at the workspace root), it logs a warning that names both paths, and with `strict=True` it raises `FeatureError`. A package from `site-packages`, as in a built image, is not reported. A feature that `SPLENT_FEATURE_SOURCES` names is taken from the directory it gives instead, as [described below](#feature-sources).
2. **Add to sys.path**. Inserts `src_root` into `sys.path` so that `import splent_io.splent_feature_auth` works. `NamespaceManager` has already inserted the same `src_root` for every declared feature at startup, before any feature was imported, so this step is normally a no-op. It remains for a loader used on its own. Undeclared features are never put on `sys.path`.
3. **Import the package**. Imports the feature root package via `importlib.import_module(ref.import_name())`.
4. **Import submodules**. Attempts to import conventional submodules in order (`routes`, `models`, `hooks`, `signals`). A submodule that does not exist is skipped, in either mode. A submodule that exists but fails to import (for example `routes.py` importing a package nobody installed) raises `FeatureError` naming the missing module.

### A copy named by `SPLENT_FEATURE_SOURCES`
{: #feature-sources }

`SPLENT_FEATURE_SOURCES` names, for one or more features, the directory to load instead of the product's link. Its value is a comma separated list of `name=directory` pairs, the directory being the feature's root, the one that holds `src/`.

```
SPLENT_FEATURE_SOURCES=splent_feature_auth=/workspace/splent_feature_auth
```

A feature named there skips the link lookup of step 1 and loads from that directory. A path that is not a directory is treated like a missing link. The feature is imported from wherever Python finds it, as in step 1, so a typo quietly runs another copy. The message `SPLENT_FEATURE_SOURCES names <path> for <feature>, which is not a directory` only appears, after `No usable local copy either`, when that import fails as well. Features it does not name load through their link as usual.

Nobody sets it by hand. [`feature:test`](/cli/feature/test#which-copy-is-tested) sets it for the feature whose suite it runs, so the app under test imports the same copy the tests come from, usually the editable working copy, even when the product pins another version of that feature. Without it the tests of a working copy ran against the app built from the pinned snapshot, and a fix looked broken until it was released.

---

## Phase 5. Integrate (`FeatureIntegrator`)

The integration phase wires each feature into the running Flask app. `FeatureIntegrator.integrate()` runs these steps in this fixed order.

### 5a. Config injection (`inject_config`)

Calls `<feature>.config.inject_config(app)` if a `config.py` exists. This lets features set `app.config` values before anything else runs. Every key it adds or changes is traced (`app.extensions["splent_config_trace"]`), which is what [`product:config`](/cli/product/config) shows.

### 5b. Model extensions

When the feature being integrated is a refiner, applies the model mixins it declares in `[tool.splent.refinement.extends].models` to the base feature's models, looked up inside the base's package. Each mixin comes from the refiner's own `models` module, already imported from the copy the product pinned. This runs after the base has fully loaded and before the refiner's `init_feature`. A mixin that cannot be imported logs a warning (with `strict=True` it raises `FeatureError`). An attribute that collides with another refiner's or with the base model raises `FeatureError` and nothing of that mixin is applied. Applying the same mixin again from the same refiner is a no-op. This is how refinement features add columns or methods to models owned by other features without modifying the original code.

### 5c. Feature init (`init_feature`)

Calls `<feature>.init_feature(app)` if the function is present in `__init__.py`. This is the feature's main startup hook, used to register services, template hooks and navigation, and to initialize extensions.

### 5d. Service overrides

Logs the service overrides this feature makes when it is a refiner. The override itself already happened in 5c. The refiner's `init_feature()` calls `refine_service()` with the name of the base's service, which it must declare in `overrides.services`, and load order guarantees the refiner runs after the base.

### 5e. Blueprint registration

First imports the route modules that refiners declared for this feature in `[tool.splent.refinement.extends].routes`, so their routes reach the blueprint before it is registered. Then finds the feature's own `Blueprint` instances (those whose import name is the feature package or one of its submodules) in the root module and the already-imported submodules, and registers them with `app.register_blueprint(bp)`. A blueprint that `routes.py` re-imports from `__init__.py` is the same object and is registered once, so it is not a collision. A blueprint imported from another feature is left to the feature that owns it. Once the blueprint is registered, a rule a refiner added that repeats a rule of the base or of another refiner, for an overlapping HTTP method, raises `FeatureError` (`HEAD` and `OPTIONS` do not count). So does an extended blueprint that fails to register, in non-strict mode too.

### 5f. Context variables, translations and commands

Collects `inject_context_vars` (called later, on every render), registers the feature's `translations/` directory with Flask-Babel, and registers the CLI commands the feature contributes.

---

## RefinementRegistry

The `RefinementRegistry` is populated by `FeatureManager` **after** the load order is resolved and **before** any feature is loaded, and it is read **during** the integrate phase (steps 5b, 5d and 5e) and after it (template overrides).

For every feature in the product, the framework reads `[tool.splent.contract.extensible]` and `[tool.splent.refinement]` from the first source that has them.

1. The feature's own `pyproject.toml`, through its link under `<product>/features/`. An editable (unversioned) entry with no link falls back to `<WORKING_DIR>/<name>/pyproject.toml`, while a pinned entry never does, because that directory is the editable working copy.
2. The product snapshot `<product>/splent.contracts.json`, which `product:build` writes because a built image ships the features as installed packages without their `pyproject.toml`.

It then validates the refinements against the extensible contracts (see [Validation](/foundations/extensibility/validation)) and refuses to start with `FeatureError` if any rule fails. A declaration with the wrong shape is reported the same way, with the feature and the key path, for example `splent_feature_x: refinement.extends.models[0] is missing "mixin"`.

The registry is read-only during loading. No feature can modify it at runtime. While the features load, it is in a loading state, during which hook replacements are queued and applied once the last feature has loaded.

### Collisions between refiners

With the registry filled and before the first feature loads, `FeatureManager` collects what every refiner brings (`refinement/facts.py`). Declarations come from the registry, what each mixin adds from the imported mixin class, what each base model defines from the imported model class, and the template files from the `templates/` folder found through each package. It passes them to `find_conflicts` (`refinement/conflicts.py`), the same rules the CLI runs in `product:validate`. Any conflict raises one `FeatureError` headed `The refiners of this product collide, so it cannot start.`, in strict and non-strict mode alike. The rules are listed in [Validation](/foundations/extensibility/validation#collisions-between-refiners).

To read the mixins and models this early, the boot puts the `src/` of every declared feature on `sys.path` and imports `<refiner>.models` and `<base>.models` from the product's own copies. That runs a refiner's package `__init__` before its base has loaded. What it registers at import time stays registered, and a hook replacement it asks for waits until all features have loaded. A module that cannot be imported this early logs a WARNING and is left out of the check, and the loader reports the error in its turn.

### splent.contracts.json

```json
{"format": 1,
 "features": {
   "splent_feature_notes_tags": {
     "entry": "splent-io/splent_feature_notes_tags@v1.0.0",
     "refinement": {"refines": "splent_feature_notes", "overrides": {"templates": [{"target": "notes/list.html"}]}},
     "extensible": {"templates": [], "services": [], "models": [], "hooks": [], "routes": false}
   }
 }}
```

Keys are package names. `refinement` is the `[tool.splent.refinement]` table and `extensible` is the `[tool.splent.contract.extensible]` table, as JSON with the same keys (`refines`, `overrides.services`/`templates`/`hooks`, `extends.models`/`routes`). Both are optional, and a feature listed with neither declares nothing. A snapshot whose `entry` names another version than the product declares logs a warning asking to rebuild. An unknown `format`, or a file that is not valid JSON, is a `FeatureError` with `strict=True` and a warning (snapshot ignored) otherwise.

Features found in neither source are listed in one WARNING ("No refinement metadata found for N feature(s): ... product:build writes this metadata to splent.contracts.json in the product directory."). Their template overrides, hook replacements and model extensions are then not applied. With `strict=True` this is a `FeatureError`.

---

## Service locator

The framework provides a lightweight service locator for cross-feature service resolution.

| Function | Description |
|----------|-------------|
| `register_service(app, name, cls)` | Register a service class under a string name |
| `get_service_class(app, name)` | Look up the current class for a service name |
| `service_proxy(name)` | A lazy proxy. On every attribute access it looks up the registered class again and builds a new instance, so refinement overrides apply and services must keep no state between calls. It needs an application context, not a request |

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

A refiner overrides a template of its base by declaring the path in `[tool.splent.refinement.overrides] templates` and shipping a file at the same relative path in its own `templates/` directory.

Flask searches blueprint template folders in registration order, so the first registered wins, and a refiner loads **after** its base. Once all features are loaded, the framework therefore inserts a loader (`refinement/templates.py`) that serves **only the declared paths** from the refiner's `templates/` folder, found through the refiner's package rather than a blueprint name. The resulting order is the product's own templates first, then the declared overrides, then Flask's blueprint loader. A file the refiner ships without declaring it follows the normal blueprint order. The boot refuses one that its base also ships (`undeclared-template`), and a declared path the refiner does not ship (`missing-template`).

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

`create_blueprint(__name__)` names the blueprint after the feature (`splent_io.splent_feature_auth` becomes `auth`), which is the name every `url_for("auth.login")` call and the `auth.assets` route rely on. Constructing `BaseBlueprint("splent_feature_auth", __name__)` by hand gives it another name and breaks both.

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
model mixins applied          ← RefinementRegistry      (5b, when this feature is a refiner)
init_feature(app)             ← __init__.py             (5c)
service overrides logged      ← RefinementRegistry      (5d)
refiner route modules imported ← RefinementRegistry     (5e, when this feature is a base)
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

In `strict=False` mode, `FeatureError` is raised only for hard failures (a feature that is neither linked under `features/` nor importable as a pip-installed package, an import error, an exception inside `inject_config` or `init_feature`, a refinement that fails validation, two refiners that collide, a `config.py` that imports a package that is not installed (the error names the package), a refiner route module that cannot be imported, a feature `pyproject.toml` that is not valid TOML (the error names the feature and the file)). A `commands.py` that needs a missing package logs a warning naming it, and the feature loads without its commands. A missing `config.py` or `init_feature` is skipped, and a feature with no Blueprint loads with a warning in the log.

In `strict=True` mode, a missing `config.py`, `inject_config(app)`, `init_feature(app)`, a feature with no Blueprint, a Blueprint name collision (two different Blueprint objects with the same name; the feature blueprint re-imported by `routes.py` is not one), a declared model mixin that cannot be imported, or a feature package loaded from a copy other than its product link also raises `FeatureError`. A missing conventional submodule (`routes`, `models`, `hooks`, `signals`) is never an error.

---

## See also

- [`feature:order`](/cli/feature/order). CLI command that uses `FeatureLoadOrderResolver`
- [`feature:xray`](/cli/feature/xray). Inspect extension points, hooks, and refinements
- [`db:seed`](/cli/database/seed). Runs seeders in the same topological order
- [Application initialization](/framework/application-initialization). Where `FeatureManager` is called
- [Architecture layers](/framework/architecture-layers). `BaseBlueprint` used in every feature
- [Extensibility](/foundations/extensibility). Refinement features, service overrides, template hooks
- [`feature:contract`](/cli/feature/contract). Update `inject_context_vars` and contract at any time during development
