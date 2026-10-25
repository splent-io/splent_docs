---
layout: default
title: UVL feature model
parent: Sources of truth
grand_parent: Foundations
permalink: /foundations/sources-of-truth/uvl
nav_order: 2
---

# UVL feature model
{: .no_toc }

The UVL (Universal Variability Language) file is the formal model of an SPL. It says which features exist, which are mandatory or optional, and which combinations are valid. It is not stored in a product. It lives in its own repository while you author it, and everywhere else it is resolved from a DOI.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## What it governs

| Question | Answered by |
|----------|-------------|
| Which features does this product include, at which versions? | `pyproject.toml` |
| Is this combination of features valid? | The UVL model |

The UVL has no version numbers. Versions live in `pyproject.toml` only, written by [`feature:attach`](/cli/feature/attach) and its siblings.

---

## Location

<figure class="splent-figure">
<svg viewBox="0 0 760 236" role="img" aria-labelledby="uvl-fig-title">
  <title id="uvl-fig-title">Where a product's UVL model is looked for, in order</title>
  <defs>
    <marker id="uvl-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="30" width="150" height="110" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="95" y="62" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">pyproject.toml</text>
  <text x="95" y="90" text-anchor="middle" font-size="12" fill="var(--fg-muted)">spl names the line,</text>
  <text x="95" y="108" text-anchor="middle" font-size="12" fill="var(--fg-muted)">spl_model its DOI</text>

  <line x1="172" y1="85" x2="196" y2="85" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#uvl-arrow)"/>

  <rect x="200" y="30" width="170" height="110" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="222" cy="54" r="11" fill="var(--brand)"/>
  <text x="222" y="58" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">1</text>
  <text x="242" y="59" font-size="14" font-weight="600" fill="var(--fg-strong)">Working copy</text>
  <text x="216" y="92" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">splent_spl_&lt;core&gt;/</text>
  <text x="216" y="118" font-size="12" fill="var(--fg-muted)">yours, never overwritten</text>

  <line x1="372" y1="85" x2="381" y2="85" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#uvl-arrow)"/>

  <rect x="385" y="30" width="170" height="110" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="407" cy="54" r="11" fill="var(--brand)"/>
  <text x="407" y="58" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">2</text>
  <text x="427" y="59" font-size="14" font-weight="600" fill="var(--fg-strong)">Cache</text>
  <text x="401" y="92" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">.splent_cache/spls/</text>
  <text x="401" y="110" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">&lt;spl&gt;@&lt;version&gt;/</text>
  <text x="401" y="128" font-size="12" fill="var(--fg-muted)">derived data</text>

  <line x1="557" y1="85" x2="566" y2="85" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#uvl-arrow)"/>

  <rect x="570" y="30" width="170" height="110" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <circle cx="592" cy="54" r="11" fill="var(--fg-muted)"/>
  <text x="592" y="58" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">3</text>
  <text x="612" y="59" font-size="14" font-weight="600" fill="var(--fg-strong)">UVLHub</text>
  <text x="586" y="92" font-size="12" fill="var(--fg)">by DOI, no account</text>
  <text x="586" y="118" font-size="12" fill="var(--fg-muted)">CLI only</text>

  <path d="M 655 140 v 18 H 470 v -14" fill="none" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#uvl-arrow)"/>
  <text x="562" y="174" text-anchor="middle" font-size="12" fill="var(--fg)">what comes down is cached</text>

  <path d="M 200 196 v 8 H 555 v -8" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <text x="377" y="222" text-anchor="middle" font-size="13" fill="var(--fg)">The running app looks on disk only</text>
  <path d="M 570 196 v 8 H 740 v -8" fill="none" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="655" y="222" text-anchor="middle" font-size="13" fill="var(--fg)">The CLI also downloads</text>
</svg>
<figcaption>The first place that has the model wins. After one download, every later resolution works offline.</figcaption>
</figure>

