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

The UVL (Universal Variability Language) file is the formal model of an SPL's variability. It defines which features exist, whether they are mandatory or optional, and what constraints govern their combination. The UVL is not stored inside a product. It lives in its own repository while it is being authored, and is resolved from a DOI everywhere else.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## What it governs

`pyproject.toml` declares **which features a product uses and at which version**. The UVL declares **which combinations are valid** (structure, optionality, and cross-tree constraints).

Together they answer two different questions.

| Question | Answered by |
|----------|-------------|
| What features does this product include? | `pyproject.toml` |
| Is this combination of features valid? | UVL |

The UVL does not contain version numbers. Versions are managed exclusively in `pyproject.toml` via `feature:attach`.

---

## Location

Three places hold a model, tried in this order.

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

Third is UVLHub itself, by DOI. Whatever comes down is written into the
cache, so the next resolution and every one after it works offline. The
working copy is never overwritten by a fetch.

The cache leaf is keyed on the pin's `version` when it records one, as a
filesystem-safe slug so `v4` stays `v4`, and on the DOI slug otherwise. A
cached copy whose `metadata.toml` records a different DOI from the pin, or
does not parse, is skipped, so a product never derives from another
product's version of the same SPL. When a fetch finds its version directory
holding another DOI's model, it caches the pin under `<name>@<DOI slug>/`
instead, so neither copy overwrites the other.

An SPL name that is not a single directory name is refused. That covers a
path separator, `..`, a leading `.` or a control character. Nothing is ever
written outside `.splent_cache/spls/`. The refusal reads like this.

```
'<name>' is not a valid SPL name: it must be a single directory name, with no path separators, no '..' and no control characters.
```

When the name contains a control character, it is shown in Python repr
form, for example `'demo\x00spl'`. A directory under `.splent_cache/spls/`
whose name cannot be an SPL, such as `.trash`, is ignored.

The running application (`splent_framework`, which never downloads
anything) looks in the same places on disk, in the same order, through
`splent_framework.utils.uvl_resolver`.

1. The working copy, `splent_spl_<name without _spl>/` (or the literal
   `splent_spl_<name>/`).
2. The cache, `.splent_cache/spls/<name>@<version>/`, then
   `<name>@<DOI slug>/`, then `<name>/`, and, when no version is pinned,
   any other cached `<name>@*` copy.
3. **(Legacy)** `[tool.splent.uvl].file`, read from `<product>/uvl/<file>`.

If none is on disk the runtime does not fail. Features are loaded in
`pyproject.toml` order, which a pinned product already ships correct.

Products reference an SPL by name **and** by DOI in `pyproject.toml`,
because a name on its own cannot be turned into a download.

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

`doi` pins the exact bytes, the way `org/repo@version` pins a feature.
`concept_doi` identifies the line across versions, which is what
[`spl:outdated`](/cli/spl/outdated) uses to say a newer model exists.
`file` is the model's filename on UVLHub. Without it the CLI asks for
`<spl_name>.uvl`. [`spl:pin`](/cli/spl/pin) writes the key whenever the pin
it records carries one, which is why it appears here even though it matches
the default. Up to v3 the sample line published its model as
`sample_splent_app.uvl`, so a product pinned to one of those versions needs
the key. The block is written by `spl:pin`, and by
[`spl:publish`](/cli/spl/publish) into the working copy's
`metadata.toml`.

With the DOI travelling inside the product, deriving needs the product's
own repository and UVLHub. It needs no marketplace and no other
repository in the workspace.

Multiple products can derive from the same SPL, each pinning its own
version. Constraints are properties of the feature model (the SPL), not of
individual products.

{: .note }
**Legacy support**. Products that still use `[tool.splent.uvl]` in their `pyproject.toml` (with the UVL file in `<product>/uvl/`) continue to work. The named SPL (`[tool.splent].spl`) is resolved first, and the legacy per-product location is only used when it is absent or cannot be found.

---

## Format

UVL is a domain-specific language for variability modelling. The sample product line every tutorial derives from (`sample_splent_spl`, v4 on UVLHub) looks like this.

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

