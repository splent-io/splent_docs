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

You completed [Tutorial 1](/tutorials/first-product). `my_first_app` is selected and has auth, public, theme, settings, redis, session_redis and profile.

Tutorial 1 stopped the product. Start it again, which is much faster now that the images are built and the features cached.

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

Every feature and its lifecycle state.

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

The lifecycle runs **declared** (in `pyproject.toml`) → **installed** (pip-installed) → **migrated** (tables created) → **active** (registered in Flask). All seven features are `active` because `product:derive` ran the whole pipeline. `public`, `redis`, `session_redis` and `theme` show `○` for the migrated step because they have no tables.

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

Features depend on each other's models, templates and hooks, so the order comes from the constraints of the UVL model. `profile => auth` loads profile after auth, `session_redis => redis` loads the session backend after Redis, and `public => theme => settings` loads the public pages after the site shell they are drawn in. Migrations run in the same order, so a feature's tables are created after the tables they reference.

---

## Dependency impact

`feature:impact` answers what happens if you remove a feature.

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

It reads the UVL constraints, but only for the features **in this product**. **Depends on** is what the feature needs, and **Depended on by** is what would break without it. Only `profile` depends on `auth` here. `admin`, `confirmemail` and `reset` also require `auth`, but they are not in this product. Each dependency is *direct* (declared in the UVL) or *transitive* (through another feature).

Try it with a leaf feature.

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

Nothing depends on profile, so it can be removed safely. Run this before `feature:remove`, or when you plan a new product.

---

## Composition map (xray)

```bash
splent feature:xray
```
{: .e2e-cli data-e2e="t2-xray"}

It prints the composition of your product. **Product layout** lists which hooks of `base_template.html` are filled and by which features, **Features** lists the hooks each feature shares with others, and **Refinements** lists what refinement features override (none yet).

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

It prints the same tree, then a summary.

```
  ── Validation ──

  ✅ All 8 checks passed.  (3 shared hook(s), 1 unused layout hook(s))
```
{: .e2e-expect}

The eight checks cover service, model, route, blueprint, command and signal collisions, hook sharing and layout coverage. Shared hooks such as `layout.navbar.authenticated`, filled by both auth and profile, are fine, since hooks add up.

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
  [OK] No service name collisions (6 services)
  [OK] No container name collisions (5 named containers)

  Isolation
  [OK] 1 feature stack(s) isolate per product

  Networks
  [OK] Network 'my_first_app_network' exists

  Build contexts
  [OK] my_first_app/my_first_app_web: Dockerfile found

  Images
  [OK] Every image is pinned by digest

  Health checks
  [OK] 2 service(s) with health checks

  Volumes
  [OK] No volume name conflicts (3 volumes)

  All 10 checks passed.
```
{: .e2e-expect}

It checks the product's Docker setup without starting anything. It looks for port conflicts between the product and its features, ports taken by containers of *other* products, duplicate service and container names, networks, build contexts, images that are not pinned by digest, health checks and volumes. Run it when you add a feature that brings Docker services of its own.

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

  ✅ Product is valid.
```
{: .e2e-expect}

Each check can run alone with `--only`, as the label of each phase shows.

1. **Configuration**. The selection satisfies every constraint of the SPL (mandatory features present, `profile => auth`, exactly one session backend). The count of 9 includes the SPL root and the `session_type` group
2. **Compatibility**. No two contracts claim the same route, model or service
3. **Dependencies**. Every import from one feature into another is backed by a UVL constraint
4. **Refinement**. No two features that modify another one (refiners, the topic of [Tutorial 6](/tutorials/refinement)) collide. Your product has none yet
5. **Menus**. Every menu entry the product hides or reorders in `[tool.splent.layout.menu]` exists. A problem here is only a warning, unless you pass `--strict`
6. **Parameters**. Every key the product sets in `[tool.splent.config]` belongs to one of its features and fits the schema that feature declares
7. **Frontend**. The features' JavaScript and CSS bundles match what they declare. Warnings here, such as a font licence to review or features built in legacy mode, do not make the product invalid
8. **Security**. No feature builds SQL from a variable string or renders HTML without escaping it

---

## SPL queries

These commands work on the SPL's model, not on your product, so they need **detached mode**.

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

See who depends on a feature (reverse lookup).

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

`spl:info sample_splent_spl` tells you where the model is read from, its DOI and version on UVLHub, and which products pin it.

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

It runs every health check in four groups and ends with a summary.

- **Environment**. `check:env` (versions, `.env`, credentials), `check:pyproject`, `check:docker`, `check:infra`
- **Product**. `check:product` (environment variables, links, configuration overrides, blueprints), `check:features`, `feature:status`
- **Services**. `product:containers` and `db:status`
- **Credentials**. `check:forge` and `check:pypi`

`--fast` skips the database and credential checks, which need the network. The two credential warnings of `check:env` (forge and PyPI tokens not set) are expected until you publish a feature for real, which Tutorial 5 makes optional. Run `doctor` whenever something feels off.

---

## Where things live

| File | Purpose |
|------|---------|
| `my_first_app/pyproject.toml` | Feature declarations, SPL reference and its DOI, layout hooks |
| `.splent_cache/spls/` | UVL models downloaded on demand from UVLHub by DOI |
| `splent_spl_sample_splent/` | Your working copy of `sample_splent_spl`, which wins over the cache. The directory drops the `_spl` suffix of the model name. `spl:add-feature` creates it the first time you edit the model, in [Tutorial 3, Step 7](/tutorials/create-feature#step-7-integrate-into-the-spl) |
| `my_first_app/splent.manifest.json` | Lifecycle state of every feature |
| `.splent_cache/features/` | Read-only clones of pinned feature versions |
| `my_first_app/features/splent_io/` | Symlinks to cached or editable features |
| `my_first_app/docker/` | Docker Compose files, Dockerfiles, .env files |

---

## What you learned

| Tool | Purpose |
|------|---------|
| `feature:status` | Lifecycle state of every feature |
| `feature:order` | UVL-resolved load order |
| `feature:impact` | Dependency impact analysis (what breaks if removed) |
| `feature:xray` | Full composition map |
| `feature:xray --validate` | Validate extensibility (collisions, hooks, refinements) |
| `check:infra` | Docker port/container/network validation |
| `product:validate` | Check configuration, contracts and imports against the SPL |
| `spl:features` / `spl:deps` / `spl:info` | Query the SPL model |
| `doctor` | Comprehensive health check |

---

## Next

Continue with Tutorial 3, [Create a feature](/tutorials/create-feature), to build a note-taking feature from scratch.
