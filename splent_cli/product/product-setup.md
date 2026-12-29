---
layout: default
title: Product Setup
parent: SPLENT CLI
has_children: true
permalink: /cli/product/setup
nav_order: 8
---

# Product Setup

These commands create a product, choose the active one, pick its features, link them and write its environment files, all before any container starts.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`product:list`](/cli/product/list) | List all products in the workspace |
| [`product:select`](/cli/product/select) | Set the active product (`SPLENT_APP`) |
| [`product:deselect`](/cli/product/deselect) | Enter detached mode (clear `SPLENT_APP`) |
| [`product:create`](/cli/product/create) | Scaffold a new product |
| [`product:fork`](/cli/product/fork) | Fork a product on the forge and clone it, with images of its own |
| [`product:override`](/cli/product/override) | Copy a feature's template into the product, to change it there |
| [`product:resolve`](/cli/product/resolve) | Clone and link all declared features |
| [`product:env`](/cli/product/env) | Generate and merge `.env` files |
| [`product:configure`](/cli/product/configure) | Interactive feature configurator with constraint propagation |
| [`product:derive`](/cli/product/derive) | Full SPL derivation pipeline (sync, env, up, run) |
| [`product:upgrade`](/cli/product/upgrade) | Upgrades the features, proving each upgrade on the running product |
