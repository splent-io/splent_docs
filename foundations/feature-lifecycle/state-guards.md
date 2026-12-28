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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

The CLI refuses to remove a feature in state `migrated`, since its tables would stay in your database with no feature owning them. Roll its migrations back first, then remove it.

```bash
splent db:rollback splent_feature_notes --to-base
splent feature:remove splent_feature_notes
```

---

## What is blocked
{: #blocked-operations }

| Command | Blocked in state | Bypass |
|---------|------------------|--------|
| `feature:remove` | migrated | `--force` |
| `feature:detach` | migrated | `--force` |

Both also refuse while another declared feature requires this one, with the same `--force`.

{: .warning }
> `active` does not block, since every feature in use is active. Removing an active feature without `db:rollback` leaves its tables behind, and the command [says how to drop them](/cli/feature/remove#tables).

`feature:unlock` and `feature:rename` run no state check, and neither does [`feature:upgrade`](/cli/feature/upgrade). It goes through only when the new version keeps every migration of the pinned one with the same parents, so `db:upgrade` then applies the new ones.

---

## What moves on its own
{: #automatic-transitions }

| Trigger | Transition |
|---------|------------|
| `00_install_features.sh` installs the feature | declared to installed |
| `db:upgrade` or `db:reset` succeeds | declared or installed to migrated |
| The app loads the feature | migrated to active, or any state to active for a feature without migrations |
| A full `db:rollback` | migrated to installed |
| `product:resolve` | new entries to declared |

A feature never becomes active before it is migrated, unless it has no `migrations/` directory. [States](/foundations/feature-lifecycle/states) explains each state.
