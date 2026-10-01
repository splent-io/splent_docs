---
layout: default
title: product:list
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/list
nav_order: 1
---

# product:list
{: .no_toc }

List all products found in the workspace.

---

## Usage

```
splent product:list
```

### Example output

```
Products in /workspace (3):

  sample_splent_app  v0.0.1  (7 features) ◀ active
  another_product    v1.2.1  (3 features)
  legacy_app         v0.5.0  (0 features)
```

---

## Description

Scans `WORKING_DIR` for directories (not hidden) that contain a `pyproject.toml` and reads each one's name, version, and feature count (`[tool.splent].features`) from it. Any such directory is listed, so editable features and the `splent_cli` / `splent_framework` checkouts at the workspace root show up too, with `(0 features)`. The currently active product (set via `SPLENT_APP`) is marked with `◀ active`.

Useful as a quick overview before running `product:select`.
