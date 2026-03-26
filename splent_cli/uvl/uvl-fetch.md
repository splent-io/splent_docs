---
layout: default
title: uvl:fetch
parent: UVL
grand_parent: SPLENT CLI
permalink: /cli/uvl/fetch
nav_order: 1
---

# uvl:fetch
{: .no_toc }

Download the UVL model defined in the product's `pyproject.toml`.

---

## Usage

```
splent uvl:fetch [--force]
```

---

## Options

| Option | Description |
|--------|-------------|
| `--force` | Re-download even if the model is already cached locally. |

---

## Description

Fetches the UVL file from UVLHub (or the configured mirror) based on the `[tool.splent.uvl]` section in `pyproject.toml` and saves it to `<product>/uvl/` for use by other `uvl:*` commands.

If the UVL file already exists locally, the command will **ask for confirmation** before overwriting. Use `--force` to skip the prompt and always re-download.
