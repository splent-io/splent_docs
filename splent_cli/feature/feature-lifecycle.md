---
layout: default
title: Feature Lifecycle
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/lifecycle
nav_order: 3
---

# Feature Lifecycle

These commands cover the full lifecycle of a feature -- creating new ones, acquiring existing ones from GitHub, linking them to products, and removing or cleaning them up. A feature moves through several states: cached, declared, installed, migrated, and active.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`feature:create`](/cli/feature/create) | Scaffold a new feature locally |
| [`feature:clone`](/cli/feature/clone) | Clone a feature from GitHub into the cache |
| [`feature:fork`](/cli/feature/fork) | Fork a feature on GitHub and clone it locally |
| [`feature:add`](/cli/feature/add) | Add an editable feature to the active product |
| [`feature:remove`](/cli/feature/remove) | Remove an editable feature from the active product |
| [`feature:attach`](/cli/feature/attach) | Pin a released version to the active product |
| [`feature:detach`](/cli/feature/detach) | Unpin a versioned feature from the active product |
| [`feature:edit`](/cli/feature/edit) | Convert a versioned snapshot to an editable clone |
| [`feature:delete`](/cli/feature/delete) | Delete a versioned snapshot from the cache |
| [`feature:discard`](/cli/feature/discard) | Discard an editable clone from the cache |
