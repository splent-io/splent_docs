---
layout: default
title: product:select
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/select
nav_order: 2
---

# product:select
{: .no_toc }

Sets the active product. Every command that works on a product (features, environment, containers and the rest) uses it from then on.

---

## Example

```bash
splent product:select sample_splent_app
```

It writes `SPLENT_APP=<product_name>` to the workspace `.env`.

## Options

| Option | Description |
|--------|-------------|
| `--shell` | Also print `export SPLENT_APP=<product_name>`, so a script or a prompt can `eval` it. The workspace `.env` is updated either way. |

```bash
splent product:select sample_splent_app --shell
```

---

## Errors

The name must be a product folder of the workspace, in lowercase letters, digits and underscores (the rule of `product:create`), with a `pyproject.toml` that has a `[tool.splent]` table. Otherwise the command exits 1.

```
Error: '<name>' is not a product name. Give the name of a product folder in <workspace> (lowercase letters, digits and underscores).
Error: product '<name>' not found in <workspace>
Error: '<name>' is not a SPLENT product: <name>/pyproject.toml has no [tool.splent] table.
```

Commands that use the active product refuse a `SPLENT_APP` that is a path, for example one written by hand into `.env`.

```
  SPLENT_APP is a path, not a product name: '<value>'.
  Run: splent product:select <name>
```
