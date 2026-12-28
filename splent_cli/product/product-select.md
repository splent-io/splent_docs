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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:select` sets the active product, the one every other command works on.

```bash
splent product:select my_first_app
```

It prints nothing and writes two lines to the workspace `.env`.

```
SPLENT_APP=my_first_app
SPLENT_APP_DIR=my_first_app
```

`SPLENT_APP` is the product's name, the `[project].name` of its `pyproject.toml`. `SPLENT_APP_DIR` is its folder in the workspace. They can differ, and you can select by either.

```bash
splent product:select hub             # the folder
splent product:select hub_app         # the name
```

A folder is a product when its `pyproject.toml` lists `features` or names an `spl` under `[tool.splent]`. See [What each folder is](/cli/workspace#what-each-folder-is).

---

## Another product for one command
{: #another-product-for-one-command }

```bash
SPLENT_APP=my_other_product splent product:validate
```

Only this command uses the other product. The selection in `.env`, which every other command, agent and release gate reads, does not change.

| To | Run |
|----|-----|
| Use another product, by name or folder | `SPLENT_APP=my_other_product splent ...` |
| Run one command with no product selected | `SPLENT_APP= splent spl:list` |

`unset SPLENT_APP` does not deselect, because then the `.env` decides. If your shell loads the workspace `.env` first, put the override after it.

```bash
set -a && . ./.env && set +a && SPLENT_APP=my_other_product splent product:validate
```

Every command takes the first product it finds here.

1. Its own option, as in `product:test --product` and `product:release --product`.
2. `SPLENT_APP` in its environment.
3. `SPLENT_APP` in the workspace `.env`.

### Start the other product first

Some commands need the other product's services or build its app, so they run in its web container, `<product>_web`. These are `db:*`, a feature's own commands such as `feature:notes export-notes`, `product:routes`, `product:config`, `product:signals` and `product:console`. Start it with `product:up --dev` or `product:derive --dev` and the same override.

The CLI's container stays on the selected product's [network](/foundations/feature-docker-services#a-network-per-product).

{: .note }
> `db:migrate` run there writes the migration unformatted, because the product's image has no ruff. Run `ruff format` on it from the CLI.

### A second product, from scratch

```bash
splent product:create my_other_product --spl my_spl --no-select
SPLENT_APP=my_other_product splent product:configure
SPLENT_APP=my_other_product splent product:validate
SPLENT_APP=my_other_product splent product:derive --dev
SPLENT_APP=my_other_product splent product:port
splent product:test --product my_other_product
```

[`product:create --no-select`](/cli/product/create) creates it while another product is selected. Each product has its own ports ([port offset](/foundations/port-offset)) and network, so both run at once.

---

## Reference

| Option | Description |
|--------|-------------|
| `--shell` | Also print `export SPLENT_APP=<name>` and `export SPLENT_APP_DIR=<folder>`, for a script |

```bash
eval "$(splent product:select my_first_app --shell)"
```

These errors exit 1.

```
Error: '<name>' is a path. Give the folder or the name of a product in <workspace>.
Error: product '<name>' not found in <workspace>
Error: '<name>' is not a SPLENT product: its pyproject.toml has no [tool.splent] table listing features or naming an spl.
```

Every command that uses the active product refuses a `SPLENT_APP` that is a path.

```
  SPLENT_APP is a path, not a product name: '<value>'.
  Run: splent product:select <name>
```

[`product:list`](/cli/product/list) lists the products you can select, and [`product:deselect`](/cli/product/deselect) clears the selection.
