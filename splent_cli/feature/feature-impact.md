---
layout: default
title: feature:impact
parent: Feature Discovery
grand_parent: SPLENT CLI
permalink: /cli/feature/impact
nav_order: 8
---

# feature:impact
{: .no_toc }

Show the full dependency impact of adding or removing a feature.
{: .fs-4 .fw-300 }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```bash
splent feature:impact <feature>
```

Accepts a short name (`auth`) or full package name (`splent_feature_auth`).

---

## What it shows

The command reads the product's UVL constraints and builds a bidirectional dependency graph. Only features declared in the product take part.

The UVL is the product's SPL model (`[tool.splent].spl`), found offline, in the working copy `splent_spl_<name>/` first, then in the cache `.splent_cache/spls/<name>@<version>/`. A product that still uses the legacy `[tool.splent.uvl].file` reads `<product>/uvl/<file>`. With no model on disk the command stops with `No UVL file found — cannot compute impact.`; run [`spl:fetch`](/cli/spl/fetch) first.

1. **Depends on**. Features this one requires to work (direct and transitive)
2. **Depended on by**. Features that would break if this one were removed (direct and transitive)
3. **Summary**. Safe to remove, or how many features would be affected

---

## Examples

### A core feature with many dependents

```bash
splent feature:impact auth
```

```
  feature:impact — auth
  Product: my_first_app
  UVL:     sample_splent_spl.uvl

  Depends on
    (none) — this feature is independent

  Depended on by
    ← confirmemail  (direct)
    ← notes  (direct)
      ← notes_tags  (transitive)
    ← profile  (direct)
    ← reset  (direct)

  Removing auth would break 5 feature(s).
```

Auth has no dependencies of its own, but five features depend on it. Removing it would cascade.

### A leaf feature safe to remove

```bash
splent feature:impact profile
```

```
  feature:impact — profile
  Product: my_first_app
  UVL:     sample_splent_spl.uvl

  Depends on
    → auth  (direct)

  Depended on by
    (none) — safe to remove

  Removing profile has no impact on other features.
```

Profile depends on auth but nothing depends on profile.

### A feature with transitive dependencies

```bash
splent feature:impact notes_tags
```

```
  feature:impact — notes_tags
  Product: my_first_app
  UVL:     sample_splent_spl.uvl

  Depends on
      → auth  (transitive)
    → notes  (direct)

  Depended on by
    (none) — safe to remove

  Removing notes_tags has no impact on other features.
```

`notes_tags` directly depends on `notes`, which in turn depends on `auth` (transitive).

---

## Direct vs transitive

- **Direct**. The dependency is declared explicitly in the UVL constraints (e.g., `admin => auth`)
- **Transitive**. The dependency is inherited through the graph (e.g., `notes_tags => notes => auth` makes auth a transitive dependency of notes_tags)

---

## Environment-aware

The command reads `SPLENT_ENV` and includes features from `features_dev` or `features_prod` accordingly. A feature declared only in `features_dev` will appear in the graph when `SPLENT_ENV=dev`. The long forms `development` and `production` work too.

When `SPLENT_ENV` is unset, only `[tool.splent].features` is read, as at runtime. Naming a feature declared only in `features_dev` or `features_prod` then prints `'<feature>' is not declared in this product.` and exits 1, and such features are left out of the graph. Set `SPLENT_ENV` (the product's `.env` normally does) to include it. This differs from `feature:xray` and `feature:install`, which assume `dev` when the variable is unset.

---

## When to use it

- **Before removing a feature**. Check if anything depends on it
- **Before adding a feature**. See what it will pull in as dependencies
- **During product planning**. Understand the dependency structure of your configuration
- **During SPL design**. Identify core features (many dependents) vs leaf features (safe to swap)