```
<workspace>/
├── splent_spl_<core>/                       <- 1. the working copy, yours
│   ├── metadata.toml                        <-    name, description, DOI
│   └── <spl_name>.uvl                       <-    the feature model, tracked
├── .splent_cache/spls/                      <- 2. the cache, derived data
│   └── <spl_name>@<version or DOI slug>/
│       ├── metadata.toml
│       └── <spl_name>.uvl
├── <product_a>/
│   └── pyproject.toml                       <- spl + DOI
└── <product_b>/
    └── pyproject.toml                       <- same SPL, its own pin
```

- **The working copy** is `splent_spl_<name without _spl>/`, or the literal `splent_spl_<name>/`. A fetch never overwrites it.
- **The cache** leaf is keyed on the pin's `version` when it has one, as a filesystem-safe slug (`v4` stays `v4`), and on the DOI slug otherwise. A cached copy whose `metadata.toml` records another DOI than the pin, or does not parse, is skipped, so a product never derives from another product's version of the same SPL. When a fetch finds its version directory holding another DOI's model, it caches under `<name>@<DOI slug>/` instead.
- **UVLHub** is asked by DOI, and the download goes into the cache.

The running application never downloads. `splent_framework.utils.uvl_resolver` looks in the working copy, then the cache (`<name>@<version>/`, `<name>@<DOI slug>/`, `<name>/`, and, with no version pinned, any other `<name>@*`), then `<product>/uvl/<file>` when the product names its model with `[tool.splent.uvl].file`. With no model on disk the app still starts and loads features in `pyproject.toml` order.

An SPL name must be a single directory name. A path separator, `..`, a leading `.` or a control character is refused, and nothing is ever written outside `.splent_cache/spls/`.

```
'<name>' is not a valid SPL name: it must be a single directory name, with no path separators, no '..' and no control characters.
```

A name with a control character is shown in Python repr form, for example `'demo\x00spl'`. A directory under `.splent_cache/spls/` whose name cannot be an SPL, such as `.trash`, is ignored.

---

## The pin in the product

A product names its SPL and pins the model by DOI.

```toml
[tool.splent]
spl = "sample_splent_spl"

[tool.splent.spl_model]
mirror = "uvlhub.io"
doi = "10.5281/zenodo.23076870"
concept_doi = "10.5281/zenodo.18873371"
version = "v4"
file = "sample_splent_spl.uvl"
```

- `doi` pins the exact bytes, the way `org/repo@version` pins a feature.
- `concept_doi` identifies the line across versions. [`spl:outdated`](/cli/spl/outdated) uses it to report a newer model.
- `file` is the model's filename on UVLHub. Without it the CLI asks for `<spl_name>.uvl`. A pin to v1 to v3 of the sample line needs `file = "sample_splent_app.uvl"`.

[`spl:pin`](/cli/spl/pin) writes this block in the product, and [`spl:publish`](/cli/spl/publish) writes the same keys into the working copy's `metadata.toml`. With the DOI inside the product, deriving needs only the product's repository and UVLHub. Several products can derive from one SPL, each pinning its own version.

---

## Format

The sample line every tutorial derives from (`sample_splent_spl`, v4 on UVLHub) looks like this.

```uvl
features
    sample_splent_spl
        mandatory
            auth {org 'splent-io', package 'splent_feature_auth'}
        mandatory
            public {org 'splent-io', package 'splent_feature_public'}
        mandatory
            theme {org 'splent-io', package 'splent_feature_theme'}
        mandatory
            settings {org 'splent-io', package 'splent_feature_settings'}
        optional
            redis {org 'splent-io', package 'splent_feature_redis'}
        optional
            mail {org 'splent-io', package 'splent_feature_mail'}
        optional
            confirmemail {org 'splent-io', package 'splent_feature_confirmemail'}
        optional
            profile {org 'splent-io', package 'splent_feature_profile'}
        optional
            reset {org 'splent-io', package 'splent_feature_reset'}
        optional
            admin {org 'splent-io', package 'splent_feature_admin'}
        optional
            mailhog {org 'splent-io', package 'splent_feature_mailhog'}
        optional
            phpmyadmin {org 'splent-io', package 'splent_feature_phpmyadmin'}
        optional
            nginx {org 'splent-io', package 'splent_feature_nginx'}
        mandatory
            session_type
                alternative
                    session_redis {org 'splent-io', package 'splent_feature_session_redis'}
                    session_filesystem {org 'splent-io', package 'splent_feature_session_filesystem'}

constraints
    public => theme
    theme => settings
    admin => auth
    profile => auth
    confirmemail => mail
    confirmemail => auth
    reset => mail
    reset => auth
    mailhog => mail
    session_redis => redis
```

