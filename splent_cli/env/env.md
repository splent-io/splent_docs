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
| [`env:show`](/cli/env/show) | Compares each variable of `.env` with what the shell exported |
| [`env:list`](/cli/env/list) | Lists the variables, grouped by category |
