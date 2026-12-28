---
layout: default
title: Feature Lifecycle
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/lifecycle
nav_order: 3
---

# Feature Lifecycle

These commands create a feature, fetch it from the forge, put it into your product and take it out again.

| Command | What it does |
|---------|--------------|
| [`feature:install`](/cli/feature/install) | Clones, declares, configures and starts a feature in one step |
| [`feature:create`](/cli/feature/create) | Scaffolds a new feature |
| [`feature:clone`](/cli/feature/clone) | Clones a released feature into the cache |
| [`feature:fork`](/cli/feature/fork) | Forks a feature on the forge and clones it |
| [`feature:add`](/cli/feature/add) | Adds an editable feature to the selected product |
| [`feature:remove`](/cli/feature/remove) | Removes a feature, pinned or editable, from the selected product |
| [`feature:attach`](/cli/feature/attach) | Pins a released version in the selected product |
| [`feature:detach`](/cli/feature/detach) | Unpins a released version and leaves the feature declared as editable |
| [`feature:unlock`](/cli/feature/unlock) | Turns a pinned feature into an editable one |
| [`feature:discard`](/cli/feature/discard) | Deletes the editable copy, keeping the snapshots |
| [`feature:clean`](/cli/feature/clean) | Removes the scaffold a feature does not use |

[Working with features](/cli/feature) shows the states a feature goes through.

---

## Features for one environment

```bash
splent feature:add splent-io/splent_feature_fake_users --dev
splent feature:attach splent-io/splent_feature_monitoring v1.0.0 --prod
```

| Option | Written to | Loads when |
|--------|------------|------------|
| `--dev` | `features_dev` | `SPLENT_ENV=dev` |
| `--prod` | `features_prod` | `SPLENT_ENV=prod` |
| Neither | `features`, unless the feature's contract names an `env` | Always |
