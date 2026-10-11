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

The lifecycle module blocks destructive operations on a feature whose migrations are applied, and moves features forward on its own when the work behind a state is done.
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
|---------|------------------|--------|----------|
| `feature:remove` | migrated | `--force` | Run `db:rollback <feature> --steps 999` first |
| `feature:detach` | migrated | `--force` | Run `db:rollback <feature> --steps 999` first |

- *active* is not a blocker, because the framework marks every feature active on each start, so it is the normal state of a feature in use.
- `feature:remove` and `feature:detach` also refuse while another declared feature lists this one in `requires.features` or `requires.features_manual`, with the same `--force`.
- `feature:upgrade` has no state guard. What protects the database is migration continuity. An upgrade goes through only when the new version ships every migration of the pinned one with the same parents, so `db:upgrade` then applies the new ones. See [`feature:upgrade`](/cli/feature/upgrade).
- The lifecycle module lists `feature:unlock` and `feature:rename` as blocked in *migrated* and *active*, but neither command runs that check, and the `--force` of `feature:unlock` bypasses nothing.

---

## Automatic transitions

| Trigger | Transition | Where |
|---------|------------|-------|
| `pip install -e` succeeds | declared → installed | `00_install_features.sh` |
| `splent db:upgrade` or `splent db:reset` succeeds | declared or installed → migrated | `db:upgrade`, `db:reset` |
| The app loads the feature | migrated → active, or any earlier state → active for a feature without `migrations/` | `FeatureManager.register_features()` |
| `splent db:rollback` (full) | migrated → installed | `db:rollback` |
| `splent product:resolve` | new entries → declared | `product:resolve` |

The lifecycle module refuses a move to *active* unless the feature is *migrated* or has no `migrations/` directory. Applied migrations are recorded as *migrated* from *declared* too, because a feature added to a running product is installed in the container without the manifest recording *installed*.

---

## See also

- [States](/foundations/feature-lifecycle/states). What each state means
- [Manifest](/foundations/feature-lifecycle/manifest). Where the state is kept
