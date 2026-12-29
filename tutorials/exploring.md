---
layout: default
title: "2. Exploring your product"
parent: Tutorials
nav_order: 2
permalink: /tutorials/exploring
---

# Exploring your product
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

See which features your product has, in which order they load, what depends on what, and whether it is all valid.
{: .fs-5 .fw-300 }

---

## Prerequisites

You completed [Tutorial 1](/tutorials/first-product). `my_first_app` is selected and has auth, public, theme, settings, redis, session_redis and profile.

Tutorial 1 stopped the product. Start it again, inside the CLI container.

```bash
splent product:select my_first_app
splent product:derive --dev
```
{: .e2e-cli data-e2e="t2-start" data-timeout="1800"}

---

## Feature status

```bash
splent feature:status
```
{: .e2e-cli data-e2e="t2-status"}

```
  Feature status · my_first_app
  ──────────────────────────────────────────────────────────────────
  Feature                                         Mode      Progress   State
  ──────────────────────────────────────────────────────────────────────────────
  splent_io/splent_feature_auth@v1.19.4           pinned    ●─●─●─●   active
  splent_io/splent_feature_profile@v1.5.7         pinned    ●─●─●─●   active
  splent_io/splent_feature_public@v1.8.0          pinned    ●─●─○─●   active
  splent_io/splent_feature_redis@v1.5.7           pinned    ●─●─○─●   active
  splent_io/splent_feature_session_redis@v1.1.2   pinned    ●─●─○─●   active
  splent_io/splent_feature_settings@v0.4.3        pinned    ●─●─●─●   active
  splent_io/splent_feature_theme@v0.13.4          pinned    ●─●─○─●   active

  ──────────────────────────────────────────────────────────────────────────────
  Progress: declared → installed → migrated → active
  Modes:    pinned = versioned release   editable = local development

  Last updated: <timestamp>
```
{: .e2e-expect}

All seven features should be `active`.

| State | Means |
|-------|-------|
| **declared** | In `pyproject.toml` |
| **installed** | Installed with pip |
| **migrated** | Its tables are created. `○` here means the feature has no tables |
| **active** | Registered in Flask |

---

## Feature load order

```bash
splent feature:order --short
```
{: .e2e-cli data-e2e="t2-order"}

```
  Feature load order · my_first_app
  ──────────────────────────────────────────────
  #    Feature                            Requires
  ──────────────────────────────────────────────
  1    splent_feature_auth                -
  2    splent_feature_profile             splent_feature_auth
  3    splent_feature_redis               -
  4    splent_feature_session_redis       splent_feature_redis
  5    splent_feature_settings            -
  6    splent_feature_theme               splent_feature_settings
  7    splent_feature_public              splent_feature_theme

  UVL: sample_splent_spl.uvl
```
{: .e2e-expect}

The order comes from the constraints of the UVL model. `profile => auth` loads profile after auth, `session_redis => redis` loads the session backend after Redis, and `public => theme => settings` loads the public pages after the theme they use. Migrations run in the same order.

---

## Dependency impact

`feature:impact` shows what breaks if you remove a feature.

```bash
splent feature:impact auth
```
{: .e2e-cli data-e2e="t2-impact-auth"}

```
  feature:impact · auth
  Product: my_first_app
  UVL:     sample_splent_spl.uvl

  Depends on
    (none), this feature is independent

  Depended on by
    ← profile  (direct)

  Removing auth would break 1 feature(s).
```
{: .e2e-expect}

It counts only the features **in this product**. `admin`, `confirmemail` and `reset` also need `auth`, but this product does not have them. A dependency is *direct* (declared in the UVL) or *transitive* (through another feature).

Now try `profile`, which nothing depends on.

```bash
splent feature:impact profile
```
{: .e2e-cli data-e2e="t2-impact-profile"}

```
  feature:impact · profile
  Product: my_first_app
  UVL:     sample_splent_spl.uvl

  Depends on
    → auth  (direct)

  Depended on by
    (none), safe to remove

  Removing profile has no impact on other features.
```
{: .e2e-expect}

Run this before `feature:remove`.

---

## Composition map (xray)

```bash
splent feature:xray
```
{: .e2e-cli data-e2e="t2-xray"}

It shows which features fill which template hooks. First come the hooks of the product's `base_template.html`, then the hooks each feature shares with others, and last what refinement features override (none yet).

