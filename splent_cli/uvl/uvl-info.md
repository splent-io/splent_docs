---
layout: default
title: uvl:info
parent: UVL
grand_parent: SPLENT CLI
permalink: /cli/uvl/info
nav_order: 2
---

# uvl:info
{: .no_toc }

Show UVL configuration and the resolved local path for the active product.

---

## Usage

```
splent uvl:info
```

---

## Description

Reads `[tool.splent.uvl]` from `pyproject.toml` and displays the configured DOI, mirror, filename, and the resolved local cache path. Useful for verifying the UVL setup before running other `uvl:*` commands.
