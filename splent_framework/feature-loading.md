---
layout: default
title: Feature loading
parent: SPLENT Framework
permalink: /framework/feature-loading
nav_order: 3
---

# Feature loading
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

When your app starts, `FeatureManager` reads the features your product declares, orders them by the UVL model, checks their refinements and loads them one by one. You never call it, the [app factory](/framework/application-initialization#the-startup-steps) does. Read this page to know what a feature gives the framework, in which order, and why one did not load.

A feature needs little. A blueprint, and the hooks it uses.

```python
# src/splent_io/splent_feature_notes/__init__.py
from splent_framework.blueprints.base_blueprint import create_blueprint
from splent_framework.services.service_locator import register_service

notes_bp = create_blueprint(__name__)


def init_feature(app):
    register_service(app, "NotesService", NotesService)
```

```python
# src/splent_io/splent_feature_notes/config.py
import os


def inject_config(app):
    app.config.setdefault("NOTES_PAGE_SIZE", int(os.getenv("NOTES_PAGE_SIZE", "20")))
```

---

## How a feature is loaded

<figure class="splent-figure">
<svg viewBox="0 0 760 410" role="img" aria-labelledby="fl-fig-title">
  <title id="fl-fig-title">How features are discovered and loaded</title>
  <defs>
    <marker id="fl-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">READS</text>
  <rect x="20" y="34" width="128" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="84" y="56" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">pyproject.toml</text>
  <text x="84" y="74" text-anchor="middle" font-size="11" fill="var(--fg-muted)">declared features</text>
  <rect x="168" y="34" width="128" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="232" y="56" text-anchor="middle" font-size="12.5" font-weight="600" fill="var(--fg-strong)">UVL model</text>
  <text x="232" y="74" text-anchor="middle" font-size="11" fill="var(--fg-muted)">its constraints</text>
  <rect x="316" y="34" width="128" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="380" y="56" text-anchor="middle" font-size="12.5" font-weight="600" fill="var(--fg-strong)">Contracts</text>
  <text x="380" y="74" text-anchor="middle" font-size="11" fill="var(--fg-muted)">refines, extensible</text>
  <rect x="464" y="34" width="128" height="52" rx="8" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="528" y="56" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">features/</text>
  <text x="528" y="74" text-anchor="middle" font-size="11" fill="var(--fg-muted)">a link per feature</text>

  <line x1="84" y1="88" x2="84" y2="112" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fl-arrow)"/>
  <line x1="232" y1="88" x2="232" y2="112" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fl-arrow)"/>
  <line x1="380" y1="88" x2="380" y2="112" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fl-arrow)"/>
  <line x1="528" y1="88" x2="528" y2="112" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fl-arrow)"/>

  <rect x="20" y="116" width="128" height="86" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="40" cy="140" r="11" fill="var(--brand)"/>
  <text x="40" y="144" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">1</text>
  <text x="58" y="145" font-size="13" font-weight="600" fill="var(--fg-strong)">Read</text>
  <text x="34" y="170" font-size="11" fill="var(--fg-muted)">the feature list,</text>
  <text x="34" y="188" font-size="11" fill="var(--fg-muted)">registries cleared</text>

  <line x1="150" y1="159" x2="166" y2="159" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fl-arrow)"/>

  <rect x="168" y="116" width="128" height="86" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="188" cy="140" r="11" fill="var(--brand)"/>
  <text x="188" y="144" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">2</text>
  <text x="206" y="145" font-size="13" font-weight="600" fill="var(--fg-strong)">Order</text>
  <text x="182" y="170" font-size="11" fill="var(--fg-muted)">by the UVL model,</text>
  <text x="182" y="188" font-size="11" fill="var(--fg-muted)">refiner after base</text>

  <line x1="298" y1="159" x2="314" y2="159" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fl-arrow)"/>

  <rect x="316" y="116" width="128" height="86" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="336" cy="140" r="11" fill="var(--brand)"/>
  <text x="336" y="144" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">3</text>
  <text x="354" y="145" font-size="13" font-weight="600" fill="var(--fg-strong)">Check</text>
  <text x="330" y="170" font-size="11" fill="var(--fg-muted)">refinements valid,</text>
  <text x="330" y="188" font-size="11" fill="var(--fg-muted)">no collisions</text>

  <line x1="446" y1="159" x2="462" y2="159" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fl-arrow)"/>

  <rect x="464" y="116" width="128" height="86" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.6"/>
  <circle cx="484" cy="140" r="11" fill="var(--brand)"/>
  <text x="484" y="144" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">4</text>
  <text x="502" y="145" font-size="13" font-weight="600" fill="var(--fg-strong)">Load</text>
  <text x="478" y="170" font-size="11" fill="var(--fg-muted)">each feature,</text>
  <text x="478" y="188" font-size="11" fill="var(--fg-muted)">one at a time</text>

  <line x1="594" y1="159" x2="610" y2="159" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fl-arrow)"/>

  <rect x="612" y="116" width="128" height="86" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="632" cy="140" r="11" fill="var(--brand)"/>
  <text x="632" y="144" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">5</text>
  <text x="650" y="145" font-size="13" font-weight="600" fill="var(--fg-strong)">Finish</text>
  <text x="626" y="170" font-size="11" fill="var(--fg-muted)">overrides applied,</text>
  <text x="626" y="188" font-size="11" fill="var(--fg-muted)">marked active</text>

  <line x1="528" y1="204" x2="528" y2="224" stroke="var(--brand)" stroke-width="2" stroke-dasharray="4 4"/>

  <rect x="20" y="226" width="720" height="166" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="36" y="248" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">EACH FEATURE, IN LOAD ORDER</text>

  <rect x="36" y="258" width="161" height="50" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <circle cx="54" cy="283" r="9" fill="var(--brand)"/>
  <text x="54" y="287" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">a</text>
  <text x="70" y="279" font-size="12" font-weight="600" fill="var(--fg-strong)">Find the copy</text>
  <text x="70" y="296" font-size="10.5" fill="var(--fg-muted)">its features/ link</text>

  <rect x="210" y="258" width="161" height="50" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <circle cx="228" cy="283" r="9" fill="var(--brand)"/>
  <text x="228" y="287" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">b</text>
  <text x="244" y="279" font-size="12" font-weight="600" fill="var(--fg-strong)">Check src/</text>
  <text x="244" y="296" font-size="10" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">src/&lt;org&gt;/&lt;name&gt;/</text>

  <rect x="384" y="258" width="161" height="50" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <circle cx="402" cy="283" r="9" fill="var(--brand)"/>
  <text x="402" y="287" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">c</text>
  <text x="418" y="279" font-size="12" font-weight="600" fill="var(--fg-strong)">Import</text>
  <text x="418" y="296" font-size="10.5" fill="var(--fg-muted)">package, submodules</text>

  <rect x="558" y="258" width="161" height="50" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <circle cx="576" cy="283" r="9" fill="var(--brand)"/>
  <text x="576" y="287" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">d</text>
  <text x="592" y="279" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">inject_config</text>
  <text x="592" y="296" font-size="10.5" fill="var(--fg-muted)">from config.py</text>

  <rect x="36" y="322" width="161" height="50" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <circle cx="54" cy="347" r="9" fill="var(--brand)"/>
  <text x="54" y="351" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">e</text>
  <text x="70" y="343" font-size="12" font-weight="600" fill="var(--fg-strong)">Model mixins</text>
  <text x="70" y="360" font-size="10.5" fill="var(--fg-muted)">when it is a refiner</text>

  <rect x="210" y="322" width="161" height="50" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <circle cx="228" cy="347" r="9" fill="var(--brand)"/>
  <text x="228" y="351" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">f</text>
  <text x="244" y="343" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">init_feature</text>
  <text x="244" y="360" font-size="10.5" fill="var(--fg-muted)">services, hooks, nav</text>

  <rect x="384" y="322" width="161" height="50" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <circle cx="402" cy="347" r="9" fill="var(--brand)"/>
  <text x="402" y="351" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">g</text>
  <text x="418" y="343" font-size="12" font-weight="600" fill="var(--fg-strong)">Blueprints</text>
  <text x="418" y="360" font-size="10.5" fill="var(--fg-muted)">routes registered</text>

  <rect x="558" y="322" width="161" height="50" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <circle cx="576" cy="347" r="9" fill="var(--brand)"/>
  <text x="576" y="351" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">h</text>
  <text x="592" y="343" font-size="12" font-weight="600" fill="var(--fg-strong)">Context and i18n</text>
  <text x="592" y="360" font-size="10.5" fill="var(--fg-muted)">and CLI commands</text>
