---
layout: default
title: check:product
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/product
nav_order: 9
---

# check:product
{: .no_toc }

Validate the active product's feature integration: environment variables, symlinks, configuration, blueprint registration, and contracts.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Usage

```
splent check:product
```

---

## What it checks

| Check | Description |
|-------|-------------|
| **Env vars from contracts** | Validates that every environment variable declared in feature contracts exists in the product's `docker/.env` file. |
| **Symlink resolution** | Verifies that all feature symlinks in `{product}/features/` resolve to valid targets (workspace root for editable, `.splent_cache/` for pinned). |
| **Config overwrites** | Detects when multiple features declare overlapping configuration keys, which could cause silent overwrites at runtime. |
| **Blueprint registration** | Checks that every declared feature has its blueprints registered in the Flask application factory. |
| **Stale contracts** | Detects contracts that are out of date with the feature's current `contract.toml`. Offers an interactive prompt to refresh them. |

---

## Example output

```
  check:product — sample_splent_app
  ─────────────────────────────────────────────────────────────────────────────

  Env vars
    [PASS] splent_feature_auth: FLASK_SECRET_KEY found in docker/.env
    [PASS] splent_feature_auth: AUTH_TOKEN_EXPIRY found in docker/.env
    [FAIL] splent_feature_mail: MAIL_SERVER not found in docker/.env
    [FAIL] splent_feature_mail: MAIL_PORT not found in docker/.env

  Symlinks
    [PASS] splent_feature_auth@v1.2.7 → .splent_cache/features/splent_io/splent_feature_auth@v1.2.7
    [PASS] splent_feature_profile → /workspace/splent_feature_profile
    [FAIL] splent_feature_redis@v1.2.7 → (broken symlink)

  Config overwrites
    [WARN] Key "SESSION_TYPE" declared by both splent_feature_auth and splent_feature_redis

  Blueprint registration
    [PASS] All 7 features have registered blueprints

  Contracts
    [STALE] splent_feature_auth: contract.toml modified since last sync
            Refresh now? [y/N]:

  ─────────────────────────────────────────────────────────────────────────────
  Result: 3 failures, 1 warning, 1 stale contract
```

---

## Requirements

- A product must be selected (`splent product:select`).
- `SPLENT_APP` must be set.

## See also

- [feature:status --integrity](/cli/feature/status) -- verify manifest state against the system
- [product:validate](/cli/product/validate) -- validate product configuration against the SPL model
- [check:features](/cli/check/features) -- check feature-level health
