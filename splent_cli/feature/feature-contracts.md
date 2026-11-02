---
layout: default
title: Feature Contracts & Hooks
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/contracts
nav_order: 5
---

# Feature Contracts & Hooks

## Introduction

A feature's contract says what it provides and what it requires, so the CLI can check features against each other. Hooks and registries let a feature add markup, menu entries, assets and settings to a product without editing the product's templates.

Most of the time you only run `feature:contract --write` after a change, and add a hook with `feature:hook-add`.

```bash
splent feature:contract notes --write
splent feature:hook-add splent_feature_notes layout.authenticated_sidebar notes_sidebar
```

---

## Commands and registries

| Page | What it is for |
|------|----------------|
| [`feature:contract`](/cli/feature/contract) | Infer the contract from the source code, and write it with `--write` |
| [`feature:hooks`](/cli/feature/hooks) | List the template hooks a feature's `hooks.py` registers |
| [`feature:hook-add`](/cli/feature/hook-add) | Add a hook registration to a feature |
| [`feature:hook-remove`](/cli/feature/hook-remove) | Remove a hook registration from a feature |
| [`feature:inject-config`](/cli/feature/inject-config) | Generate a feature's `config.py` from the environment variables its code reads |
| [`feature:refine`](/cli/feature/refine) | Set up how a feature extends another, with a wizard |
| [Navigation registry](/cli/feature/nav) | Declare an entry in the public main menu |
| [Asset registry](/cli/feature/assets) | Declare a feature's CSS and JS for the public shell |
| [Feature settings](/cli/feature/settings) | Declare a feature's admin-editable settings and get an admin panel for them |