**Features.** Each feature sits in a `mandatory`, `optional` or `alternative` group under the root. `session_type` is an abstract feature with no package, and its `alternative` group means a product picks exactly one session backend. The `{org, package}` attributes link the UVL name to the SPLENT package.

**Constraints.** Cross-tree constraints are dependencies between features. `profile => auth` means selecting `profile` requires `auth`. `product:validate` enforces them before derivation.

**Parameter nodes.** A node with a `param` attribute and no package stands for a value of a feature's parameter, `captcha_on_signup {param 'CAPTCHA_PROTECTED_FORMS', value 'signup'}`. `product:validate` selects it from the product's `[tool.splent.config]` before solving, so `captcha_on_signup => signup` holds a product that protects its sign-up to having one. Only the parameters a feature marks `uvl = true` get nodes, and a model with them needs splent_cli 1.40.0 or later. See [In the feature model](/foundations/feature-settings#in-the-feature-model).

---

## Who reads the UVL

| Consumer | Reads | Why |
|----------|-------|-----|
| `product:validate` | The whole model | Checks the selection, with the nodes the parameters select, against every constraint with [Flamapy](https://www.flamapy.org), then checks contracts in load order and the parameter nodes against the features' schemas |
| `feature:order` | The tree and the constraints | Shows the topological load order, dependencies first |
| `db:seed` | The tree and the constraints | Runs seeders in that order |
| `splent_framework` (`FeatureLoadOrderResolver`) | The tree and the constraints | Orders feature registration at runtime |

---

## Working with a model

**Fetching.** [`spl:fetch`](/cli/spl/fetch) downloads a published model into `.splent_cache/spls/` by the DOI that a product or the working copy records. It needs no account and no key, and runs detached, with no product selected. Commands that need a model fetch it themselves, so you rarely run it by hand.

```bash
splent spl:fetch <spl_name>
```

**Creating.** [`spl:create`](/cli/spl/create) scaffolds `splent_spl_<core>/`, and runs detached (`splent product:deselect` first if a product is selected). Edit the `.uvl`, then publish and pin it.

```bash
splent login
splent spl:publish <spl_name>
splent product:select <product>
splent spl:pin <spl_name>
```

`spl:publish` runs with or without a product selected. It goes through the marketplace, which holds the only UVLHub key, and writes the DOI it gets back into `metadata.toml`. `spl:pin` needs a selected product and records the DOI there. A model without a DOI works locally, but nobody without the working copy can resolve it.

**Changing constraints.** [`spl:add-constraints`](/cli/spl/add-constraints) writes to the model, not to a product, and runs detached. A new constraint reaches the products once the model is published and each product is pinned again.

**Validating.** Run [`product:validate`](/cli/product/validate) after adding or removing a feature. A product that fails cannot be derived.

```bash
splent product:validate
```

```
  ✅ Product is valid.
```

---

## UVL and pyproject.toml

`pyproject.toml` is the operational truth, what to install and run. The UVL is the formal truth, proof that the selection is valid for the line. A product needs both. A selection that breaks the model, a missing mandatory feature included, is refused at derivation.

---

## See also

- [`spl:fetch`](/cli/spl/fetch). Download a model from UVLHub by DOI
- [`spl:publish`](/cli/spl/publish). Publish a model through the marketplace
- [`spl:pin`](/cli/spl/pin). Record the DOI in a product
- [`spl:outdated`](/cli/spl/outdated). Report products on an older model
- [`product:validate`](/cli/product/validate). Validate the current feature selection
- [`product:auto-require`](/cli/product/auto-require). Add the features the constraints require and `pyproject.toml` lacks
- [`feature:order`](/cli/feature/order). Show the resolved load order
- [UVLHub](https://www.uvlhub.io/). Public registry for UVL models
