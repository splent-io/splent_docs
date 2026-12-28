---
layout: default
title: Feature Contracts & Hooks
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/contracts
nav_order: 5
---

# Feature Contracts & Hooks

A feature's contract says what it provides and what it requires. Hooks and registries let a feature add markup, menu entries, assets and settings to a product without editing the product's templates.

These two commands are the ones you will use most.

```bash
splent feature:contract notes --write
splent feature:hook-add splent_feature_notes layout.authenticated_sidebar notes_sidebar
```

| Page | What it is for |
|------|----------------|
| [`feature:contract`](/cli/feature/contract) | Infer the contract from the source code, and write it with `--write` |
| [`feature:hooks`](/cli/feature/hooks) | List the template hooks a feature's `hooks.py` registers |
| [`feature:hook-add`](/cli/feature/hook-add) | Add a hook |
| [`feature:hook-remove`](/cli/feature/hook-remove) | Remove a hook |
| [`feature:inject-config`](/cli/feature/inject-config) | Generate `config.py` from the environment variables the code reads |
| [`feature:refine`](/cli/feature/refine) | Set up how a feature extends another, with a wizard |
| [Navigation registry](/cli/feature/nav) | Declare an entry in the public main menu |
| [Asset registry](/cli/feature/assets) | Declare CSS and JS for the public shell |
| [Feature settings](/cli/feature/settings) | Declare settings and get an admin panel for them |
