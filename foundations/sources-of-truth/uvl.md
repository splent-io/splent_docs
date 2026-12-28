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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

The UVL (Universal Variability Language) file is the model of an SPL. It says which features exist, which are mandatory or optional, and which combinations are valid. It has no version numbers. Your product pins it by DOI.

```uvl
features
    my_spl
        mandatory
            notes {org 'splent-io', package 'splent_feature_notes'}
        optional
            reports {org 'splent-io', package 'splent_feature_reports'}

constraints
    reports => notes
```

## Writing a model
{: #format }

A fuller model of the invented line `my_spl` looks like this.

```uvl
features
    my_spl
        mandatory
            notes {org 'splent-io', package 'splent_feature_notes'}
        optional
            notes_tags {org 'splent-io', package 'splent_feature_notes_tags'}
        optional
            reports {org 'splent-io', package 'splent_feature_reports'}
        optional
            cache {org 'splent-io', package 'splent_feature_cache'}
        mandatory
            session_type
                alternative
                    sessions_in_cache {org 'splent-io', package 'splent_feature_sessions_in_cache'}
                    sessions_on_disk {org 'splent-io', package 'splent_feature_sessions_on_disk'}

constraints
    notes_tags => notes
    reports => notes
    sessions_in_cache => cache
```

Each feature sits in a `mandatory`, `optional` or `alternative` group, and `{org, package}` links it to its SPLENT package. `session_type` has no package. Its `alternative` group means a product picks exactly one session backend.

The constraints are dependencies across the tree. `reports => notes` means selecting `reports` requires `notes`.

A node with a `param` attribute and no package stands for a value of a feature's parameter, such as `sells_subscriptions {param 'SHOP_SELLS', value 'subscriptions'}`. See [Letting a value select features](/foundations/feature-settings#in-the-feature-model).

---

## Pinning the model in your product
{: #the-pin-in-the-product }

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

[`spl:pin`](/cli/spl/pin) writes this block. `doi` pins the exact bytes, and `concept_doi` identifies the line across versions, so [`spl:outdated`](/cli/spl/outdated) can find a newer model. [Pinning the SPL model](/foundations/sources-of-truth/pyproject#the-spl-model-pin) lists every key. Several products can follow one SPL, each pinning its own version.

---

## Where the model is found
{: #location }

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
</figure>

```
<workspace>/
├── splent_spl_<core>/                  <- 1. the working copy, yours
│   ├── metadata.toml                   <-    name, description, DOI
│   └── <spl_name>.uvl
├── .splent_cache/spls/                 <- 2. the cache
│   └── <spl_name>@<version>/
└── <product>/pyproject.toml            <- spl + DOI
```

The first place that has the model wins.

1. The working copy, `splent_spl_<name without _spl>/` or `splent_spl_<name>/`. A fetch never overwrites it.
2. The cache, keyed on the pin's `version`, or on the DOI when there is none. A cached copy recording another DOI is skipped.
3. UVLHub, asked by DOI. What comes down is cached, so later runs work offline.

The running app never downloads. It looks in the working copy, the cache, and `<product>/uvl/<file>` when you set `[tool.splent.uvl].file`. With no model on disk it still starts, and loads features in `pyproject.toml` order.

{: .note }
> An SPL name must be a single directory name, without a path separator, `..`, a leading `.` or a control character.

---

## Working with a model

### Fetching it
{: #fetching }

```bash
splent spl:fetch <spl_name>
```

[`spl:fetch`](/cli/spl/fetch) downloads a published model into the cache, with no account and no product selected. Commands that need a model fetch it themselves, so you rarely run it.

### Creating and publishing one
{: #creating }

[`spl:create`](/cli/spl/create) scaffolds `splent_spl_<core>/` with no product selected. Edit the `.uvl`, then publish it and pin it.

```bash
splent login
splent spl:publish <spl_name>
splent product:select <product>
splent spl:pin <spl_name>
```

[`spl:publish`](/cli/spl/publish) goes through the marketplace and writes the DOI it gets back into `metadata.toml`. `spl:pin` records it in the selected product. A model without a DOI works locally, but nobody without your working copy can resolve it.

### Changing constraints
{: #changing-constraints }

[`spl:add-constraints`](/cli/spl/add-constraints) writes to the model, with no product selected. A new constraint reaches your products once the model is published and each product is pinned again.

### Validating a product
{: #validating }

```bash
splent product:validate
```

```
  ✅ Product is valid.
```

Run [`product:validate`](/cli/product/validate) after adding or removing a feature. It checks the selection against every constraint with [Flamapy](https://www.flamapy.org). A product that fails cannot be derived. [`product:missing --add`](/cli/product/missing#add) adds the features the constraints require.

---

## Who reads the model

| Reader | Why |
|--------|-----|
| `product:validate` | Checks the selection against the constraints |
| [`feature:order`](/cli/feature/order) | Shows the load order, dependencies first |
| `db:seed` | Runs seeders in that order |
| The framework (`FeatureLoadOrderResolver`) | Orders feature registration at runtime |

[UVLHub](https://www.uvlhub.io/) is the public registry of UVL models.
