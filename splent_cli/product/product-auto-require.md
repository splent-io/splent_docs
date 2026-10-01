---
layout: default
title: product:auto-require
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/auto-require
nav_order: 5
---

# product:auto-require
{: .no_toc }

Automatically add missing required features to `pyproject.toml` based on UVL constraints.

---

## Usage

```
splent product:auto-require [--pyproject PATH] [--default-org ORG] [--yes] [--dry-run]
```

### Examples

Preview what would be added without modifying files.

```
splent product:auto-require --dry-run
```

Apply changes automatically without a confirmation prompt.

```
splent product:auto-require --yes
```

---

## Options

| Option | Description |
|--------|-------------|
| `--pyproject` | Override the `pyproject.toml` path. |
| `--default-org` | Meant to omit the `org/` prefix for that org when writing dependency specs. Accepted, but the current implementation ignores it and always writes `org/package`. |
| `--yes` | Apply changes without prompting for confirmation. |
| `--dry-run` | Show what would change without modifying any files. |

---

## Description

Reads the UVL model and the current feature selection in `pyproject.toml`, then computes the full transitive closure of required features via `A => B` implication constraints. Any feature that is required but not yet declared is added to `[tool.splent].features` (after a `pyproject.toml.bak` backup). Without `--yes` the command asks before writing.

The dependency spec is built from the UVL feature metadata (`org`, `package`), producing entries in the form `org/package` (without version). Versions are pinned separately via `feature:attach`.

Use `--dry-run` to audit what would be added before committing changes. Use `product:missing` to inspect the missing features without modifying `pyproject.toml`.

{: .note }
The UVL model is resolved from the product's SPL: the working copy `splent_spl_<name>/`, then `.splent_cache/spls/`, then a download from UVLHub by the DOI in `[tool.splent.spl_model]`. Legacy products with `[tool.splent.uvl].file` read `<product>/uvl/<file>`.
