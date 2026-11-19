---
layout: default
title: Check
parent: SPLENT CLI
has_children: true
permalink: /cli/check
nav_order: 15
---

# Check

The `check:*` commands tell you what is wrong and never change anything. They read your credentials, Docker, the infrastructure, the workspace's releases and the active product. [`splent doctor`](/cli/doctor) runs most of them at once.

| Command | What it checks |
|---------|----------------|
| [check:docker](/cli/check/docker) | Docker daemon and Compose availability |
| [check:env](/cli/check/env) | Python, env vars, CLI and framework versions |
| [check:features](/cli/check/features) | Feature cache, symlinks, install state |
| [check:forge](/cli/check/github) | Credentials and API access on every host your features live on |
| [check:infra](/cli/check/infra) | Docker infrastructure (ports, services, networks, images) |
| [check:product](/cli/check/product) | Static links, env vars, symlinks, config overwrites |
| [check:pypi](/cli/check/pypi) | PyPI credentials and token format |
| [check:pyproject](/cli/check/pyproject) | pyproject.toml, dependencies, duplicates, SPL |
| [check:deps](/cli/check/deps) | Feature imports against the UVL constraints |
| [check:contracts](/cli/check/contracts) | Contracts and UVL constraints tell the same story |
| [check:releases](/cli/check/releases) | Forge and PyPI divergence across the workspace |
| [check:vendor](/cli/check/vendor) | No Keenthemes (Metronic) code in the product or its features |
| [check:images](/cli/check/images) | Every image the product deploys is pinned by digest |
