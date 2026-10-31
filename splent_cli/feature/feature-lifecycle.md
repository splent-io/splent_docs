---
layout: default
title: Feature Lifecycle
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/lifecycle
nav_order: 3
---

# Feature Lifecycle

These commands create a feature, fetch it from the forge, put it into your product and take it out again. On the way a feature is cached, declared, installed, migrated and active, as [Working with features](/cli/feature) shows.

| Command | What it does |
|---------|--------------|
| [`feature:install`](/cli/feature/install) | Clones, declares, configures and starts a feature in one step |
| [`feature:create`](/cli/feature/create) | Scaffolds a new feature |
| [`feature:clone`](/cli/feature/clone) | Clones a released feature into the cache |
| [`feature:fork`](/cli/feature/fork) | Forks a feature on the forge and clones it |
| [`feature:add`](/cli/feature/add) | Adds an editable feature to the selected product |
| [`feature:remove`](/cli/feature/remove) | Removes an editable feature from the selected product |
| [`feature:attach`](/cli/feature/attach) | Pins a released version in the selected product |
| [`feature:detach`](/cli/feature/detach) | Removes a pinned feature from the selected product |
| [`feature:unlock`](/cli/feature/unlock) | Turns a pinned feature into an editable one |
| [`feature:delete`](/cli/feature/delete) | Deletes a pinned snapshot from the cache |
| [`feature:discard`](/cli/feature/discard) | Deletes the editable copy, keeping the snapshots |
| [`feature:clean`](/cli/feature/clean) | Removes the scaffold a feature does not use |

---

## Features for one environment

```bash
splent feature:add splent-io/splent_feature_fake_users --dev
splent feature:attach splent-io/splent_feature_monitoring v1.0.0 --prod
```

`--dev` writes the feature to `features_dev` and `--prod` to `features_prod`, instead of `features`. A feature in `features_dev` loads only when `SPLENT_ENV=dev`, and one in `features_prod` only when `SPLENT_ENV=prod`.
