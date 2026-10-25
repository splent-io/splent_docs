---
layout: default
title: product:validate
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/validate
nav_order: 3
---

# product:validate
{: .no_toc }

Checks that the product is a valid configuration of its SPL. It runs seven phases, the UVL selection, the contracts, the imports, the refiners, the menu keys, the parameters and the frontend, and gives one verdict. It exits 0 when the product is valid and 2 when it is not, so a pipeline can gate on it.

<figure class="splent-figure">
<svg viewBox="0 0 760 230" role="img" aria-labelledby="pv-fig-title">
  <title id="pv-fig-title">The phases of product:validate and its verdict</title>
  <defs>
    <marker id="pv-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PHASES, EACH ALONE WITH --only</text>
  <g text-anchor="middle">
    <rect x="20" y="40" width="116" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="78" y="68" font-size="12" font-weight="600" fill="var(--fg-strong)">1. Configuration</text>
    <text x="78" y="88" font-size="11" fill="var(--fg-muted)">UVL satisfiable</text>
    <text x="78" y="110" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">config</text>
    <rect x="148" y="40" width="116" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="206" y="68" font-size="12" font-weight="600" fill="var(--fg-strong)">2. Compatibility</text>
    <text x="206" y="88" font-size="11" fill="var(--fg-muted)">contracts agree</text>
    <text x="206" y="110" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">compat</text>
    <rect x="276" y="40" width="116" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="334" y="68" font-size="12" font-weight="600" fill="var(--fg-strong)">3. Dependencies</text>
    <text x="334" y="88" font-size="11" fill="var(--fg-muted)">imports allowed</text>
    <text x="334" y="110" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">deps</text>
    <rect x="404" y="40" width="116" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="462" y="68" font-size="12" font-weight="600" fill="var(--fg-strong)">4. Refinement</text>
    <text x="462" y="88" font-size="11" fill="var(--fg-muted)">refiners agree</text>
    <text x="462" y="110" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">refinement</text>
    <rect x="532" y="40" width="116" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="590" y="68" font-size="12" font-weight="600" fill="var(--fg-strong)">5. Menus</text>
    <text x="590" y="88" font-size="11" fill="var(--fg-muted)">menu keys exist</text>
    <text x="590" y="110" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">menus</text>
    <rect x="664" y="40" width="76" height="84" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="702" y="68" font-size="12" font-weight="600" fill="var(--fg-strong)">Verdict</text>
    <text x="702" y="90" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">exit 0</text>
    <text x="702" y="108" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">or 2</text>
  </g>
  <line x1="138" y1="82" x2="145" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>
  <line x1="266" y1="82" x2="273" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>
  <line x1="394" y1="82" x2="401" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>
  <line x1="522" y1="82" x2="529" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>
  <line x1="650" y1="82" x2="661" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>

  <path d="M 462 126 V 140 H 330 V 152" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>
  <path d="M 462 126 V 140 H 474 V 152" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>
  <path d="M 590 126 V 140 H 640 V 152" fill="none" stroke="var(--fg-muted)" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#pv-arrow)"/>
  <g text-anchor="middle">
    <rect x="262" y="156" width="136" height="56" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="330" y="180" font-size="12" font-weight="600" fill="var(--fg-strong)">This product</text>
    <text x="330" y="198" font-size="11" fill="var(--fg-muted)">a collision fails it</text>
    <rect x="406" y="156" width="136" height="56" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="474" y="180" font-size="12" font-weight="600" fill="var(--fg-strong)">The whole SPL</text>
    <text x="474" y="198" font-size="11" fill="var(--fg-muted)">a collision only warns</text>
    <rect x="560" y="156" width="160" height="56" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="640" y="180" font-size="12" font-weight="600" fill="var(--fg-strong)">A key with no entry</text>
    <text x="640" y="198" font-size="11" fill="var(--fg-muted)">warns, fails with --strict</text>
  </g>
</svg>
<figcaption>The first four phases must pass, and the fifth too with --strict. The sixth, the parameters, and the seventh, the frontend, run after them and must pass too. The pre-flight of product:derive and product:build runs phases 1 and 2, the product part of phase 4 and the errors of phases 6 and 7.</figcaption>
</figure>

---

## Example

```bash
splent product:validate
```

