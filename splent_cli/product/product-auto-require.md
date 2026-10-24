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

Adds to `pyproject.toml` the features the UVL model requires and the product does not declare. It follows the `A => B` constraints transitively. [`product:missing`](/cli/product/missing) shows the same list without writing anything.

---

## Example

```bash
splent product:auto-require --dry-run
splent product:auto-require --yes
```

## Options

| Option | Description |
|--------|-------------|
| `--pyproject PATH` | Edit this `pyproject.toml` instead of the product's. |
| `--default-org ORG` | Accepted and ignored. Entries are always written as `org/package`. |
| `--yes` | Write without asking. |
| `--dry-run` | Show what would be added and write nothing. |

---

## What it does

1. Reads the selection, `[tool.splent].features` plus `features_dev` or `features_prod` for the current `SPLENT_ENV` (`dev` when unset), as [`product:validate`](/cli/product/validate) does.
2. Computes every feature the selection requires through `=>` constraints. The nodes of parameters the product's values select count as selected, as `product:validate` counts them. A node of a parameter the constraints ask for is not added, since it has no package: `Not added, values to set in [tool.splent.config]: CAPTCHA_PROTECTED_FORMS includes login` names the value instead.
3. Builds each entry from the UVL metadata (`org`, `package`) as `org/package`, without a version. Pin it later with [`feature:attach`](/cli/feature/attach).
4. Asks, unless `--yes`, backs up `pyproject.toml.bak`, and adds the entries to `[tool.splent].features`.

A feature already declared in `features`, `features_dev` or `features_prod`, pinned or not, is never added again, so the result has no duplicate for the pre-flight to reject.

```
Not added: <name> is already declared in <list>.
No changes needed (entries already present).
```

Only the entries this command changes are edited. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended, and when the edit cannot be made exactly, the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1.

## The UVL model

It reads the model of the product's SPL from the working copy `splent_spl_<name>/`, then `.splent_cache/spls/`, and otherwise downloads it from UVLHub by the DOI in `[tool.splent.spl_model]`. A product without `[tool.splent].spl` that sets `[tool.splent.uvl].file` reads `<product>/uvl/<file>`.

## Requirements

- A selected product (`SPLENT_APP`).
