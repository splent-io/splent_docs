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

The UVL (Universal Variability Language) file is the formal model of a product's variability. It defines which features exist, whether they are mandatory or optional, and what constraints govern their combination.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## What it governs

`pyproject.toml` declares **which features a product uses and at which version**. The UVL declares **which combinations are valid** — structure, optionality, and cross-tree constraints.

Together they answer two different questions:

| Question | Answered by |
|----------|-------------|
| What features does this product include? | `pyproject.toml` |
| Is this combination of features valid? | UVL |

The UVL does not contain version numbers. Versions are managed exclusively in `pyproject.toml` via `feature:attach`.

---

## Location

```
<workspace>/
└── <product_name>/
    ├── pyproject.toml
    ├── splent.manifest.json
    └── uvl/
        └── <product_name>.uvl    <- here
```

The `[tool.splent.uvl]` section in `pyproject.toml` points to this file:

```toml
[tool.splent.uvl]
mirror = "uvlhub.io"
doi    = "10.5281/zenodo.19219696"
file   = "sample_splent_app.uvl"
```

---

## Format

UVL is a domain-specific language for variability modelling. A typical SPLENT product model looks like this:

```uvl
features
    sample_splent_app
        mandatory
            auth {org 'splent-io', package 'splent_feature_auth'}
        mandatory
            public {org 'splent-io', package 'splent_feature_public'}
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

constraints
    profile => auth
    confirmemail => mail
    reset => mail
```

### Features block

Each feature is declared as `mandatory` or `optional` under the product root. The `{org, package}` attributes link the UVL name to its SPLENT package identity.

### Constraints block

Cross-tree constraints express dependencies between features:

- `profile => auth` — selecting `profile` requires `auth`
- `confirmemail => mail` — selecting `confirmemail` requires `mail`

These constraints are enforced by `uvl:check` before derivation.

---

## Who reads the UVL

| Consumer | What it reads | Why |
|----------|--------------|-----|
| `uvl:check` | Full model + constraints | Validates that the product's feature selection satisfies all constraints (uses [Flamapy](https://www.flamapy.org)) |
| `feature:order` | Feature tree + constraints | Resolves the topological load order (dependencies load first) |
| `db:seed` | Feature tree + constraints | Runs seeders in topological order |
| `splent_framework` (FeatureLoadOrderResolver) | Feature tree + constraints | Determines runtime feature registration order |
| `feature:diff --all` | Indirectly (via load order) | Checks inter-feature contract conflicts in dependency order |

---

## Lifecycle of the UVL

### Fetching from UVLHub

If the product's UVL is already published on [UVLHub](https://www.uvlhub.io/), fetch it:

```bash
splent uvl:fetch
```

This downloads the canonical model into `uvl/` using the DOI declared in `pyproject.toml`.

### Creating from scratch

For new products, `product:create` generates a blank scaffold at `uvl/<product>.uvl`. Edit it manually, then publish to UVLHub and add the DOI to `pyproject.toml`.

### Validating

Run `uvl:check` every time you add or remove a feature:

```bash
splent uvl:check
```

```
OK: configuration is satisfiable.
```

If the check fails, the product cannot be derived.

---

## UVL vs pyproject.toml

A common question: why two files?

- **pyproject.toml** is the operational truth — it tells the system exactly what to install and run.
- **The UVL** is the formal truth — it proves that the chosen configuration is valid according to the product line model.

Both are required. A product with a valid `pyproject.toml` but an invalid UVL configuration will be rejected at derivation time. A product with a valid UVL but missing feature entries in `pyproject.toml` will fail at sync time.

---

## See also

- [`uvl:fetch`](/cli/uvl/fetch) — download the canonical UVL from UVLHub
- [`uvl:check`](/cli/uvl/check) — validate the current feature selection
- [`uvl:sync`](/cli/uvl/sync) — synchronise the local UVL with the published version
- [`feature:order`](/cli/feature/order) — display the resolved load order
- [UVLHub](https://www.uvlhub.io/) — public registry for UVL models