```
  Feature X-Ray · my_first_app

  my_first_app (product layout)
      template: base_template.html
          hook: layout.sidebar.top  ← splent_feature_public
          hook: layout.anonymous_sidebar  ← splent_feature_auth
          hook: layout.authenticated_sidebar  ← splent_feature_auth, splent_feature_settings, splent_feature_theme
          hook: layout.sidebar.authenticated.items  ← splent_feature_profile
          hook: layout.navbar.anonymous  ← splent_feature_auth
          hook: layout.navbar.authenticated  ← splent_feature_auth, splent_feature_profile
          hook: layout.footer  ← splent_feature_auth
          hook: layout.scripts  ← splent_feature_auth, splent_feature_profile
                1 unused: layout.head.css

  splent_feature_auth
          hook: layout.authenticated_sidebar  ← splent_feature_settings, splent_feature_theme
          hook: layout.navbar.authenticated  ← splent_feature_profile
          hook: layout.scripts  ← splent_feature_profile

  splent_feature_profile
          hook: layout.navbar.authenticated  ← splent_feature_auth
          hook: layout.scripts  ← splent_feature_auth

  splent_feature_settings
          hook: layout.authenticated_sidebar  ← splent_feature_auth, splent_feature_theme

  splent_feature_theme
          hook: layout.authenticated_sidebar  ← splent_feature_auth, splent_feature_settings
          hook: layout.footer  ← splent_feature_auth
          hook: layout.nav.end  ← splent_feature_auth
          hook: layout.scripts  ← splent_feature_auth, splent_feature_profile

  No active refinements for splent_feature_public, splent_feature_redis, splent_feature_session_redis

  No refinements declared.
```
{: .e2e-expect}

`--full` also lists every service, model, template and hook each feature declares as overridable. `--validate` checks the composition.

```bash
splent feature:xray --validate
```
{: .e2e-cli data-e2e="t2-xray-validate"}

It prints the same tree, then this.

```
  ── Validation ──

  ✅ All 8 checks passed.  (3 shared hook(s), 1 unused layout hook(s))
```
{: .e2e-expect}

The checks look for collisions of services, models, routes, blueprints, commands and signals, and for hook problems. Several features can fill the same hook, as auth and profile do with `layout.navbar.authenticated`.

---

## Infrastructure check

```bash
splent check:infra
```
{: .e2e-cli data-e2e="t2-infra"}

```
  Infrastructure check

  Ports
  [OK] No port conflicts (4 ports declared)
  [OK] No conflicts with running containers

  Services
  [OK] No service name collisions (7 services)
  [OK] No container name collisions (6 named containers)

  Isolation
  [OK] 1 feature stack(s) isolate per product

  Networks
  [OK] Network 'my_first_app_network' exists

  Build contexts
  [OK] my_first_app/my_first_app_web: Dockerfile found

  Images
  [OK] Every image is pinned by digest

  Health checks
  [OK] 3 service(s) with health checks

  Volumes
  [OK] No volume name conflicts (3 volumes)

  All 10 checks passed.
```
{: .e2e-expect}

It checks the product's Docker setup without starting anything. Run it when you add a feature that brings Docker services of its own.

---

## Product validation

```bash
splent product:validate
```
{: .e2e-cli data-e2e="t2-validate"}

```
  Validating my_first_app...

  1. Configuration  (UVL, splent product:validate --only config)
     ✅ Feature selection is satisfiable (9 features)

  2. Compatibility  (contracts, splent product:validate --only compat)
     ✅ No collisions detected
     ℹ️  4 informational note(s)

  3. Dependencies  (imports, splent product:validate --only deps)
     ✅ All imports respect UVL constraints (7 checks)

  4. Refinement  (refiners, splent product:validate --only refinement)
     ✅ No refiners in this product

  5. Menus  (layout keys, splent product:validate --only menus)
     ✅ [tool.splent.layout.menu] names no keys

  6. Parameters  ([tool.splent.config], splent product:validate --only params)
     ✅ The product sets none of the keys its features declare a schema for

  7. Frontend  (bundles, splent product:validate --only frontend)
     ...

  8. Security  (SQL and XSS sinks, splent product:validate --only security)
     ✅ No SQL or XSS sink in the features' code and templates (7 features)

  9. Templates  (the product's own, splent product:validate --only templates)
     ...

  ✅ Product is valid.
```
{: .e2e-expect}

Each check can run alone with `--only`, as its label shows.

