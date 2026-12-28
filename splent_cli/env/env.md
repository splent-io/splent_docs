---
layout: default
title: Environment
parent: SPLENT CLI
has_children: true
permalink: /cli/env
nav_order: 17
---

# Environment

Commands for the variables of the workspace `.env`. A product's own environment lives in its `docker/.env`, which [`product:env`](/cli/product/env) manages.

| Command | What it does |
|---------|--------------|
| [`env:set`](/cli/env/set) | Sets the forge or PyPI credentials interactively |
| [`env:tokens`](/cli/env/tokens) | Explains how to get each token |
| [`env:list`](/cli/env/list) | Lists the variables by category, and says which your shell has with another value |
