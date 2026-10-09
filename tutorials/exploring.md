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

Tutorial 1 ended by stopping the product. Start it again. Now that the images are built and the features are cached, it is much faster than the first run.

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

This shows every feature and its current lifecycle state.

```
  Feature status — my_first_app
  ──────────────────────────────────────────────────────────────────
  Feature                                         Mode      Progress   State
  ──────────────────────────────────────────────────────────────────────────────
  splent_io/splent_feature_auth@v1.19.0           pinned    ●─●─●─●   active
  splent_io/splent_feature_profile@v1.5.7         pinned    ●─●─●─●   active
  splent_io/splent_feature_public@v1.7.3          pinned    ●─●─○─●   active
  splent_io/splent_feature_redis@v1.5.7           pinned    ●─●─○─●   active
  splent_io/splent_feature_session_redis@v1.1.2   pinned    ●─●─○─●   active
  splent_io/splent_feature_settings@v0.4.1        pinned    ●─●─●─●   active
  splent_io/splent_feature_theme@v0.13.0          pinned    ●─●─○─●   active

  ──────────────────────────────────────────────────────────────────────────────
  Progress: declared → installed → migrated → active
  Modes:    pinned = versioned release   editable = local development

  Last updated: <timestamp>
```
{: .e2e-expect}

The lifecycle runs **declared** (in pyproject.toml) → **installed** (pip-installed) → **migrated** (database tables created) → **active** (registered in Flask). All seven features are `active` because `product:derive` ran the full pipeline.

Notice that `public`, `redis`, `session_redis` and `theme` show `○` for the migrated step. They have no database tables, so that step is skipped. The progress bar reflects this accurately.

---

## Feature load order

```bash
splent feature:order --short
```
{: .e2e-cli data-e2e="t2-order"}

```
  Feature load order — my_first_app
  ──────────────────────────────────────────────
  #    Feature                            Requires
  ──────────────────────────────────────────────
  1    splent_feature_auth                —
  2    splent_feature_profile             splent_feature_auth
  3    splent_feature_redis               —
  4    splent_feature_session_redis       splent_feature_redis
  5    splent_feature_settings            —
  6    splent_feature_theme               splent_feature_settings
  7    splent_feature_public              splent_feature_theme

  UVL: sample_splent_spl.uvl
```
{: .e2e-expect}

Load order matters because features depend on each other's models, templates and hooks. The order comes from the constraints in the SPL's UVL model. `profile => auth` means profile always loads after auth, `session_redis => redis` means the session backend loads after Redis is available, and `public => theme => settings` means the public pages load after the site shell they are drawn in. Database migrations run in the same order, so a feature's tables are always created after the tables they reference.

---

## Dependency impact

Once you know the load order, the natural next question is *what happens if I add or remove a feature?*

```bash
splent feature:impact auth
```
{: .e2e-cli data-e2e="t2-impact-auth"}

```
  feature:impact — auth
  Product: my_first_app
  UVL:     sample_splent_spl.uvl

  Depends on
    (none) — this feature is independent

  Depended on by
    ← profile  (direct)

  Removing auth would break 1 feature(s).
```
{: .e2e-expect}

The analysis is scoped to the features **in this product**. Of those, only `profile` depends on `auth`, so removing `auth` would break one feature. Other features in the SPL that require `auth` (such as `admin`, `confirmemail` or `reset`) are not in this product, so they do not appear here.

The command reads the UVL constraints and builds a bidirectional dependency graph. **Depends on** shows what the feature needs to work; **Depended on by** shows what would break if you removed it. Dependencies are labelled as *direct* (declared in the UVL) or *transitive* (propagated through the graph).

Try it with a leaf feature.

```bash
splent feature:impact profile
```
{: .e2e-cli data-e2e="t2-impact-profile"}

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
{: .e2e-expect}

Profile depends on auth but nothing depends on profile, so it can be safely removed. This is useful before running `feature:remove` or when planning which features to include in a new product.

---

## Composition map (xray)

```bash
splent feature:xray
```
{: .e2e-cli data-e2e="t2-xray"}

This prints the full composition of your product.

- **Product layout**. Which hooks of `base_template.html` are filled, and by which features
- **Features**. For each feature, the hooks it shares with other features
- **Refinements**. What has been overridden by refinement features (none yet)

