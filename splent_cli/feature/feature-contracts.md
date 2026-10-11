---
layout: default
title: Feature Contracts & Hooks
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/contracts
nav_order: 5
---

# Feature Contracts & Hooks

Commands and registries for what a feature declares about itself. The contract says what a feature provides and requires, so the CLI can check features against each other. Hooks and registries let a feature add markup, menu entries, assets and settings to the product without editing its templates.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`feature:contract`](/cli/feature/contract) | Infer the contract from the source code, and write it with `--write` |
| [`feature:hooks`](/cli/feature/hooks) | List the template hooks a feature's `hooks.py` registers |
| [`feature:hook:add`](/cli/feature/hook-add) | Add a hook registration to a feature |
| [`feature:hook:remove`](/cli/feature/hook-remove) | Remove a hook registration from a feature |
| [`feature:inject-config`](/cli/feature/inject-config) | Generate a feature's `config.py` from the environment variables its code reads |
| [`feature:refine`](/cli/feature/refine) | Configure how a feature extends another, with an interactive wizard |
| [Navigation registry](/cli/feature/nav) | Declare an entry in the public main menu |
| [Asset registry](/cli/feature/assets) | Declare a feature's CSS and JS for the public shell |
| [Feature settings](/cli/feature/settings) | Declare a feature's admin-editable settings and get an admin panel for them |
