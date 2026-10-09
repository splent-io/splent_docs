---
layout: default
title: State guards
parent: Feature lifecycle
grand_parent: Foundations
permalink: /foundations/feature-lifecycle/state-guards
nav_order: 2
---

# State guards
{: .no_toc }

The lifecycle module enforces valid transitions, blocking destructive operations on features that have applied migrations.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Blocked operations

| Command | Blocked in state | Bypass | Guidance |
|---------|-----------------|--------|----------|
| `feature:remove` | migrated | `--force` | Run `db:rollback <feature> --steps 999` first |
| `feature:detach` | migrated | `--force` | Run `db:rollback <feature> --steps 999` first |

`feature:remove` and `feature:detach` do not treat *active* as a blocker, because the framework marks every feature active on each start, so that is the normal state of a feature in use. `feature:remove` and `feature:detach` also refuse while other declared features list the feature in `requires.features` or `requires.features_manual`, with the same `--force`.

`feature:upgrade` has no state guard. What protects the database is migration continuity. An upgrade goes through only when the new version ships every migration of the pinned one with the same parents, so a *migrated* feature whose history continues is upgraded and `db:upgrade` applies the new migrations. See [feature:upgrade](/cli/feature/upgrade).

The lifecycle module also lists `feature:unlock` and `feature:rename` as blocked in *migrated* and *active*, but neither command applies that check today. `feature:unlock` accepts `--force` for a guard it does not run.

---

## Automatic transitions

These happen without manual intervention.

| Trigger | Transition | Where |
|---------|-----------|-------|
| `pip install -e` succeeds | declared → installed | `00_install_features.sh` |
| `splent db:upgrade` or `splent db:reset` succeeds | declared or installed → migrated | `db:upgrade`, `db:reset` |
| Flask loads feature | migrated → active (a feature without a `migrations/` directory from any earlier state) | `FeatureManager.register_features()` |
| `splent db:rollback` (full) | migrated → installed | `db:rollback` |
| `splent product:resolve` | (new entries) → declared | `product:resolve` |

The lifecycle module refuses a forward move to *active* unless the feature is *migrated* or ships no `migrations/` directory. Applied migrations are recorded as *migrated* from *declared* too, because a feature added to a running product is installed in the container without the manifest recording *installed*.

---

## See also

- [States](/foundations/feature-lifecycle/states). What each state means
- [Manifest](/foundations/feature-lifecycle/manifest). Where state is persisted
