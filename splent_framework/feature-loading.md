---
layout: default
title: Feature loading
parent: SPLENT Framework
permalink: /framework/feature-loading
nav_order: 3
---

# Feature loading
{: .no_toc }

`FeatureManager` takes the features the product declares in `pyproject.toml`, orders them by the UVL model, checks their refinements and loads each one into the Flask app. It runs once per boot, as [step 13](/framework/application-initialization#13-features) of the factory.
{: .fs-4 .fw-300 }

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
  <text x="182" y="170" font-size="11" fill="var(--fg-muted)">Kahn sort by UVL,</text>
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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## FeatureManager

**File**. `managers/feature_manager.py`

```python
FeatureManager(app, strict=False).register_features()
```

1. Clears the process-global registries (nav items, menus, assets, settings schemas, file access resolvers, search sources), so a product only sees what its own features register.
2. Reads the features for the current `SPLENT_ENV` (`[tool.splent].features` plus `features_dev` or `features_prod`) from the active product's `pyproject.toml`, and its `[tool.splent.layout.menu]` into `app.config["SPLENT_LAYOUT_MENU"]` (see [Menus and shells](/framework/menus-and-shells#the-products-hide-and-order)).
3. Reads every feature's `[tool.splent.contract.extensible]` and `[tool.splent.refinement]` once (see [where they come from](#refinementregistry)).
4. Orders the features with `FeatureLoadOrderResolver`, passing what each refiner refines.
5. Validates the refinements and fills the `RefinementRegistry`.
6. Checks the refiners against each other and their bases (see [Collisions between refiners](#collisions-between-refiners)).
7. Loads each feature in order with `FeatureLoader.load(ref)`.
8. Applies the refiners' template overrides, then the hook replacements that waited for the load, and warns about declared hook overrides nobody applied.
9. When `splent_cli` is installed, records each loaded feature as `active` in `splent.manifest.json`, once the whole boot has succeeded (see [Feature state](/foundations/sources-of-truth/feature-state)).

| Parameter | Default | Description |
|-----------|---------|-------------|
| `app` | (required) | The Flask application |
| `strict` | `True`, keyword only. `create_splent_app` passes `False` unless told otherwise | Turns an incomplete feature into a `FeatureError`, see [Error handling](#error-handling) |

| Method | Returns | Description |
|--------|---------|-------------|
| `register_features()` | `None` | Load and integrate every feature |
| `get_features()` | `list[str]` | The raw feature strings from `pyproject.toml`, without loading |
| `FeatureManager.read_refines(product_dir, entries)` | `dict[str, str]` | Static. `{refiner package: base package}`, read from the same sources as the boot, for callers that order features without booting (`feature:order`, `db:seed`, `product:up`) |

---

## Feature entries

`FeatureEntryParser` (`managers/feature_loader.py`) turns each entry string into a `FeatureRef`.

| Entry string | org | name | version |
|--------------|-----|------|---------|
| `splent-io/splent_feature_notes@v1.2.7` | `splent-io` | `splent_feature_notes` | `v1.2.7` |
| `splent_feature_notes@v1.2.7` | `splent-io` (the default) | `splent_feature_notes` | `v1.2.7` |
| `splent-io/splent_feature_notes` | `splent-io` | `splent_feature_notes` | `None` |
| `splent_feature_notes` | `splent-io` (the default) | `splent_feature_notes` | `None` |

An entry with a version is a pinned feature, read from a snapshot in the cache. One without is the editable working copy at the workspace root. See [Editable and pinned features](/foundations/editable-and-pinned).

```python
@dataclass(frozen=True)
class FeatureRef:
    org: str        # "splent-io"  (forge org name, with dashes)
    org_safe: str   # "splent_io"  (filesystem-safe: '-' and '.' become '_', same as the CLI)
    name: str       # "splent_feature_notes"
    version: str    # "v1.2.7" or None (editable)
```

`ref.import_name()` returns the import path, `"splent_io.splent_feature_notes"`.

---

## Load order

`FeatureLoadOrderResolver` (`managers/feature_order.py`) puts every dependency before the features that require it, and every refiner after the feature it refines.

```python
FeatureLoadOrderResolver().resolve(features, uvl_path, refines={"splent_feature_collections": "splent_feature_shop"})
```

`refines` is optional and keyword only. `FeatureManager` and `MigrationManager` both fill it, so migrations run in the order features load.

1. Parse the UVL file for the `{short name: package}` map (from the feature attribute blocks) and the implications (`A => B`, A requires B).
2. Build a graph with an edge `B → A` for each `A => B`, and an edge from each base to its refiner, with or without a UVL.
3. Run a stable Kahn sort, a min-heap seeded with the zero in-degree nodes, so independent features keep their `pyproject.toml` order. A cycle raises `FeatureError`.
4. Return the raw entries reordered. `FeatureManager` parses each one just before loading it.

This is the order `splent feature:order` shows and `db:seed` uses.

### Where the UVL comes from

`resolve_product_uvl()` in `splent_framework.utils.uvl_resolver` finds the model, for `FeatureManager` and `MigrationManager` alike. It looks on disk only, never downloads, in the same order as the CLI.

1. The working copy, `<workspace>/splent_spl_<name without _spl>/` (or `splent_spl_<name>/`).
2. The cache, `<workspace>/.splent_cache/spls/<name>@<version or DOI slug>/`, keyed on the product's `[tool.splent].spl` and `[tool.splent.spl_model]` pin. A cached copy whose `metadata.toml` records another DOI is skipped.
3. A product copy at `<product>/uvl/<file>`, named by `[tool.splent.uvl].file`.

See [UVL feature model](/foundations/sources-of-truth/uvl#location). Without a model, or without applicable constraints, the `pyproject.toml` order is kept, except that a refiner still moves after its base. When the product names its SPL and no model is on disk, a WARNING says features load in `pyproject.toml` order. A production image ships the model the product pins, as [The SPL model in the image](/cli/product/build#the-spl-model-in-the-image) explains, so there the warning means the build could not stage one. `splent product:sync-template <product> --docker` adds the staging step to a Dockerfile that lacks it.

### Errors

```
Circular dependency detected among features: ['notes', 'reports']. Review the 'constraints' section in your .uvl file.
```

When refinements take part in the cycle, the message adds a sentence naming them. A feature declared twice is reported as such.

```
Duplicate features in the product: <package> is declared more than once: [entries]. Keep one entry per feature in pyproject.toml.
```

### Example

```uvl
constraints
    reports => notes
    followers => mailer
    digest => mailer
```

With `pyproject.toml` declaring `cache, landing, mailer, followers, notes, reports, digest`, the load order is this.

```
1  cache
2  landing
3  mailer
4  followers       ← after mailer
5  notes
6  reports         ← after notes
7  digest          ← after mailer
```

---

## Loading one feature

`FeatureLoader.load(ref)` finds the feature's copy, checks it, imports it and hands it to `FeatureIntegrator`.

### Find the copy

`FeatureLinkResolver` looks under the product's `features/<org_safe>/` for `<name>@<version>`, or `<name>` for an editable entry.

- When that path is missing it takes the first `<name>@*` entry in sorted order, with a warning if that is another version. A pinned entry never falls back to the bare `<name>`.
- When nothing matches, or the layout check fails, the loader assumes a pip-installed package, as in a built image, and imports it directly. If that import fails too, the error names both causes, for example `Cannot import splent_io.splent_feature_notes: No module named ... No usable local copy either: Missing src/ in feature: <link path>`.
- After the import it checks which copy ran. A package from a local directory other than the product link (a broken link, or the editable checkout imported first) logs a warning naming both paths, and with `strict=True` raises `FeatureError`. A package from `site-packages` is not reported.

### A copy named by `SPLENT_FEATURE_SOURCES`
{: #feature-sources }

`SPLENT_FEATURE_SOURCES` names, for one or more features, the directory to load instead of the product's link. The value is a comma separated list of `name=directory` pairs, the directory being the feature's root, the one that holds `src/`.

```
SPLENT_FEATURE_SOURCES=splent_feature_notes=/workspace/splent_feature_notes
```

A named feature skips the link lookup and loads from that directory. A path that is not a directory is treated like a missing link, and the feature is imported from wherever Python finds it, so a typo quietly runs another copy. The message `SPLENT_FEATURE_SOURCES names <path> for <feature>, which is not a directory` appears only, after `No usable local copy either`, when that import fails as well.

Nobody sets it by hand. [`feature:test`](/cli/feature/test#which-copy-is-tested) sets it for the feature whose suite it runs, so the app under test imports the copy the tests come from, usually the editable working copy, even when the product pins another version. Its `--with` option adds the working copies of [other features](/cli/feature/test#testing-two-features-together) to the list.

### Check the layout and import

`FeatureStructureValidator` checks for `<feature_dir>/src/<org_safe>/<name>/` and raises `FeatureError` when it is missing. `FeatureImporter` then does three things.

1. Adds `src/` to `sys.path`. [`NamespaceManager`](/framework/application-initialization#1-namespaces) already did this for every declared feature at startup, so this matters only for a loader used on its own. Undeclared features never reach `sys.path`.
2. Imports the package, `importlib.import_module(ref.import_name())`.
3. Imports the conventional submodules `routes`, `models`, `hooks` and `signals`. A missing one is skipped, in either mode. One that exists but fails to import raises `FeatureError` naming the missing module.

### Integrate

`FeatureIntegrator.integrate()` runs these steps in this order.

| Step | What happens |
|------|--------------|
| 5a. Config injection | Calls `<feature>.config.inject_config(app)` if `config.py` exists. Every key it adds or changes is traced (`app.extensions["splent_config_trace"]`), which [`product:config`](/cli/product/config) shows. A value weaker than what the product's `config.py` chose is put back (see [Configuration hierarchy](/framework/configuration#configuration-hierarchy)), and the keys the feature declares in `[tool.splent.config_schema]` are then resolved and typed |
| 5b. Model extensions | For a refiner, applies the mixins in `[tool.splent.refinement.extends].models` to the base's models. Each mixin comes from the refiner's own `models` module. A mixin that cannot be imported logs a warning (`FeatureError` with `strict=True`). An attribute that collides with another refiner's or the base model's raises `FeatureError` and nothing of that mixin is applied. Applying the same mixin again is a no-op |
| 5c. Feature init | Calls `<feature>.init_feature(app)` if present, the feature's main startup hook. It registers services, template hooks and navigation, and initializes extensions |
| 5d. Service overrides | Logs the service overrides of a refiner. The override itself happened in 5c, when `init_feature` called `refine_service()` for a service declared in `overrides.services` |
| 5e. Blueprints | Imports the route modules refiners declared for this feature in `extends.routes`, then registers the feature's own `Blueprint` instances (those whose import name is the feature package or a submodule). A blueprint `routes.py` re-imports from `__init__.py` is registered once. A refiner rule that repeats a rule of the base or another refiner, for an overlapping method (not `HEAD` or `OPTIONS`), raises `FeatureError`, and so does an extended blueprint that fails to register |
| 5f. Context, translations, commands | Collects `inject_context_vars` (called on every render, not now), registers the feature's `translations/` with Flask-Babel and registers its CLI commands |

---

## Refinements

### RefinementRegistry

`FeatureManager` fills the registry after the load order is resolved and before any feature loads. The integrate phase reads it (5b, 5d, 5e), and so does the post-load step that applies template overrides. For every feature it reads `[tool.splent.contract.extensible]` and `[tool.splent.refinement]` from the first source that has them.

1. The feature's own `pyproject.toml`, through its link under `<product>/features/`. An editable entry with no link falls back to `<WORKING_DIR>/<name>/pyproject.toml`. A pinned entry never does, because that directory is the editable working copy.
2. The product's `splent.contracts.json`, which [`product:build`](/cli/product/build) writes, because a built image ships features as installed packages without their `pyproject.toml`.

It validates the refinements against the extensible contracts (see [Validation](/foundations/extensibility/validation)) and refuses to start with `FeatureError` when a rule fails. A declaration with the wrong shape is reported with the feature and the key path, for example `splent_feature_x: refinement.extends.models[0] is missing "mixin"`.

No feature can modify the registry. While features load, hook replacements are queued and applied once the last feature has loaded.

### Collisions between refiners

Before the first feature loads, `FeatureManager` collects what every refiner brings (`refinement/facts.py`). The declarations come from the registry, the attributes each mixin adds and each base model defines from the imported classes, and the template files from each package's `templates/`. It passes them to `find_conflicts` (`refinement/conflicts.py`), the rules `product:validate` also runs. Any conflict raises one `FeatureError` headed `The refiners of this product collide, so it cannot start.`, in strict and non-strict mode alike. The rules are in [Validation](/foundations/extensibility/validation#collisions-between-refiners).

To read mixins and models this early, the boot imports `<refiner>.models` and `<base>.models` from the product's copies. That runs a refiner's package `__init__` before its base has loaded. What it registers at import time stays registered, and a hook replacement it asks for waits for the end of the load. A module that cannot be imported this early logs a WARNING and is left out of the check, and the loader reports the error in its turn.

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

Keys are package names. `refinement` and `extensible` are the two TOML tables as JSON, with the same keys, and both are optional.

| Situation | Result |
|-----------|--------|
| An `entry` with another version than the product declares | A warning asking to rebuild |
| An unknown `format`, or invalid JSON | `FeatureError` with `strict=True`, otherwise a warning and the snapshot is ignored |
| Features found in neither source | One WARNING, `No refinement metadata found for N feature(s): ... product:build writes this metadata to splent.contracts.json in the product directory.` Their template overrides, hook replacements and model extensions are not applied. `FeatureError` with `strict=True` |

### Template overrides

A refiner overrides a template of its base by declaring the path in `[tool.splent.refinement.overrides] templates` and shipping a file at the same relative path in its own `templates/`. Flask searches blueprint folders in registration order, and the base registers first, so once every feature has loaded the framework inserts a loader (`refinement/templates.py`) that serves only the declared paths from the refiner's `templates/`.

The resulting search order is the product's templates, then the declared overrides, then Flask's blueprint loader. A file the refiner ships without declaring it follows the normal blueprint order. The boot refuses an undeclared file that the base also ships (`undeclared-template`), and a declared path the refiner does not ship (`missing-template`).

---

## Service locator

Features register services by name in `init_feature(app)`, and other features look them up by that name, so a refiner can replace one without its callers knowing. [Service locator](/foundations/extensibility/service-locator) covers it in full.

| Function | Description |
|----------|-------------|
| `register_service(app, name, cls)` | Register a service class under a name |
| `get_service_class(app, name)` | The current class for a name |
| `service_proxy(name)` | A lazy proxy. Every attribute access looks the class up again and builds a new instance, so refinement overrides apply and services keep no state between calls. It needs an application context, not a request |

```python
from splent_framework.services.service_locator import register_service

def init_feature(app):
    register_service(app, "AuthenticationService", AuthenticationService)
```

```python
from flask import current_app
from splent_framework.services.service_locator import get_service_class

AuthService = get_service_class(current_app, "AuthenticationService")
```

---

## Feature hooks reference

The framework calls these during loading. They live in the feature's `__init__.py` and `config.py`.

```python
# __init__.py
from splent_framework.blueprints.base_blueprint import create_blueprint

# Expected: at least one Blueprint (a warning without it, an error with strict=True)
notes_bp = create_blueprint(__name__)

# Optional: one-time setup
def init_feature(app):
    # initialize extensions, configure services, etc.
    pass

# Optional: template globals
def inject_context_vars(app):
    return {
        "notes_enabled": True,
    }
```

```python
# config.py, called before init_feature and before blueprints are registered
# (required when strict=True)
def inject_config(app):
    app.config["NOTES_PATH"] = os.getenv("NOTES_PATH", "notes")
    app.config["NOTES_PAGE_SIZE"] = int(os.getenv("NOTES_PAGE_SIZE", "20"))
```

`create_blueprint(__name__)` names the blueprint after the feature (`splent_io.splent_feature_notes` becomes `notes`), the name every `url_for("notes.index")` and the `notes.assets` route rely on. `BaseBlueprint("splent_feature_notes", __name__)` by hand gives it another name and breaks both. `inject_context_vars` is not called during loading. It joins `app.context_processors` and runs on every render.

---

## Error handling

Every loading error raises `FeatureError`.

```python
from splent_framework.managers.feature_loader import FeatureError
```

| Situation | `strict=False` | `strict=True` |
|-----------|----------------|---------------|
| A feature neither linked under `features/` nor importable as an installed package | `FeatureError` | `FeatureError` |
| An import error, or an exception in `inject_config` or `init_feature` | `FeatureError` | `FeatureError` |
| A refinement that fails validation, or two refiners that collide | `FeatureError` | `FeatureError` |
| A `config.py` that imports a missing package (the error names it) | `FeatureError` | `FeatureError` |
| A refiner route module that cannot be imported | `FeatureError` | `FeatureError` |
| A feature `pyproject.toml` that is not valid TOML (the error names the feature and file) | `FeatureError` | `FeatureError` |
| A `commands.py` that needs a missing package | Warning, the feature loads without its commands | Same |
| A missing `config.py`, `inject_config(app)` or `init_feature(app)` | Skipped | `FeatureError` |
| A feature with no Blueprint | Warning | `FeatureError` |
| Two different Blueprint objects with the same name | The second is not registered | `FeatureError` |
| A declared model mixin that cannot be imported | Warning | `FeatureError` |
| A feature package loaded from another copy than its product link | Warning | `FeatureError` |
| A missing `routes`, `models`, `hooks` or `signals` submodule | Skipped | Skipped |

---

## See also

- [`feature:order`](/cli/feature/order). The load order, from `FeatureLoadOrderResolver`
- [`feature:xray`](/cli/feature/xray). Extension points, hooks and refinements
- [`db:seed`](/cli/database/seed). Runs seeders in the same order
- [Application initialization](/framework/application-initialization). Where `FeatureManager` is called
- [Architecture layers](/framework/architecture-layers). `BaseBlueprint`, used by every feature
- [Extensibility](/foundations/extensibility). Refinement features, service overrides, template hooks
- [`feature:contract`](/cli/feature/contract). Keep `inject_context_vars` and the contract in step during development
