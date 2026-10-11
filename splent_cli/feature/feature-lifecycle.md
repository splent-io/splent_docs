---
layout: default
title: Feature Lifecycle
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/lifecycle
nav_order: 3
---

# Feature Lifecycle

Commands that create a feature, fetch it from the forge, link it to the product and take it out again. On the way a feature moves through the states cached, declared, installed, migrated and active (see [Working with features](/cli/feature)).

---

## Commands

| Command | Description |
|---------|-------------|
| [`feature:install`](/cli/feature/install) | Clone, register, configure and start a feature in one step |
| [`feature:create`](/cli/feature/create) | Scaffold a new feature locally |
| [`feature:clone`](/cli/feature/clone) | Clone a feature from the forge into the cache |
| [`feature:fork`](/cli/feature/fork) | Fork a feature on the forge and clone it locally |
| [`feature:add`](/cli/feature/add) | Add an editable feature to the active product. `--dev` adds it to `features_dev` only |
| [`feature:remove`](/cli/feature/remove) | Remove an editable feature from the active product |
| [`feature:attach`](/cli/feature/attach) | Pin a released version in the active product. `--dev` or `--prod` for one environment |
| [`feature:detach`](/cli/feature/detach) | Unpin a versioned feature from the active product |
| [`feature:unlock`](/cli/feature/unlock) | Turn a pinned feature into an editable one |
| [`feature:delete`](/cli/feature/delete) | Delete a versioned snapshot from the cache |
| [`feature:discard`](/cli/feature/discard) | Delete the editable copy at the workspace root, keeping the snapshots in the cache |

## Features for one environment

`--dev` and `--prod` write the entry to `features_dev` or `features_prod` in `pyproject.toml` instead of `features`. Features in `features_dev` load only when `SPLENT_ENV=dev`, and those in `features_prod` only when `SPLENT_ENV=prod`.

```bash
splent feature:add ns/name --dev          # adds to [tool.splent].features_dev
splent feature:attach ns/name v1.0.0 --dev  # pins to features_dev
splent feature:attach ns/name v1.0.0 --prod # pins to features_prod
```