```
  Validating my_first_app...

  1. Configuration  (UVL — splent product:validate --only config)
     ✅ Feature selection is satisfiable (9 features)

  2. Compatibility  (contracts — splent product:validate --only compat)
     ✅ No collisions detected
     ℹ️  3 informational note(s)

  3. Dependencies  (imports — splent product:validate --only deps)
     ✅ All imports respect UVL constraints (12 checks)

  4. Refinement  (refiners, splent product:validate --only refinement)
     ✅ No refiners in this product
     ✅ The SPL has no refiners

  5. Menus  (layout keys, splent product:validate --only menus)
     ✅ [tool.splent.layout.menu] names no keys

  6. Parameters  ([tool.splent.config], splent product:validate --only params)
     ✅ Every value checked fits its feature's schema (3 values)
     ℹ️  4 values not checked, their features have no [tool.splent.config_schema]: landing and shop

  7. Frontend  (bundles, splent product:validate --only frontend)
     ℹ️  The shell of my_first_app provides bootstrap 5.2.0, bootstrap-css 5.2.0, feather icons (read from src/my_first_app/static/js/app.js)
     ⚠️  [F-LEGACY] 1 feature build in legacy mode, against the product's node_modules, and declare nothing of what they take from the page: landing. splent feature:frontend:init moves one to frontend/.
     ✅ 2 features with frontend/ checked: what they take from the page resolves, and their bundles match their manifests

  ✅ Product is valid.
```

## Options

| Option | Description |
|--------|-------------|
| `--only PHASE` | Run one phase, `config`, `compat`, `deps`, `refinement`, `menus`, `params` or `frontend`. |
| `--strict` | Fail on what phase 5 warns about, a menu key no entry has and keys it could not check. It changes nothing in the other phases. |
| `--pyproject PATH` | Validate this `pyproject.toml` instead of the product's, in every phase (see [A candidate pyproject or model](#a-candidate-pyproject-or-model)). |
| `--model FILE` | Validate against this UVL model instead of the product's, in phases 1, 3, 4 and 6, leaving the model's working copy alone. |
| `--print-config` | Print the resolved configuration as a 0/1 assignment. |
| `--features "a,b,..."` | Validate this comma-separated list instead of the features in `pyproject.toml`. |

```bash
splent product:validate --only config   # Only UVL satisfiability
splent product:validate --only compat   # Only contract compatibility
splent product:validate --only deps     # Only import constraints
splent product:validate --only refinement   # Only collisions between refiners
splent product:validate --only menus    # Only the keys of [tool.splent.layout.menu]
splent product:validate --only params   # Only the values of [tool.splent.config]
splent product:validate --only frontend # Only what the features' bundles need and ship
splent product:validate --strict        # The menu keys must pass too
```

