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

Checks that the product is a valid configuration of its SPL. It runs four phases, the UVL selection, the contracts, the imports and the refiners, and gives one verdict. It exits 0 when the product is valid and 2 when it is not, so a pipeline can gate on it.

<figure class="splent-figure">
<svg viewBox="0 0 760 230" role="img" aria-labelledby="pv-fig-title">
  <title id="pv-fig-title">The four phases of product:validate and its verdict</title>
  <defs>
    <marker id="pv-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PHASES, EACH ALONE WITH --only</text>
  <g text-anchor="middle">
    <rect x="20" y="40" width="140" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="90" y="68" font-size="13" font-weight="600" fill="var(--fg-strong)">1. Configuration</text>
    <text x="90" y="88" font-size="11.5" fill="var(--fg-muted)">UVL satisfiable</text>
    <text x="90" y="110" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">config</text>
    <rect x="176" y="40" width="140" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="246" y="68" font-size="13" font-weight="600" fill="var(--fg-strong)">2. Compatibility</text>
    <text x="246" y="88" font-size="11.5" fill="var(--fg-muted)">contracts agree</text>
    <text x="246" y="110" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">compat</text>
    <rect x="332" y="40" width="140" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="402" y="68" font-size="13" font-weight="600" fill="var(--fg-strong)">3. Dependencies</text>
    <text x="402" y="88" font-size="11.5" fill="var(--fg-muted)">imports allowed</text>
    <text x="402" y="110" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">deps</text>
    <rect x="488" y="40" width="140" height="84" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="558" y="68" font-size="13" font-weight="600" fill="var(--fg-strong)">4. Refinement</text>
    <text x="558" y="88" font-size="11.5" fill="var(--fg-muted)">refiners agree</text>
    <text x="558" y="110" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">refinement</text>
    <rect x="650" y="40" width="90" height="84" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="695" y="68" font-size="13" font-weight="600" fill="var(--fg-strong)">Verdict</text>
    <text x="695" y="90" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">exit 0</text>
    <text x="695" y="108" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">or 2</text>
  </g>
  <line x1="162" y1="82" x2="172" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>
  <line x1="318" y1="82" x2="328" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>
  <line x1="474" y1="82" x2="484" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>
  <line x1="630" y1="82" x2="646" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>

  <path d="M 558 126 V 140 H 500 V 152" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>
  <path d="M 558 126 V 140 H 668 V 152" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pv-arrow)"/>
  <g text-anchor="middle">
    <rect x="428" y="156" width="144" height="56" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="500" y="180" font-size="12.5" font-weight="600" fill="var(--fg-strong)">This product</text>
    <text x="500" y="198" font-size="11.5" fill="var(--fg-muted)">a collision fails it</text>
    <rect x="596" y="156" width="144" height="56" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="668" y="180" font-size="12.5" font-weight="600" fill="var(--fg-strong)">The whole SPL</text>
    <text x="668" y="198" font-size="11.5" fill="var(--fg-muted)">a collision only warns</text>
  </g>
</svg>
<figcaption>All four phases must pass. The pre-flight of product:derive and product:build runs phases 1 and 2 and the product part of phase 4.</figcaption>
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

  ✅ Product is valid.
