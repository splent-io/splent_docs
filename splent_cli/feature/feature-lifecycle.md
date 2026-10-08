---
layout: default
title: Feature Lifecycle
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/lifecycle
nav_order: 3
---

# Feature Lifecycle

These commands cover the full lifecycle of a feature, creating new ones, acquiring existing ones from the git forge, linking them to products, and removing or cleaning them up. A feature moves through several states (cached, declared, installed, migrated, and active).

---

## Command reference

| Command | Description |
|---------|-------------|
| [`feature:create`](/cli/feature/create) | Scaffold a new feature locally |
| [`feature:clone`](/cli/feature/clone) | Clone a feature from the forge into the cache |
| [`feature:fork`](/cli/feature/fork) | Fork a feature on the forge and clone it locally |
| [`feature:add`](/cli/feature/add) | Add an editable feature to the active product. Use `--dev` to add to `features_dev` only. |
| [`feature:remove`](/cli/feature/remove) | Remove an editable feature from the active product |
| [`feature:attach`](/cli/feature/attach) | Pin a released version to the active product. Use `--dev` or `--prod` for env-specific features. |
| [`feature:detach`](/cli/feature/detach) | Unpin a versioned feature from the active product |
| [`feature:unlock`](/cli/feature/unlock) | Convert a versioned snapshot to an editable clone |
| [`feature:delete`](/cli/feature/delete) | Delete a versioned snapshot from the cache |
| [`feature:discard`](/cli/feature/discard) | Delete the editable copy of a feature from the workspace root (snapshots in the cache are kept) |

### Environment-specific features

Features can be scoped to a specific environment using `--dev` or `--prod` flags.

```bash
splent feature:add ns/name --dev          # adds to [tool.splent].features_dev
splent feature:attach ns/name v1.0.0 --dev  # pins to features_dev
splent feature:attach ns/name v1.0.0 --prod # pins to features_prod
```

This writes the feature entry to `features_dev` or `features_prod` in `pyproject.toml` instead of the default `features` list. Features in `features_dev` are only loaded when `SPLENT_ENV=dev`, and `features_prod` only when `SPLENT_ENV=prod`.