### A candidate pyproject or model
{: #a-candidate-pyproject-or-model }

`--pyproject` checks a candidate `pyproject.toml`, such as the next pins of a product, as if it were the product's: its features, pins and settings in every phase. The pinned releases it names are read from the cache, so they must be resolved there. Up to CLI 1.44 phases 2 and 3 read the product's own pyproject and its `features/` links, so a candidate needed a scratch product.

`--model` checks against another UVL model, such as the next version of the line, and leaves the model's working copy alone. Phases 1, 3, 4 and 6 read it, and the output names it under the product. A product that needs a change of its line checks the change this way before the model is published.

```bash
splent product:validate --model <candidate.uvl>
splent product:validate --pyproject <candidate.toml> --only compat
```

---

## What it does

| Phase | Checks | Fails when |
|-------|--------|------------|
| **1. Configuration** | The selection, with the nodes the product's parameters select, satisfies the UVL model | A mandatory feature is missing, an exclusion or a cross-tree constraint is broken, a child is selected without its parent, or a parameter's value needs a feature the product lacks (see [below](#phase-1-configuration)) |
| **2. Compatibility** | Route, blueprint, model and service collisions between the features' contracts, the version of each required feature against the specifier its contract gives, the list each feature is in, and the network its services join | Two features register the same route or blueprint name. The product pins a release of a feature below the floor another feature requires (see [Version floors](#version-floors)). A feature whose contract says `env = "dev"` sits in `features` or `features_prod`, so the production image would install it, or one that says `env = "prod"` sits in `features_dev`. A feature's compose file puts its services on the shared `splent_network` instead of `name: ${SPLENT_NETWORK:-splent_network}`, where the product's app cannot reach them. A feature named after a product (`auth_uvlhub`) is a warning |
| **3. Dependencies** | The Python imports of the features respect the UVL constraints | A feature imports another without a UVL dependency |
| **4. Refinement** | The product's refiners against each other and their bases | A declaration the boot would reject, or any collision between refiners (see [below](#phase-4-refinement)) |
| **5. Menus** | Every key `hide` and `order` name in `[tool.splent.layout.menu]` has a menu entry | A table the boot refuses. With `--strict`, also a key no feature registers and keys that could not be checked (see [below](#phase-5-menus)) |
| **6. Parameters** | Every key of the product's `[tool.splent.config]` against the features that declare it, and the model's parameter nodes against their schemas | A value a feature's `[tool.splent.config_schema]` refuses, a required key left unset, a secret in the pyproject, a declaration that cannot be used, or a key no feature declares when every feature has a schema. Where the model and the schemas disagree is a warning (see [below](#phase-6-parameters)) |
| **7. Frontend** | What each feature with `frontend/` takes from the page against what the product's shell and its other features provide, and what its bundle ships | A peer or a shell capability nothing provides, or at a version out of its range, a singleton the shell provides in a bundle or one two bundles ship, a licence the feature cannot ship, a release whose bundle is not the one it built, a template that takes a global of the page its feature does not declare. A legacy feature, and anything loaded from another origin, is a warning (see [below](#phase-7-frontend)) |

The selection is `[tool.splent].features` plus `features_dev` or `features_prod` for the current `SPLENT_ENV` (`dev` when unset), and the nodes their parameters select. The compatibility phase checks a pinned feature against the contract of its pinned version (the product's link, or the exact cache snapshot), never against an editable checkout of the same feature.

`product:derive` and `product:build` run phases 1, 2, the product part of phase 4 and the errors of phases 6 and 7 as their pre-flight. When the contracts have warnings but no errors, the pre-flight goes on and prints `contract no conflicts, N warning(s), run 'splent product:validate' to review`.

### Phase 1. Configuration
{: #phase-1-configuration }

The solver gets a full assignment: each node of the model is 1 or 0. A node is 1 when it is

- the root, or a feature the product lists;
- a node without a package that a parameter selects from the product's value (CLI 1.40.0 and later, see [In the feature model](/foundations/feature-settings#in-the-feature-model)). `sells_subscriptions {param 'SHOP_SELLS', value 'subscriptions'}` is 1 when the product's `SHOP_SELLS` holds `subscriptions`, or when it sets nothing and the default does;
- an ancestor without a package of any of these, such as an abstract group (`session_type`).

An ancestor with a package is a feature like any other, and is 1 only when the product lists it. Up to CLI 1.39 one was added for its child, so a product that listed `card_payments` and not `shop` passed, and could not load. Now the solver sees the child without its parent and the selection is not satisfiable.

When the selection is not satisfiable, every rule of the model it breaks is named under the verdict (CLI 1.45 and later): a constraint that does not hold, with the state of each feature it names, a group with too few or too many selected children, a mandatory child left out, and a selected node whose parent is not. An or-group under a mandatory abstract node is named itself, since the node is selected only through it. The pre-flight of `product:derive` and `product:build` names them the same way.

```
     ❌ Configuration is NOT satisfiable under UVL constraints
        sold_kinds (or-group: sells_items, sells_subscriptions) has no selected child (it is mandatory under shop)
        the constraint notes_most_tagged => notes_tags does not hold: notes_most_tagged is selected, notes_tags is not
```

`--print-config` shows the assignment, the parameter nodes included.

```
     ✅ Feature selection is satisfiable (12 features)

     shop=1
     bank_transfer=0
     card_payments=1
     sells_items=1
     sells_subscriptions=0
```

A CLI that does not select parameter nodes leaves them at 0, so a model with a mandatory one, or with a constraint such as an `or` group under `shop`, makes every product that selects the feature unsatisfiable. Release the CLI before publishing such a model.

### Version floors
{: #version-floors }

A contract may give a PEP 440 specifier after the name of a feature it requires, `requires.features = ["notes>=1.20.0"]`, when it calls an API that release added (see [Version floors in a contract](/cli/feature/contract#version-floors)). The compatibility phase checks every such entry in `features`, `features_manual` and `features_optional` against the copy of that feature the product loads. The features are those of the selection, `features` plus `features_dev` or `features_prod` for `SPLENT_ENV` (`dev` when unset), so a floor a development feature sets, or one set on it, is checked too. The pre-flight of `product:derive` and `product:build` checks the selection of the environment it derives or builds.

| The product has the required feature | Result |
|--------------------------------------|--------|
| Pinned at a version that meets the specifier | Nothing to report |
| Pinned at a version that does not meet it | An error, so the product fails |
| Pinned at a version that cannot be compared with the specifier (not a PEP 440 version, such as `main`) | A warning, `reports requires notes>=1.20.0, and the product pins notes at main, which is not a version that can be compared.` |
| Editable, with a `[project].version` that does not meet it, or none | A warning, since the working copy is not released yet |
| Not at all | Nothing here. A missing hard requirement is reported as missing, a missing optional one is fine |

A specifier that is not PEP 440 is an error. A version is compared with its leading `v` dropped, and pre-releases count. A CLI up to 1.35 reads a specifier as part of the feature's name, so release a contract that carries one only once everything that reads it runs CLI 1.36.0 or later (see [Version floors in a contract](/cli/feature/contract#version-floors)).

```
     ❌ [requires] reports requires notes>=1.20.0, but the product pins notes at v1.19.0. Pin a release of notes that satisfies it.
```

### Phase 4. Refinement
{: #phase-4-refinement }

The phase applies the rules the framework applies at boot (see [Collisions between refiners](/foundations/extensibility/validation#collisions-between-refiners)), without importing any feature. It reads each feature the product loads from the copy the boot would use, the editable clone or the snapshot of the pinned version. Declarations come from the feature's `pyproject.toml`, what each mixin adds and each base model defines from the source (following imports between the feature's modules), and the templates from a walk of `templates/`.

It also reports two collisions the framework only finds while applying a mixin. These are two columns that map to the same table column under different attribute names, and a method marked `@typing.override` over a column or relationship of the base. Any conflict, and any declaration error the boot would raise, fails the product.

In the outputs below, `sales` and `bundles` are refiners of `shop`, next to `collections`, which overrides no template of `shop`.

```
  4. Refinement  (refiners, splent product:validate --only refinement)
     ❌ [duplicate-override] splent_feature_bundles and splent_feature_sales both override the template shop/list.html of splent_feature_shop. Only one refiner may override it. Keep the override in one of them, or declare them incompatible in the UVL with !(bundles & sales).
     ❌ [attribute-twice] splent_feature_collections and splent_feature_sales both add collection_id to the model Item of splent_feature_shop. Rename it in one of the mixins, or declare them incompatible in the UVL with !(collections & sales).
     ✅ No other pair of refiners the UVL model allows together collides (3 refiners)

  ❌ Product validation failed.
```

A feature with no local copy is listed as `⚠️  <names> was not checked, there is no local copy of it`.

#### The whole SPL

Then the phase runs every pair of the SPL's refiners that has a local copy through the rules. For each pair that collides, the SAT machinery of phase 1 asks whether the UVL model lets a product select both. If it does, the phase warns with the constraint that would rule the pair out. A warning never fails the product.

```
  4. Refinement  (refiners, splent product:validate --only refinement)
     ✅ No collisions between the refiners of this product (1 refiner)
     ⚠️  The UVL model allows bundles and sales in one product, and they collide. Add !(bundles & sales) to its constraints.
         splent_feature_bundles and splent_feature_sales both override the template shop/list.html of splent_feature_shop. Only one refiner may override it. Keep the override in one of them, or declare them incompatible in the UVL with !(bundles & sales).
```

Pairs the product already has are reported once, as errors of the product part. The SPL part compares refiner with refiner (`duplicate-override` and `attribute-twice`), so a problem of a single refiner the product does not select shows when a product that selects it is validated. It may also print these lines.

| Line | When |
|------|------|
| `✅ The SPL has one refiner, so no pair of refiners can collide` | One refiner |
| `✅ The SPL has no refiners` | None |
| `ℹ️  <names> were not checked across the SPL, there is no local copy of them` | Refiners without a local copy |
| `⚠️  <a> and <b> collide, and whether the UVL model allows them in one product could not be checked (<reason>). If it does, add !(a & b) to its constraints.` | The SAT check cannot decide |
| `ℹ️  The SPL was not checked, its UVL model is not available` | No UVL model |

#### Limits

The source is read, not run. A class body is read as if every branch of an `if` in it ran, so an attribute a mixin adds only under a runtime condition can be reported as a collision the boot would not raise. A decorator the check does not know is taken to keep the `@typing.override` mark.

### Phase 5. Menus
{: #phase-5-menus }

`[tool.splent.layout.menu]` hides and orders [menu entries](/framework/menus-and-shells#the-products-hide-and-order) by key, and the shell ignores a key no entry has. So a typo, or a feature that left the product, hides nothing and nobody is told. The phase finds those keys.

The entries exist only once every feature's `init_feature` has run, so the phase builds the product's app, as the boot does, in a process of its own, and asks the framework's `unknown_menu_keys`. It reads the table the command read, so `--pyproject` applies here too. A table that names no key passes without building anything.

```
  5. Menus  (layout keys, splent product:validate --only menus)
     ℹ️  Checked in my_first_app_web, where the product's features are installed
     ℹ️  debug has an entry in dev only, from splent_feature_debug (features_dev)
     ⚠️  noets (hide) has no entry: no feature of the product registers it
     ✅ No errors (the warnings above fail with --strict)
```

| Finding | Without `--strict` | With `--strict` |
|---------|--------------------|-----------------|
| Every key has an entry | `✅ Every key [tool.splent.layout.menu] names has an entry (<n> keys)` | The same |
| A key no feature of the product registers | A warning, `<key> (hide) has no entry` | An error |
| A key only the features of `features_dev`, or only those of `features_prod`, register | A note, `<key> has an entry in dev only, from <features> (features_dev)`, never counted against the product, since that is what it declares | The same |
| A key no feature read registers, while a feature that may register it has no local copy | A warning, `<key> (hide) was not checked: no feature read registers it, and <feature> has no local copy to read` | An error |
| The app could not be built | A warning, `The menu keys were not checked, <why>` | An error |
| A table the boot refuses, such as `hide` that is not a list of keys | An error, `[tool.splent.layout.menu]: <reason>`, since the product would not start | The same |

The app is built for the current `SPLENT_ENV`, so the features of the other environment's list are read from their source instead, for the keys their `register_menu_item` and `register_user_menu_item` calls name. That is how a key of debug, a development feature, is told apart from a typo.

Building the app imports every feature, and the CLI container does not install the features' packages. When the app cannot be built there for a package it lacks, the phase runs again in the product's web container, `<product>_web`, if it is up, and says so with `Checked in <product>_web`. If it is not, the warning names the package and asks for `splent product:up --dev`. The CLI installed in that container has to be 1.37.0 or later, or the warning says it cannot check the keys, and a build that takes longer than five minutes is given up with a warning too.

### Phase 6. Parameters
{: #phase-6-parameters }

A product decides values for its features in `[tool.splent.config]`. Before this phase nothing compared them with what the features read: a misspelt key went to the environment where nobody read it, and a value of the wrong type reached a feature that kept its default. The phase reads each selected feature's `[tool.splent.config_schema]` (see [Typed parameters](/foundations/feature-settings#typed-parameters)) from the copy the product uses, without building the app. It reads the features of every list, `features`, `features_dev` and `features_prod`.

| Finding | Result |
|---------|--------|
| A value the feature's schema refuses: the type, the range, the choices, the pattern | An error naming the key, the feature, what was expected and what came |
| A `template` value that neither the product nor any of its features ships | An error |
| A `required` key bound at `derivation` that the product does not set | An error |
| A `required` key bound at `deploy` that neither the product nor its `docker/.env.*.example` sets | A warning: the deployment's `.env` must, or the app does not start |
| A `secret` in the product's pyproject | An error, without the value |
| A schema that cannot be used | An error, `<feature>: [tool.splent.config_schema] <key>: <why>` |
| A key of a feature's `[tool.splent.config]` its schema leaves out | A warning |
| A key no selected feature declares (in its schema, its `[tool.splent.config]`, its contract or its `docker/.env.example`), that the framework does not read and the product's own source does not name | An error when every feature has a schema, a warning otherwise, since a feature without one may read it without declaring it |
| A key of a feature without a schema | One note for all of them, never a failure |

With the product's model at hand, the phase also compares the model's [parameter nodes](/foundations/feature-settings#in-the-feature-model) with the schemas of the product's features. The nodes of a feature the product does not select are left alone, since its schema is not read.

| Finding | Result |
|---------|--------|
| A `uvl = true` parameter with no node in the model | A warning, `<KEY> (<feature>) has uvl = true and the model has no node for it` |
| A choice of a `uvl = true` enum with no node | A warning: a product that chooses it selects nothing in the alternative |
| A choice of a `uvl = true` list with no node | A note: a product naming it is not constrained by the model |
| A node for a key its feature does not declare, declares without `uvl = true`, or a value the key does not accept | A warning naming the node |
| A node with `value` and no `param` on itself or its parent, a parameter node with a package, or a bool's node with a `value` | A warning naming the node |
| The nodes the product's values select | A note, `The parameters select sells_subscriptions (SHOP_SELLS = subscriptions) in the model` |
| No model, while a feature has a `uvl = true` parameter | A note that they were not compared |

```
  6. Parameters  ([tool.splent.config], splent product:validate --only params)
     ❌ NOTES_MAX_ATTACHMENT_SIZE (notes): expected a size (100M, 1G or a number of bytes), got '20 megas'
     ❌ SHOP_SELLS (shop): expected a list of strings among items, subscriptions, gift_cards, got 'rentals' (not among the choices)
     ⚠️  NOTES_PUBLIC_INDX is declared by no feature of this product: a misspelt key, or one a feature without a schema reads without declaring it
     ℹ️  7 values not checked, their features have no [tool.splent.config_schema]: cache, indexer and mailer
     ℹ️  The model has no node for gift_cards of SHOP_SELLS, so a product naming it is not constrained by it
     ℹ️  The parameters select sells_subscriptions (SHOP_SELLS = subscriptions) in the model
```

The pre-flight of `product:derive` and `product:build` checks the features of the environment it derives or builds, and stops on the errors, which would stop the app at boot. It prints `params   <n> values fit the features' schemas`.

### Phase 7. Frontend
{: #phase-7-frontend }

A feature with [`frontend/`](/cli/feature/compile#a-feature-with-frontend) ships its own bundle, whose modules no other bundle sees, so two features never clash over a private library. What they can clash over lives on the page: the shell's singletons, its CSS and icons, a library a page can hold once. Each feature declares what it takes from the page, and the phase checks the declarations against each other, without Node, network or wheel. A pinned feature is read from the `[tool.splent.contract.frontend]` its release wrote and checked in its snapshot, so a CI that ran `product:resolve` has all it needs. A working copy is read from its `frontend/package.json` and the manifest its last build wrote.

**The shell.** The product provides it until a feature does. A product declares what it provides in its `package.json`, under `splent.provides`:

```json
{
  "name": "my_first_app",
  "splent": {
    "schema": 1,
    "provides": {
      "bootstrap":     { "kind": "lib",   "global": "bootstrap", "version": "5.2.0" },
      "bootstrap-css": { "kind": "css",   "version": "5.2.0" },
      "icons":         { "kind": "icons", "set": "feather" }
    }
  }
}
```

A product that declares nothing is read from the template's shell, the AdminKit build in `src/<product>/static/js/app.js`, which states the Bootstrap it bundles and carries feather. The first line of the phase says what the shell provides and where that was read.

| Finding | Result |
|---------|--------|
| A `peerDependency` the shell does not provide (`F-PEER-MISSING`) | An error, `charts needs bootstrap ^5.2.0 (peerDependency), and nothing provides it` |
| A peer the shell provides at a version out of its range (`F-PEER-RANGE`), npm's ranges read in Python | An error, `wizard needs bootstrap ^5.3.0 (peerDependency); my_first_app provides 5.2.0` |
| A capability of `splent.shell` (`bootstrap`, `bootstrap-css`, `icons`) the shell does not provide, or another icon set | An error, as a peer |
| An API of `splent.consumes`, `{"<name>": {"feature": "<provider>", "range": "^1"}}`, that the provider does not declare in `splent.provides` at a version in range, or a provider the product does not select or that builds in legacy mode (`F-CONSUMES-RANGE`) | An error |
| Two providers of one name, a feature and the shell or two features (`F-PROVIDER-DUP`) | An error |
| A bundle that ships a singleton the shell provides, Bootstrap or feather (`F-SINGLETON-BUNDLED`), but the one of the feature that is the shell: its `splent.provides` names the singleton's capability under the global the registry gives it, `"bootstrap": {"kind": "lib", "global": "bootstrap", ...}` | An error. The build refuses it too |
| Two bundles that ship a singleton one feature provides, such as Dropzone, whose `autoDiscover` makes every `.dropzone` of a page a zone (`F-SINGLETON-BUNDLED`) | An error naming both |
| A package a bundle ships under a licence its feature may not ship (`F-LICENSE`), or one to review (`F-LICENSE-REVIEW`) | An error, or a warning; a [licence exception](/cli/feature/release#licences-and-audit) still applies |
| A release whose `assets/dist` does not match its manifest, or whose manifest is not the one its contract names (`F-DIST-STALE`), or that has none (`F-DIST-MISSING`) | An error |
| A working copy whose bundle no longer matches its sources (`F-DIST-STALE`) | A warning, `run splent feature:compile <feature>` |
| A template of a feature with `frontend/` that uses a global of the page it does not declare: `bootstrap.*` without the peer or the `bootstrap` capability, `feather.*` without `icons`, a global AdminKit happens to expose (`Chart`, `flatpickr`), or one of Metronic's (`F-GLOBAL-UNDECLARED`) | An error |
| A feature in legacy mode (`F-LEGACY`), and the globals of the page its code and templates use | A warning: it declares nothing, and still validates |
| A `src`, a stylesheet, an `@import`, a `url()`, a `fetch`, an `import()` or a worker to another origin, or a string that names a CDN, in the templates and the own JS and CSS of a feature with `frontend/` (`F-CDN`) | An error: it ships what it loads, an npm dependency or `splent.vendored`. A host it asks for in `splent.csp`, a service it talks to, is no CDN. A navigation link is no load |
| The same in a feature in legacy mode, or in the product's templates (`F-CDN`) | A warning, until the last legacy features migrate |
| A source of a feature's `splent.csp` the product does not approve in `[tool.splent.csp]`, or one the product approves and no selected feature asks for (`F-CSP-UNAPPROVED`) | A warning: it is not added to the [policy of the page](/framework/configuration#content-security-policy-per-page). The message gives the lines to approve, one per directive |
| A source the policy never takes (`'unsafe-inline'`, `'unsafe-eval'`, `*`, `http:`, `data:` in `script-src`), asked for or approved, or a malformed `[tool.splent.csp]` (`F-CSP-FORBIDDEN`) | An error |

```
  7. Frontend  (bundles, splent product:validate --only frontend)
     ℹ️  The shell of my_first_app provides bootstrap 5.2.0, bootstrap-css 5.2.0, feather icons (read from src/my_first_app/static/js/app.js)
     ❌ [F-PEER-RANGE] wizard needs bootstrap ^5.3.0 (peerDependency); my_first_app provides 5.2.0.
     ❌ [F-SINGLETON-BUNDLED] gallery and uploads each bundle dropzone, and a page holds one (Dropzone.autoDiscover makes every .dropzone of the page a zone): one of them provides it, the others use what it provides.
     ❌ [F-CDN] reports loads from other origins, which the page then depends on: https://cdn.jsdelivr.net/npm/d3@7 (templates/hooks/report.html). A feature with frontend/ ships what it loads (an npm dependency, or splent.vendored), or asks for the host in splent.csp when it is a service it talks to.
     ⚠️  [F-CSP-UNAPPROVED] sandbox asks the pages it draws on for "connect-src https://models.example.org", which the product does not approve, so they are not added. Approve them in [tool.splent.csp]: sandbox = ["connect-src https://models.example.org"].
```

The pre-flight of `product:derive` and `product:build` checks the features of the environment it derives or builds and stops on the errors, which would break the pages that load those bundles, with `frontend [<code>] <message>`. [`product:build`](/cli/product/build#dockerfrontendlockjson) writes the same reading to `docker/frontend.lock.json`.

## Requirements

- A selected product (`SPLENT_APP`).
- For phase 5, when the product's table names keys, an app that builds: where the command runs, or in the product's web container.

---

## See also

- [`feature:compat`](/cli/feature/compat) compares two features.
- [`feature:xray`](/cli/feature/xray) shows refinements and hook usage.
- [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose) explains why refiners are kept few and shallow.
- [`product:missing`](/cli/product/missing) lists the features the model requires and the product does not declare.