| Check | Looks at |
|-------|----------|
| **Configuration** | The selection satisfies the SPL. The 9 features include the SPL root and the `session_type` group |
| **Compatibility** | No two contracts claim the same route, model or service |
| **Dependencies** | Every import from one feature into another is backed by a UVL constraint |
| **Refinement** | No two features that modify another one collide. [Tutorial 6](/tutorials/refinement) adds the first |
| **Menus** | Every menu entry in `[tool.splent.layout.menu]` exists. A problem is only a warning, unless you pass `--strict` |
| **Parameters** | Every key in `[tool.splent.config]` belongs to a feature and fits its schema |
| **Frontend** | The JavaScript and CSS bundles match what the features declare. Warnings here do not make the product invalid |
| **Security** | No feature builds SQL from a variable string or renders HTML without escaping it |

---

## SPL queries

These commands read the SPL's model. They need **detached mode**, so deselect the product first.

```bash
splent product:deselect
```
{: .e2e-cli data-e2e="t2-deselect"}

List all features defined in the SPL.

```bash
splent spl:features sample_splent_spl
```
{: .e2e-cli data-e2e="t2-spl-features"}

```
SPL features
SPL      : sample_splent_spl
UVL      : /workspace/.splent_cache/spls/sample_splent_spl@v4/sample_splent_spl.uvl
Features : 17

- admin
- auth
- confirmemail
- mail
- mailhog
- nginx
- phpmyadmin
- profile
- public
- redis
- reset
- sample_splent_spl  (root)
- session_filesystem
- session_redis
- session_type
- settings
- theme
```
{: .e2e-expect}

`(root)` is the SPL itself and `session_type` is the group of session backends. Neither is a feature you install.

Check what a feature depends on.

```bash
splent spl:deps profile sample_splent_spl
```
{: .e2e-cli data-e2e="t2-spl-deps"}

```
SPL deps
SPL      : sample_splent_spl
UVL      : /workspace/.splent_cache/spls/sample_splent_spl@v4/sample_splent_spl.uvl
Features : 17

Dependencies of 'profile' (features it requires):
- auth
```
{: .e2e-expect}

See which features depend on it, with `--reverse`.

```bash
splent spl:deps auth sample_splent_spl --reverse
```
{: .e2e-cli data-e2e="t2-spl-reverse"}

```
SPL deps
SPL      : sample_splent_spl
UVL      : /workspace/.splent_cache/spls/sample_splent_spl@v4/sample_splent_spl.uvl
Features : 17

Reverse dependencies of 'auth' (features that require it):
- admin
- confirmemail
- profile
- reset
```
{: .e2e-expect}

`splent spl:info sample_splent_spl` tells you where the model is read from, its DOI and version on UVLHub, and which products pin it.

Select the product again.

```bash
splent product:select my_first_app
```
{: .e2e-cli data-e2e="t2-reselect"}

---

## Full diagnostic

```bash
splent doctor --fast
```
{: .e2e-cli data-e2e="t2-doctor"}

It runs every health check and ends with a summary. Run it whenever something looks wrong.

| Group | Runs |
|-------|------|
| **Environment** | `check:env`, `check:pyproject`, `check:docker`, `check:infra` |
| **Product** | `check:product`, `check:features`, `feature:status` |
| **Services** | `product:containers` and `db:status` |
| **Credentials** | `check:forge` and `check:pypi` |

`--fast` skips the database and credential checks. The two warnings of `check:env` about forge and PyPI tokens are expected. You need them only to publish a feature.

---

## Where things live

| File | Purpose |
|------|---------|
| `my_first_app/pyproject.toml` | Feature declarations, SPL reference and its DOI, layout hooks |
| `.splent_cache/spls/` | UVL models downloaded on demand from UVLHub by DOI |
| `splent_spl_sample_splent/` | Your working copy of `sample_splent_spl`, which wins over the cache. [Tutorial 3, Step 7](/tutorials/create-feature#step-7-integrate-into-the-spl) creates it, with `spl:add-feature` |
| `my_first_app/splent.manifest.json` | Lifecycle state of every feature |
| `.splent_cache/features/` | Read-only clones of pinned feature versions |
| `my_first_app/features/splent_io/` | Symlinks to cached or editable features |
| `my_first_app/docker/` | Docker Compose files, Dockerfiles, .env files |

---

## Next

Continue with Tutorial 3, [Create a feature](/tutorials/create-feature), to build a note-taking feature from scratch.
