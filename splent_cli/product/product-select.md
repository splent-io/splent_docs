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

Select the active product in the workspace.

---

## Usage

```
splent product:select <product_name>
```


### Example

```
splent product:select sample_splent_app
```

---

## Description

This command sets the active product used by the SPLENT CLI.

It updates the workspace `.env` file with this variable.

```
SPLENT_APP=<product_name>
```


Once selected, all commands that operate on a product (features, environment, containers, etc.) will use this product by default.

The name must be a product folder of the workspace, written with lowercase letters, digits and underscores (the rule `product:create` uses). The folder must hold a `pyproject.toml` with a `[tool.splent]` table. Otherwise the command exits 1 with one of these errors.

```
Error: '<name>' is not a product name. Give the name of a product folder in <workspace> (lowercase letters, digits and underscores).
Error: product '<name>' not found in <workspace>
Error: '<name>' is not a SPLENT product: <name>/pyproject.toml has no [tool.splent] table.
```

Commands that use the selected product refuse a `SPLENT_APP` that is a path, for example one edited by hand into `.env`.

```
  SPLENT_APP is a path, not a product name: '<value>'.
  Run: splent product:select <name>
```

---

## Options

`--shell`

Also prints the shell command that exports the variable (`export SPLENT_APP=<product_name>`), so a script or shell prompt can `eval` it. The workspace `.env` file is updated in both cases; `--shell` does not skip that write.

For example.

```
splent product:select sample_splent_app --shell
```

---

## Requirements

- The product directory must exist in `/workspace` and be a SPLENT product (a `pyproject.toml` with a `[tool.splent]` table).