```
  Feature X-Ray — my_first_app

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

  splent_feature_public, splent_feature_redis, splent_feature_session_redis — no active refinements

  No refinements declared.
```
{: .e2e-expect}

Add `--full` to also list every service, model, template and hook each feature declares as overridable.

To validate that the composition is clean, run the same command with `--validate`.

```bash
splent feature:xray --validate
```
{: .e2e-cli data-e2e="t2-xray-validate"}

The composition tree is printed first (as above), followed by a validation summary.

```
  ── Validation ──

  ✅ All 8 checks passed.  (3 shared hook(s), 1 unused layout hook(s))
```
{: .e2e-expect}

The eight checks cover service, model, route, blueprint, command and signal collisions plus hook sharing and layout coverage. If everything is green, your product is correctly composed. Shared hooks (like `layout.navbar.authenticated`, used by both auth and profile) are OK. They are additive by design.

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

  Health checks
  [OK] 1 service(s) with health checks

  Volumes
  [OK] No volume name conflicts (2 volumes)

  All 9 checks passed.
```
{: .e2e-expect}

This validates the product's Docker setup without starting anything. It checks port conflicts between the product and its features, ports already taken by containers of *other* products, duplicate service and container names, networks, build contexts, health checks and volumes. It is useful whenever you add a feature that brings Docker services of its own.

---

## Product validation

```bash
splent product:validate
```
{: .e2e-cli data-e2e="t2-validate"}

```
  Validating my_first_app...

  1. Configuration  (UVL — splent product:validate --only config)
     ✅ Feature selection is satisfiable (9 features)

  2. Compatibility  (contracts — splent product:validate --only compat)
     ✅ No collisions detected
     ℹ️  4 informational note(s)

  3. Dependencies  (imports — splent product:validate --only deps)
     ✅ All imports respect UVL constraints (7 checks)

  ✅ Product is valid.
```
{: .e2e-expect}

It runs independent checks, each of which you can run alone with `--only`.

1. **Configuration**. The feature selection satisfies every constraint of the SPL (mandatory features present, `profile => auth`, exactly one session backend…). The count of 9 includes the SPL root and the `session_type` group
2. **Compatibility**. The features' contracts do not collide (two features claiming the same route, model or service)
3. **Dependencies**. Every import from one feature into another is backed by a UVL constraint, so no feature silently depends on something the model does not guarantee

Newer versions of the CLI run a fourth check, **Refinement**, which makes sure no two features that modify another one (refiners, the topic of [Tutorial 6](/tutorials/refinement)) collide. Your product has no refiners yet, so it reports `No refiners in this product`.

---

## SPL queries

These commands operate on the SPL itself (the feature model), not on your product. They require **detached mode**.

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

The `(root)` entry is the SPL itself, the top-level feature of the UVL hierarchy, and `session_type` is the group of session backends. Neither is a feature you install.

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

When you're done, re-select the product.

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

Runs every health check in four groups and ends with a summary.

- **Environment**. `check:env` (versions, `.env`, credentials), `check:pyproject`, `check:docker`, `check:infra`
- **Product**. `check:product` (environment variables, links, configuration overrides, blueprints), `check:features`, `feature:status`
- **Services**. `product:containers` and `db:status`
- **Credentials**. `check:forge` and `check:pypi`

`--fast` skips the database and credential checks, which need network access. The two credential warnings in `check:env` (forge and PyPI tokens not set) are expected unless you publish a feature for real, which Tutorial 5 makes optional. Use `doctor` whenever something feels off.

---

## Where things live

| File | Purpose |
|------|---------|
| `my_first_app/pyproject.toml` | Feature declarations, SPL reference and its DOI, layout hooks |
| `.splent_cache/spls/` | UVL models downloaded on demand from UVLHub by DOI |
| `splent_spl_sample_splent/` | Your working copy of `sample_splent_spl`, a model you are editing yourself (wins over the cache). The directory drops the `_spl` suffix of the model name. It does not exist yet. `spl:add-feature` creates it the first time you edit the model, in [Tutorial 3, Step 7](/tutorials/create-feature#step-7-integrate-into-the-spl) |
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
