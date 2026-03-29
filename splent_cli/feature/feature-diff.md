---
layout: default
title: feature:diff
parent: Working with features
grand_parent: SPLENT CLI
permalink: /cli/feature/diff
nav_order: 26
---

# feature:diff
{: .no_toc }

Compare the contracts of two features and report potential conflicts before they reach production.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent feature:diff [<feature_ref_a> <feature_ref_b>] [--all] [--min-severity <level>] [--json]
```

---

## Examples

Two-feature comparison:

```
splent feature:diff splent_feature_auth splent_feature_profile
splent feature:diff splent_feature_auth@v1.2.7 splent_feature_profile@v1.2.7
splent feature:diff splent_feature_auth splent_feature_profile --min-severity error
```

Full product compatibility check:

```
splent feature:diff --all
splent feature:diff --all --min-severity warning
splent feature:diff --all --json
```

---

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `--all` | — | Check **all features** declared in the active product against each other. |
| `--min-severity` | `info` | Minimum severity to display: `error`, `warning`, or `info`. |
| `--json` | — | Output findings as a JSON array. |

---

## Severity levels

| Icon | Severity | Meaning |
|------|----------|---------|
| 🚨 | `error` | Will break Flask at startup — must fix before deploying both features together. |
| ⚠️ | `warning` | May cause unexpected behaviour — investigate before proceeding. |
| ℹ️ | `info` | Informational — shared resources or dependencies worth being aware of. |

---

## Two modes

### Pair mode

Compares exactly two features. Useful when you want to check a new feature against a specific existing one before adding it to a product.

```
splent feature:diff splent_feature_auth splent_feature_profile
```

### All-product mode (`--all`)

Reads every feature declared in the active product's `pyproject.toml`, loads their contracts, and checks **all N×(N-1)/2 pairs** at once using inverted indexes — much faster than running pair comparisons manually.

```
splent feature:diff --all
```

Example output for a product with 7 features (21 pairs):

```
  Compatibility check — sample_splent_app  (7 features, 21 pairs)
  ──────────────────────────────────────────────────────────────────────────

  ✅ No errors detected.
  ✅ No warnings detected.

  ℹ️  INFO    [hooks]
              Hook slot 'layout.authenticated_sidebar' has 2 registered callbacks.
              Both will run — verify the combined output in your layouts.
              Features: splent_feature_auth@v1.2.7, splent_feature_profile@v1.2.7

  ──────────────────────────────────────────────────────────────────────────
  2 info
```

---

## What is checked

### 🚨 Route conflicts

Both features register the same HTTP path:

```
🚨 ERROR   [routes]
           Both features register route '/login'. Flask will raise an
           AssertionError at startup.
```

Flask does not allow two blueprints to register the same URL path. If two features in the same product share a route, the second registration causes a fatal error at startup.

### 🚨 Blueprint name conflicts

Both features define a Blueprint with the same name:

```
🚨 ERROR   [blueprints]
           Both features declare a Blueprint named 'auth_bp'. The second
           registration will be silently ignored or may raise a conflict.
```

Blueprint names must be unique across the entire Flask application.

### ⚠️ Model name conflicts

Both features define a model class with the same name:

```
⚠️  WARNING [models]
           Both features define a model class named 'User'. If they share a
           table name (__tablename__) this will break migrations.
```

Model class name collisions can cause import confusion and migration conflicts if the two classes map to the same database table.

### ⚠️ Service name conflicts

Both features define a service class with the same name:

```
⚠️  WARNING [services]
           Both features define a service class named 'MailService'. This may
           cause import ambiguity if used from other features.
```

### ⚠️ Missing dependencies (`--all` only)

A feature declares a dependency on another feature that is not in the product:

```
⚠️  WARNING [requires]
           splent_feature_profile@v1.2.7 requires 'splent_feature_auth'
           but it is not declared in pyproject.toml.
```

This catches cases where a feature was removed from the product but others still depend on it.

### ℹ️ Shared hook slots

Both features register callbacks for the same template hook slot:

```
ℹ️  INFO    [hooks]
           Both features register callbacks for hook slot 'layout.sidebar'.
           Both callbacks will run — verify the combined output in your layouts.
```

In SPLENT, hooks are additive by design: all callbacks registered for a slot are called in load order. This is not a bug, but it is worth verifying that the combined output renders correctly.

### ℹ️ Cross-dependencies

One feature declares the other as a dependency:

```
ℹ️  INFO    [requires]
           splent_feature_profile declares a dependency on splent_feature_auth.
```

### ℹ️ Shared environment variables

Both features require the same env var:

```
ℹ️  INFO    [env_vars]
           Both features require env var 'SECRET_KEY'. Only one .env entry
           is needed, but both features will consume it.
```

---

## Example output

```
  Contract diff — splent_feature_auth  vs  splent_feature_profile
  ──────────────────────────────────────────────────────────────────────
  splent_feature_auth:    Authentication feature
  splent_feature_profile: User profile feature

  ℹ️  INFO    [hooks]
              Both features register callbacks for hook slot 'layout.authenticated_sidebar'.
              Both callbacks will run — verify the combined output in your layouts.

  ℹ️  INFO    [requires]
              splent_feature_profile declares a dependency on splent_feature_auth.

  ────────────────────────────────────────────────────────────────────────
  2 info
```

---

## Requirements

- Both features must exist in `.splent_cache`.
- Their `pyproject.toml` must contain a `[tool.splent.contract]` section.
- Run `splent feature:release` on each feature to ensure contracts are up to date.

---

## See also

- [`feature:release`](/cli/feature/release) — auto-infers and writes the feature contract
- [`feature:hooks`](/cli/feature/hooks) — list hooks for a single feature
- [Feature contract](/foundations/sources-of-truth/pyproject#in-a-feature) — contract format reference
- [`product:validate`](/cli/product/validate) — validates the full product configuration against UVL constraints