```

## Options

| Option | Description |
|--------|-------------|
| `--only PHASE` | Run one phase, `config`, `compat`, `deps` or `refinement`. |
| `--pyproject PATH` | Read this `pyproject.toml` instead of the product's. |
| `--print-config` | Print the resolved configuration as a 0/1 assignment. |
| `--features "a,b,..."` | Validate this comma-separated list instead of the features in `pyproject.toml`. |

```bash
splent product:validate --only config   # Only UVL satisfiability
splent product:validate --only compat   # Only contract compatibility
splent product:validate --only deps     # Only import constraints
splent product:validate --only refinement   # Only collisions between refiners
```

---

## What it does

| Phase | Checks | Fails when |
|-------|--------|------------|
| **1. Configuration** | The selection satisfies the UVL model | A mandatory feature is missing, an exclusion or a cross-tree constraint is broken |
| **2. Compatibility** | Route, blueprint, model and service collisions between the features' contracts, the version of each required feature against the specifier its contract gives, the list each feature is in, and the network its services join | Two features register the same route or blueprint name. The product pins a release of a feature below the floor another feature requires (see [Version floors](#version-floors)). A feature whose contract says `env = "dev"` sits in `features` or `features_prod`, so the production image would install it, or one that says `env = "prod"` sits in `features_dev`. A feature's compose file puts its services on the shared `splent_network` instead of `name: ${SPLENT_NETWORK:-splent_network}`, where the product's app cannot reach them. A feature named after a product (`auth_uvlhub`) is a warning |
| **3. Dependencies** | The Python imports of the features respect the UVL constraints | A feature imports another without a UVL dependency |
| **4. Refinement** | The product's refiners against each other and their bases | A declaration the boot would reject, or any collision between refiners (see [below](#phase-4-refinement)) |

The selection is `[tool.splent].features` plus `features_dev` or `features_prod` for the current `SPLENT_ENV` (`dev` when unset). The compatibility phase checks a pinned feature against the contract of its pinned version (the product's link, or the exact cache snapshot), never against an editable checkout of the same feature.

`product:derive` and `product:build` run phases 1, 2 and the product part of phase 4 as their pre-flight. When the contracts have warnings but no errors, the pre-flight goes on and prints `contract no conflicts, N warning(s), run 'splent product:validate' to review`.

### Version floors
{: #version-floors }

A contract may give a PEP 440 specifier after the name of a feature it requires, `requires.features = ["auth>=1.20.0"]`, when it calls an API that release added (see [Version floors in a contract](/cli/feature/contract#version-floors)). The compatibility phase checks every such entry in `features`, `features_manual` and `features_optional` against the copy of that feature the product loads. The features are those of the selection, `features` plus `features_dev` or `features_prod` for `SPLENT_ENV` (`dev` when unset), so a floor a development feature sets, or one set on it, is checked too. The pre-flight of `product:derive` and `product:build` checks the selection of the environment it derives or builds.

| The product has the required feature | Result |
|--------------------------------------|--------|
| Pinned at a version that meets the specifier | Nothing to report |
| Pinned at a version that does not meet it | An error, so the product fails |
| Pinned at a version that cannot be compared with the specifier (not a PEP 440 version, such as `main`) | A warning, `profile requires auth>=1.20.0, and the product pins auth at main, which is not a version that can be compared.` |
| Editable, with a `[project].version` that does not meet it, or none | A warning, since the working copy is not released yet |
| Not at all | Nothing here. A missing hard requirement is reported as missing, a missing optional one is fine |

A specifier that is not PEP 440 is an error. A version is compared with its leading `v` dropped, and pre-releases count. A CLI up to 1.35 reads a specifier as part of the feature's name, so release a contract that carries one only once everything that reads it runs CLI 1.36.0 or later (see [Version floors in a contract](/cli/feature/contract#version-floors)).

```
     ❌ [requires] profile requires auth>=1.20.0, but the product pins auth at v1.19.0. Pin a release of auth that satisfies it.
```

### Phase 4. Refinement
{: #phase-4-refinement }

The phase applies the rules the framework applies at boot (see [Collisions between refiners](/foundations/extensibility/validation#collisions-between-refiners)), without importing any feature. It reads each feature the product loads from the copy the boot would use, the editable clone or the snapshot of the pinned version. Declarations come from the feature's `pyproject.toml`, what each mixin adds and each base model defines from the source (following imports between the feature's modules), and the templates from a walk of `templates/`.

It also reports two collisions the framework only finds while applying a mixin. These are two columns that map to the same table column under different attribute names, and a method marked `@typing.override` over a column or relationship of the base. Any conflict, and any declaration error the boot would raise, fails the product.

In the outputs below, `seasons` and `festival` are hypothetical refiners of `events`, and `editions` overrides no template of `events`.

```
  4. Refinement  (refiners, splent product:validate --only refinement)
     ❌ [duplicate-override] splent_feature_festival and splent_feature_seasons both override the template events/list.html of splent_feature_events. Only one refiner may override it. Keep the override in one of them, or declare them incompatible in the UVL with !(festival & seasons).
     ❌ [attribute-twice] splent_feature_editions and splent_feature_seasons both add edition_id to the model Event of splent_feature_events. Rename it in one of the mixins, or declare them incompatible in the UVL with !(editions & seasons).
     ✅ No other pair of refiners the UVL model allows together collides (3 refiners)

  ❌ Product validation failed.
```

A feature with no local copy is listed as `⚠️  <names> was not checked, there is no local copy of it`.

#### The whole SPL

Then the phase runs every pair of the SPL's refiners that has a local copy through the rules. For each pair that collides, the SAT machinery of phase 1 asks whether the UVL model lets a product select both. If it does, the phase warns with the constraint that would rule the pair out. A warning never fails the product.

```
  4. Refinement  (refiners, splent product:validate --only refinement)
     ✅ No collisions between the refiners of this product (1 refiner)
     ⚠️  The UVL model allows festival and seasons in one product, and they collide. Add !(festival & seasons) to its constraints.
         splent_feature_festival and splent_feature_seasons both override the template events/list.html of splent_feature_events. Only one refiner may override it. Keep the override in one of them, or declare them incompatible in the UVL with !(festival & seasons).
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

## Requirements

- A selected product (`SPLENT_APP`).

---

## See also

- [`feature:compat`](/cli/feature/compat) compares two features.
- [`feature:xray`](/cli/feature/xray) shows refinements and hook usage.
- [Refine, extend or compose](/foundations/extensibility/refine-extend-or-compose) explains why refiners are kept few and shallow.
- [`product:missing`](/cli/product/missing) lists the features the model requires and the product does not declare.
