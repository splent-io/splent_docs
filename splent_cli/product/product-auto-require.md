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

The current selection is the base `[tool.splent].features` list plus the `features_dev` or `features_prod` list of the current `SPLENT_ENV` (`dev` when it is unset), as in `product:validate`.

A required feature already declared in any of `features`, `features_dev` or `features_prod`, pinned or not, is never added again. The command prints `Not added: <name> is already declared in <list>.` and leaves it where it is, so the result never contains a duplicate that the pre-flight would reject. When nothing is left to add it prints `No changes needed (entries already present).`

The dependency spec is built from the UVL feature metadata (`org`, `package`), producing entries in the form `org/package` (without version). Versions are pinned separately via `feature:attach`.

Use `--dry-run` to audit what would be added before committing changes. Use `product:missing` to inspect the missing features without modifying `pyproject.toml`.

Only the entries this command changes are edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended. When the edit cannot be made exactly, the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1.

{: .note }
The UVL model is resolved from the product's SPL. The CLI looks in the working copy `splent_spl_<name>/`, then in `.splent_cache/spls/`, and then downloads it from UVLHub by the DOI in `[tool.splent.spl_model]`. Legacy products with `[tool.splent.uvl].file` read `<product>/uvl/<file>`.
