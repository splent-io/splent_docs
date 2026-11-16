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

## Introduction

`product:select` sets the active product. Every command that works on a product, from features to containers, uses it from then on.

```bash
splent product:select my_first_app
```

It writes two lines to the workspace `.env` and prints nothing.

```
SPLENT_APP=my_first_app
SPLENT_APP_DIR=my_first_app
```

`SPLENT_APP` is the product's name, the `[project].name` of its `pyproject.toml`, which is also its Python package. `SPLENT_APP_DIR` is the folder of the workspace it is checked out in. They are the same for a product made with `product:create`, and they need not be. A repository called `uvlhub` holds the product `uvlhub_splent`, and you select it by either.

```bash
splent product:select uvlhub          # the folder
splent product:select uvlhub_splent   # the name
```

A folder is a product when its `pyproject.toml` lists `features` or names an `spl` under `[tool.splent]`, whatever it is called. See [What each folder is](/cli/workspace#what-each-folder-is).

---

## Selecting from a script

```bash
eval "$(splent product:select my_first_app --shell)"
```

`--shell` also prints `export SPLENT_APP=<name>` and `export SPLENT_APP_DIR=<folder>`, so a script or a prompt can `eval` them. The workspace `.env` is written either way.

---

## Another product for one command
{: #another-product-for-one-command }

Selecting changes the product of every command, agent and release gate of the workspace at once. To work on a second product without that, give the product to the command itself.

```bash
SPLENT_APP=my_other_product splent product:validate
```

Nothing is written to `.env`, so every other command keeps the selected product. Every command finds its product by the same rule.

1. The command's own option, where it has one, as in `product:test --product` and `product:release --product`.
2. `SPLENT_APP` in the command's environment.
3. `SPLENT_APP` in the workspace `.env`.

`SPLENT_APP` may name the product or its folder. When it names another product than `SPLENT_APP_DIR` holds, `SPLENT_APP` wins and its folder is looked up, so the override never runs in the folder the workspace selected.

An empty `SPLENT_APP=` runs one command detached, as in `SPLENT_APP= splent spl:list`. `unset SPLENT_APP` does not, because then the `.env` decides.

If your shell loads the workspace `.env` first, put the override after it.

```bash
set -a && . ./.env && set +a && SPLENT_APP=my_other_product splent product:validate
```

### What stays with the selected product

The CLI's container stays on the selected product's [network](/foundations/feature-docker-services#a-network-per-product). So a command on another product that needs its services or builds its app runs in that product's web container, `<product>_web`. That covers `db:*`, a feature's own commands such as `feature:notes export-notes`, and `product:routes`, `product:config`, `product:signals` and `product:console`.

Start the other product first, with `product:up --dev` or `product:derive --dev` and the same override.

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

[`product:create --no-select`](/cli/product/create) creates it while another product is selected. Its ports come from its own name ([port offset](/foundations/port-offset)), so both products run at once, each on its own network.

---

## Errors

The name must be a product folder of the workspace, in lowercase letters, digits and underscores, with a `pyproject.toml` that has a `[tool.splent]` table. Otherwise the command exits 1.

```
Error: '<name>' is not a product name. Give the name of a product folder in <workspace> (lowercase letters, digits and underscores).
Error: product '<name>' not found in <workspace>
Error: '<name>' is not a SPLENT product: <name>/pyproject.toml has no [tool.splent] table.
```

A `SPLENT_APP` that is a path, for example one written by hand into `.env`, is refused by every command that uses the active product.

```
  SPLENT_APP is a path, not a product name: '<value>'.
  Run: splent product:select <name>
```

---

## Reference

| Option | Description |
|--------|-------------|
| `--shell` | Also print `export SPLENT_APP=<name>` for `eval` |

## See also

- [`product:deselect`](/cli/product/deselect) enters detached mode.
- [`product:list`](/cli/product/list) lists the products you can select.