### Features block

Each feature is declared under a `mandatory`, `optional` or `alternative` group below the product root. `session_type` is an abstract feature with no package of its own, and its `alternative` group means a product picks exactly one session backend. The `{org, package}` attributes link the UVL name to its SPLENT package identity.

### Constraints block

Cross-tree constraints express dependencies between features.

- `profile => auth` means selecting `profile` requires `auth`
- `public => theme` and `theme => settings` mean the public pages need the site shell, which needs the settings store
- `session_redis => redis` means the Redis session backend requires `redis`

These constraints are enforced by `product:validate` before derivation.

---

## Who reads the UVL

| Consumer | What it reads | Why |
|----------|--------------|-----|
| `product:validate` | Full model + constraints | Validates that the product's feature selection satisfies all constraints (uses [Flamapy](https://www.flamapy.org)) |
| `feature:order` | Feature tree + constraints | Resolves the topological load order (dependencies load first) |
| `db:seed` | Feature tree + constraints | Runs seeders in topological order |
| `splent_framework` (FeatureLoadOrderResolver) | Feature tree + constraints | Determines runtime feature registration order |
| `product:validate` | Indirectly (via load order) | Checks inter-feature contract conflicts in dependency order |

---

## Lifecycle of the UVL

### Fetching

If the SPL's model is already published on [UVLHub](https://www.uvlhub.io/), fetch it.

```bash
splent spl:fetch <spl_name>
```

This downloads the canonical model into `.splent_cache/spls/` using the DOI recorded by whatever knows it, usually the product's own `pyproject.toml`. It needs **no account and no key**. It runs only in detached mode, with no product selected. Most of the time you never run it by hand, because the commands that need a model resolve and download it themselves.

### Creating from scratch

For new SPLs, use `spl:create <name>` to scaffold `splent_spl_<core>/`. It runs only in detached mode, with no product selected (`splent product:deselect` first if one is). Edit the `.uvl` file, then publish it.

```bash
splent login
splent spl:publish <spl_name>
splent product:select <product>
splent spl:pin <spl_name>
```

[`spl:publish`](/cli/spl/publish) runs detached like `spl:create`. It goes through the marketplace, which holds the only UVLHub key, and writes the DOI it reports back into `metadata.toml`. [`spl:pin`](/cli/spl/pin) needs a selected product, hence the `product:select` in between, and records the DOI in that product. A model with no DOI yet works fine locally, it simply cannot be resolved by anyone who does not have the working copy.

### Fixing constraints

`spl:add-constraints` writes to the model, not to the product, and runs detached like `spl:create`. Constraints are properties of the SPL's feature model. They are shared across all products that derive from it, and they only reach those products once the model is published and each one is re-pinned.

### Validating

Run `product:validate` every time you add or remove a feature.

```bash
splent product:validate
```

It checks the configuration against the model with Flamapy, then contract
compatibility and imports, and ends with

```
  ✅ Product is valid.
```

If the check fails, the product cannot be derived.

---

## UVL vs pyproject.toml

A common question is why there are two files.

- **pyproject.toml** is the operational truth. It tells the system exactly what to install and run.
- **The UVL** is the formal truth. It proves that the chosen configuration is valid according to the product line model.

Both are required. A product with a valid `pyproject.toml` but an invalid UVL configuration will be rejected at derivation time. A product with a valid UVL but missing feature entries in `pyproject.toml` will fail at sync time.

---

## See also

- [`spl:fetch`](/cli/spl/fetch). Download a model from UVLHub by DOI
- [`spl:publish`](/cli/spl/publish). Publish a model through the marketplace
- [`spl:pin`](/cli/spl/pin). Record the DOI in a product
- [`spl:outdated`](/cli/spl/outdated). Report products on an older model
- [`product:validate`](/cli/product/validate). Validate the current feature selection
- [`product:auto-require`](/cli/product/auto-require). Add the features the UVL constraints require but `pyproject.toml` is missing
- [`feature:order`](/cli/feature/order). Display the resolved load order
- [UVLHub](https://www.uvlhub.io/). Public registry for UVL models