</svg>
<figcaption>The features are ordered and their refinements checked before any feature loads. Then each one goes through the same eight steps, in load order.</figcaption>
</figure>

Nothing loads until every feature is ordered and every refinement checked, so a broken declaration stops the boot before any feature runs. Then each feature goes through the same steps, in load order. A feature always loads after the features it requires, so their config, services and hooks are there when yours runs.

---

## What a feature gives the framework
{: #feature-hooks }

| You write | Where | The framework |
|-----------|-------|---------------|
| `inject_config(app)` | `config.py` | Calls it first, to set your config keys. See [Configuration](/framework/configuration#feature-configuration) |
| `init_feature(app)` | `__init__.py` | Calls it once, to register services, hooks, menus and the like |
| A blueprint | `__init__.py` | Registers it. `create_blueprint(__name__)` names it after the feature |
| `inject_context_vars(app)` | `__init__.py` | Calls it on every render and merges the dict it returns into the template's context |
| `routes`, `models`, `hooks`, `signals` | Modules of the package | Imports them before `inject_config` |
| `translations/` | The package | Adds it to Flask-Babel. See [i18n](/framework/i18n) |
| `cli_commands` | `commands.py` | Offers them as `splent feature:<name>`. See [`product:commands`](/cli/product/commands#adding-a-command-to-a-feature) |

Every hook is optional, though a feature without a blueprint loads with a warning. `create_blueprint(__name__)` turns `splent_io.splent_feature_notes` into `notes`, the name every `url_for("notes.index")` and the `notes.assets` route rely on. Name the blueprint by hand and both break.

---

## Loading features in order
{: #load-order }

A feature loads after the features it requires in the UVL model, and a refiner after the feature it refines. Features that do not depend on each other keep their `pyproject.toml` order.

```uvl
constraints
    reports => notes
```

With `features = ["reports", "notes", "mailer"]`, the app loads `notes`, then `reports`, then `mailer`. `feature:order` shows the order your product uses.

```bash
splent feature:order
```

Migrations and seeders follow the same order. Without a model on disk the `pyproject.toml` order is kept, with each refiner moved after its base. When your product names its SPL and no model is found, a warning says so. [UVL feature model](/foundations/sources-of-truth/uvl#location) says where the model is looked for, and [The SPL model in the image](/cli/product/build#the-spl-model-in-the-image) how a built image ships it.

A cycle stops the boot.

```
Circular dependency detected among features: ['notes', 'reports']. Review the 'constraints' section in your .uvl file.
```

So does a feature declared twice, with `Duplicate features in the product`.

---

## Where a feature is loaded from
{: #where-a-feature-is-loaded-from }

Each entry of `features` points at a link in your product's `features/<org>/` folder. `notes@v1.2.7` is a pinned snapshot, `notes` alone is the editable working copy. See [Editable and pinned features](/foundations/editable-and-pinned).

- When the exact link is missing, the first `<name>@*` link is used, with a warning if it is another version. A pinned entry never falls back to the editable copy.
- When no link works, the feature is imported as an installed package, as in a built image.
- When the package came from a local folder other than its link, a warning names both. Run `product:derive` to fix the links.

### Loading another copy
{: #feature-sources }

```
SPLENT_FEATURE_SOURCES=splent_feature_notes=/workspace/splent_feature_notes
```

A feature named in `SPLENT_FEATURE_SOURCES` loads from that folder, the one that holds `src/`, instead of its link. The value is a comma separated list of `name=folder` pairs.

You never set it by hand. [`feature:test`](/cli/feature/test#which-copy-is-tested) sets it so the app under test runs the copy the tests come from, and its `--with` adds [other features](/cli/feature/test#testing-two-features-together). A path that is not a folder is treated like a missing link.

---

## What happens to each feature
{: #what-happens-to-each-feature }

1. **Find and import.** The link is resolved, `src/<org>/<name>/` is checked and the package is imported, then its `routes`, `models`, `hooks` and `signals`.
2. **`inject_config(app)`.** Then the keys the feature declares in [`[tool.splent.config_schema]`](/foundations/feature-settings#typed-parameters) are resolved and typed. A value weaker than your product's choice is put back.
3. **Model mixins.** A refiner's mixins are applied to its base's models.
4. **`init_feature(app)`.**
5. **Blueprints.** Route modules that refiners add to this feature are imported, then the feature's own blueprints are registered.
6. **Context, translations and commands.** `inject_context_vars`, `translations/` and `commands.py` are picked up.

Once every feature has loaded, the refiners' template overrides and the hook replacements that waited are applied. When the CLI is installed, each feature is then marked `active` in [the manifest](/foundations/sources-of-truth/feature-state), once its migrations are applied.

---

## Refining a feature
{: #refinements }

A refiner declares what it changes of its base in `[tool.splent.refinement]`. Before any feature loads, every declaration is checked against the base's `[tool.splent.contract.extensible]`, and the refiners against each other. Any problem stops the boot with a `FeatureError`, in every mode.

```
The refiners of this product collide, so it cannot start.
  - ...
```

The rules are in [Validation](/foundations/extensibility/validation). `product:validate` runs the same ones before you derive.

### Overriding a base's template

Declare the path in `[tool.splent.refinement.overrides] templates` and ship the file at the same path in your `templates/`. Your copy wins, and only for the paths you declare. Templates are looked up in your product's `templates/` first, then in the declared overrides, then in each feature.

The boot refuses a file you ship without declaring when the base ships it too, and a declared path you do not ship.

### In a built image
{: #splentcontractsjson }

A built image ships features as packages, without their `pyproject.toml`. So [`product:build`](/cli/product/build) writes the declarations to `splent.contracts.json` in the product, and the boot reads it when a feature's own file is not there.

```json
{"format": 1,
 "features": {
   "splent_feature_notes_tags": {
     "entry": "splent-io/splent_feature_notes_tags@v1.0.0",
     "refinement": {"refines": "splent_feature_notes"},
     "extensible": {"templates": [], "services": [], "models": [], "hooks": [], "routes": false}
   }
 }}
```

A feature found in neither place loads without its overrides, hook replacements and model extensions, and a warning says so. An `entry` with another version than your product declares asks you to rebuild.

---

## Looking up a service
{: #service-locator }

A feature registers its services by name in `init_feature`, and others look them up by that name, so a refiner can replace one without its callers knowing.

```python
from splent_framework.services.service_locator import service_proxy

notes_service = service_proxy("NotesService")
```

`service_proxy` looks the class up again on every use, so an override always applies. `get_service_class(app, name)` returns the class itself. See [Service locator](/foundations/extensibility/service-locator).

---

## Errors while loading
{: #errors-while-loading }

Every loading error is a `FeatureError`, from `splent_framework.managers.feature_loader`. The message names the feature and the cause.

| Situation | Default | `strict=True` |
|-----------|---------|---------------|
| No link and no installed package | Error | Error |
| An import error, or an exception in `inject_config` or `init_feature` | Error | Error |
| A module of the feature that needs a package nobody installed | Error | Error |
| A refinement that fails validation, or refiners that collide | Error | Error |
| A refiner's route module that cannot be imported | Error | Error |
| A feature `pyproject.toml` that is not valid TOML | Error | Error |
| A `[tool.splent.config_schema]` that cannot be used | Error | Error |
| No `config.py`, `inject_config` or `init_feature` | Skipped | Error |
| No blueprint | Warning | Error |
| Two blueprints with the same name | The second is not registered | Error |
| A model mixin that cannot be imported | Warning | Error |
| A package loaded from another copy than its link | Warning | Error |
| A `splent.contracts.json` that cannot be read, or features in neither source | Warning | Error |
| A `commands.py` that needs a missing package | Warning, no commands | Warning, no commands |
| No `routes`, `models`, `hooks` or `signals` module | Skipped | Skipped |

The factory loads with `strict=False` unless you [ask for strict mode](/framework/application-initialization#strict-mode).

---

## Advanced

{: .note }
> Before loading, the boot imports each refiner's and base's `models` to look for collisions. That runs a refiner's package `__init__` before its base has loaded. A hook replacement it asks for waits for the end of the load.

{: .note }
> Each boot first clears the registries features fill, such as menus, assets, settings, parameters, file access and search, so several apps built in one process see only their own features. It also reads your product's `[tool.splent.layout.menu]` and `[tool.splent.csp]`, and a malformed table stops the boot.

---

## Reference

### `FeatureManager`

```python
from splent_framework.managers.feature_manager import FeatureManager

FeatureManager(app, strict=False).register_features()
```

| Member | Returns | Description |
|--------|---------|-------------|
| `FeatureManager(app, *, strict=True)` | | `create_splent_app` passes `strict=False` unless told otherwise |
| `register_features()` | `None` | Orders, checks and loads every feature. A second call does nothing |
| `get_features()` | `list[str]` | The entries for the current `SPLENT_ENV`, without loading |
| `FeatureManager.read_refines(product_dir, entries)` | `dict[str, str]` | `{refiner: base}`, for ordering features without booting, as `feature:order` and `db:seed` do |

### Feature entries
{: #feature-entries }

The entries are `features` plus `features_dev` or `features_prod` of `[tool.splent]`, for the current `SPLENT_ENV`.

| Entry | Org | Version |
|-------|-----|---------|
| `splent-io/splent_feature_notes@v1.2.7` | `splent-io` | `v1.2.7`, pinned |
| `splent_feature_notes@v1.2.7` | `splent-io`, the default | `v1.2.7`, pinned |
| `splent-io/splent_feature_notes` | `splent-io` | None, editable |
| `splent_feature_notes` | `splent-io`, the default | None, editable |

Each becomes a `FeatureRef` with `org`, `org_safe` (`-` and `.` turned into `_`, the folder name), `name` and `version`. `ref.import_name()` is `splent_io.splent_feature_notes`.

---

## See also

- [`feature:order`](/cli/feature/order), the load order of your product.
- [`feature:xray`](/cli/feature/xray), the extension points, hooks and refinements of a feature.
- [Extensibility](/foundations/extensibility), refining, extending and composing features.
- [Application initialization](/framework/application-initialization), the steps around the feature loading.
