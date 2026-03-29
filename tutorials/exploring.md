---
layout: default
title: "2. Exploring your product"
parent: Tutorials
nav_order: 2
permalink: /tutorials/exploring
---

# Exploring your product
{: .no_toc }

Use {% include splent.html %}'s inspection tools to understand how features are composed, ordered, and validated.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Prerequisites

You completed [Tutorial 1](/tutorials/first-product) and have `my_first_app` created with auth, public, redis, and profile.

---

## Start the product

```bash
splent product:select my_first_app
splent product:up --dev
splent product:run --dev
```

---

## Feature status

```bash
splent feature:status
```

This shows every feature and its current lifecycle state:

```
Feature                   State       Mode
─────────────────────────────────────────────
splent_feature_auth       active      pinned
splent_feature_public     active      pinned
splent_feature_redis      active      pinned
splent_feature_profile    active      pinned
```

States progress through the lifecycle: **cached** (downloaded), **declared** (in pyproject.toml), **installed** (pip-installed and symlinked), **migrated** (database tables created), **active** (registered in Flask). The `feature:status` command shows you exactly where each feature stands.

---

## Feature load order

```bash
splent feature:order --short
```

Output:

```
1. auth
2. public
3. redis
4. profile
```

Load order matters because features can depend on each other's models, routes, and hooks. The order is resolved from UVL constraints: since `profile => auth`, profile always loads after auth. This guarantees that `User` model exists before `Profile` tries to reference it.

---

## Composition map (xray)

```bash
splent feature:xray
```

This prints the full composition map of your product: which features contribute routes, models, hooks, templates, migrations, and assets. It is the single best command for understanding what your product is made of.

Key sections in the output:

- **Routes** -- every URL endpoint and which feature provides it
- **Models** -- every SQLAlchemy model and its feature origin
- **Template hooks** -- layout extension points (sidebar items, navbar, scripts) and which features register into them
- **Migrations** -- the ordered list of Alembic migrations per feature

To verify the composition is clean (no broken hooks, missing templates, or orphaned routes):

```bash
splent feature:xray --validate
```

If everything is green, your product is correctly composed.

---

## SPL validation

```bash
splent product:validate
```

This checks your product's feature selection against the SPL constraints. It verifies that:

- All mandatory features are present
- All dependency constraints are satisfied (e.g., `profile => auth`)
- No conflicting features are selected

---

## SPL queries

To see all features available in the SPL:

```bash
splent spl:features sample_splent_spl
```

To understand why a specific feature has dependencies:

```bash
splent spl:deps profile sample_splent_spl
```

Output:

```
profile => auth
```

This tells you that `profile` requires `auth` -- the UVL constraint that forces auth to load first and ensures the `User` model is available when `Profile` defines its foreign key.

---

## Full diagnostic

```bash
splent doctor --fast
```

This runs a comprehensive health check: Docker status, database connectivity, feature integrity, symlink validity, migration state, and configuration consistency. Use it whenever something feels off.

---

## Where things live

Now that you have seen the tools, here is where the key files are:

| File | Purpose |
|------|---------|
| `my_first_app/pyproject.toml` | Feature declarations, SPL reference, product metadata |
| `splent_catalog/sample_splent_spl/sample_splent_spl.uvl` | The UVL feature model (constraints, hierarchy) |
| `my_first_app/splent.manifest.json` | Runtime source of truth for feature state |
| `.splent_cache/features/` | Read-only clones of pinned feature versions |
| `my_first_app/features/splent_io/` | Symlinks pointing to cached or editable features |

---

## What you learned

| Tool | Purpose |
|------|---------|
| `feature:status` | See lifecycle state of every feature |
| `feature:order` | See the UVL-resolved load order |
| `feature:xray` | Full composition map (routes, models, hooks, migrations) |
| `product:validate` | Check feature selection against SPL constraints |
| `spl:features` / `spl:deps` | Query the SPL catalog |
| `doctor` | Comprehensive health check |

---

## Next

[Tutorial 3: Create a feature](/tutorials/create-feature) -- build a note-taking feature from scratch.
