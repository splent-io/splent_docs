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

The lifecycle module enforces valid transitions, blocking destructive operations on features that have applied migrations or are active.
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
| `feature:detach` | migrated, active | `--force` | Run `db:rollback <feature> --steps 999` first |
| `feature:upgrade` | migrated, active | none | Run `db:rollback <feature>` first. The new version brings its own migrations |

`feature:remove` does not treat *active* as a blocker, because the framework marks every feature active on each start, so that is the normal state of a feature in use. `feature:remove` and `feature:detach` also refuse while other declared features depend on the feature, with the same `--force`.

The lifecycle module lists `feature:unlock` and `feature:rename` as blocked in *migrated* and *active* too, but neither command applies that check today. `feature:unlock` accepts `--force` for a guard it does not run.

---

## Automatic transitions

These happen without manual intervention.

| Trigger | Transition | Where |
|---------|-----------|-------|
| `pip install -e` succeeds | declared → installed | `00_install_features.sh` |
| `splent db:upgrade` or `splent db:reset` succeeds | installed → migrated | `db:upgrade`, `db:reset` |
| Flask loads feature | migrated → active | `FeatureManager.register_features()` |
| `splent db:rollback` (full) | migrated → installed | `db:rollback` |
| `splent product:resolve` | (new entries) → declared | `product:resolve` |

---

## See also

- [States](/foundations/feature-lifecycle/states). What each state means
- [Manifest](/foundations/feature-lifecycle/manifest). Where state is persisted
