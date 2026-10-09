---
layout: default
title: States
parent: Feature lifecycle
grand_parent: Foundations
permalink: /foundations/feature-lifecycle/states
nav_order: 1
---

# Feature states
{: .no_toc }

Each feature passes through a series of states from creation to runtime. Each state represents a checkpoint in the feature's integration with the product.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## State machine

```
                  feature:create (working copy at the workspace root)
                  feature:clone, feature:fork (snapshot in the cache)
     (absent) ──────────────────→ [cached] ──────────────────→ (absent)
                                   │  ▲      feature:discard (working copy)
                  feature:add      │  │      feature:delete (cache snapshot)
                  feature:attach   │  │
                                   ▼  │ feature:remove
                                 [declared]
                                      │
          00_install_features.sh      │
               (pip install -e)       │
                                      ▼
                                 [installed]
                                      │  ▲
                   splent db:upgrade  │  │ splent db:rollback
                   splent db:reset    │  │
                                      ▼  │
                                 [migrated]
                                      │
                 Flask startup        │
                 (FeatureManager      │
                  .register_features) │
                                      ▼
                                  [active]
                                      ·
                                 [disabled]   reserved, nothing sets it
```

`feature:discard` and `feature:delete` remove files, the working copy and a cache snapshot respectively. Neither touches a product's `pyproject.toml`. Undeclaring is `feature:remove`. `feature:detach` keeps the declaration and drops its version, so the entry becomes editable.

---

## absent

The feature does not exist in the workspace. No cache entry, no product reference.

---

## cached

The feature's code is on disk but no product declares it. An editable working copy lives at the workspace root (`<workspace>/<name>/`); a versioned snapshot lives in `.splent_cache/features/<namespace>/<name>@<version>/`.

Reached by the following commands.
- `splent feature:create <ns>/<name>` (working copy at the workspace root)
- `splent feature:clone <ns>/<name>@<version>` (snapshot in the cache)
- `splent feature:fork <name>` (snapshot in the cache, made writable)

Left by the following commands, which delete files and nothing else.
- `splent feature:discard <name>` (the working copy)
- `splent feature:delete <ns>/<name> <version>` (one cache snapshot)

---

## declared

The feature is registered in the product's `pyproject.toml` and a symlink exists under `features/`. No Python installation has occurred yet.

Reached by the following commands.
- `splent feature:add <ns>/<name>` (editable)
- `splent feature:attach <ns>/<name> <version>` (pinned)
- `splent feature:install` (does both clone + declare)
- `splent product:resolve` (ensures all features have at least "declared")

Reversed by the following commands.
- `splent feature:remove` (returns to *cached*)
- `splent feature:detach` (the snapshot returns to *cached*; the entry stays in `pyproject.toml` without its version, as an editable declaration)

At this stage, `pyproject.toml` has the entry and `splent.manifest.json` records `state: declared`. No code is imported, no routes are active.

---

## installed

The feature's Python package and dependencies are installed. The feature is importable.

Reached by either of the following.
- The `00_install_features.sh` startup script (`pip install -e`)
- Manual `pip install -e .`

`product:resolve` does not reach it. It clones and links the features but records them only as *declared*. The install happens when the product's container starts.

At this stage, `sys.path` includes the feature source. Models, services, forms are importable. No Flask app context exists yet.

---

## migrated

The feature's database schema is applied. All its models have corresponding tables.

Reached by the following.
- `splent db:upgrade`
- `splent db:reset` (drops all tables and re-applies)
- The `04_handle_migrations.sh` startup script, which runs `splent db:upgrade`

`splent db:migrate` does not reach it. It only generates a revision file; the state changes when the revision is applied.

A feature can also go straight from *declared* to *migrated*. A feature added to a running product is installed in the container without the manifest recording *installed*, and a successful `db:upgrade` proves it imports. `db:upgrade` also records a linked feature without a `migrations/` directory as *migrated*, since it has nothing to apply.

Reversed by the following command.
- `splent db:rollback` (returns to *installed*)

{: .warning }
Removing a *migrated* feature requires `splent db:rollback <feature> --steps 999` first. `feature:remove` and `feature:detach` refuse in that state and accept `--force`. Neither treats *active* as a blocker. `feature:upgrade` does not refuse a *migrated* feature, it checks that the new version continues its migration history instead. See [State guards](/foundations/feature-lifecycle/state-guards).

---

## active

The feature is running inside Flask. Blueprints registered, routes exposed, templates and hooks connected.

Reached at Flask startup, when `FeatureManager(app).register_features()` advances each feature automatically. A feature that ships migrations becomes *active* only once it is *migrated*. A feature without a `migrations/` directory has nothing to migrate. It can become *active* from any earlier state, and `db:upgrade` also records it as *migrated*.

This is the only state observable by end users.

---

## disabled

Installed (and possibly migrated) but **not** activated at runtime. Intended for gradual rollout, feature flags, or experimental functionality.

{: .warning }
`disabled` is a reserved state today. The manifest accepts it, but no command sets it, and `FeatureManager` does not read the manifest, so a feature declared in `pyproject.toml` is loaded whatever its recorded state. To keep a feature out of a product, remove it from `pyproject.toml` (or put it in `features_dev` / `features_prod`).

---

## See also

- [State guards](/foundations/feature-lifecycle/state-guards). Blocked operations and automatic transitions
- [Manifest](/foundations/feature-lifecycle/manifest). How state is persisted
