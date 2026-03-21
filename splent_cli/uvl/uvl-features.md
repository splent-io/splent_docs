---
layout: default
title: uvl:features
parent: UVL
grand_parent: SPLENT CLI
permalink: /cli/uvl/features
nav_order: 3
---

# uvl:features
{: .no_toc }

List all features defined in the downloaded UVL model.

---

## Usage

```
splent uvl:features [--workspace PATH] [--pyproject PATH]
```

---

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `--workspace` | `/workspace` | Override the workspace path. |
| `--pyproject` | auto | Override the `pyproject.toml` path. |

---

## Description

Parses the local UVL file and prints all feature names defined in the model tree. Use this to explore what features are available before adding them to the product.
