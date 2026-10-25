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

## Another product for one command
{: #another-product-for-one-command }

Selecting changes the product of every command, agent and release gate of the workspace at once. To work on a second product without that, give the product to the command itself.

```bash
SPLENT_APP=my_other_product splent product:validate
```

Every command resolves the active product by the same rule.

1. The command's own option, where it has one: `product:test --product` and `product:release --product`.
2. `SPLENT_APP` in the command's environment.
3. `SPLENT_APP` in the workspace `.env`, which `product:select` writes.

Nothing is written to `.env`, so every other command keeps the selected product. `SPLENT_APP=`, set and empty, runs one command detached, for example `SPLENT_APP= splent spl:list` with a product selected. `unset SPLENT_APP` does not, because with nothing in the environment the `.env` decides.

When the shell loads the workspace `.env` first, put the override after it.

```bash
set -a && . ./.env && set +a && SPLENT_APP=my_other_product splent product:validate
```

An override is only one when it names another product than the `.env`, so `SPLENT_APP=<selected product>` changes nothing.

### What stays with the selected product

The CLI's container is shared by every command of the workspace and stays on the selected product's [network](/foundations/feature-docker-services#a-network-per-product), whatever product a command works on. Moving it would take the selected product's database and servers away from whatever is running for that product, a release gate included. So a command that reaches the product's services from the CLI, `db:*`, a feature's own command such as `feature:notes export-notes`, or one that builds the product's app (`product:routes`, `product:config`, `product:signals`, `product:console`, since CLI 1.45), runs in the other product's web container (`<product>_web`), as `feature:test` always does. Start the product first, with `product:up --dev` or `product:derive --dev` and the same override. `db:migrate` run there writes the migration unformatted, because the product's image has no ruff, so run `ruff format` on it from the CLI.

### A second product, from scratch

```bash
splent product:create my_other_product --spl my_spl --no-select
SPLENT_APP=my_other_product splent product:configure
SPLENT_APP=my_other_product splent product:validate
SPLENT_APP=my_other_product splent product:derive --dev
SPLENT_APP=my_other_product splent product:port
splent product:test --product my_other_product
```

[`product:create --no-select`](/cli/product/create) creates it while another product is selected. Its ports come from its own name ([port offset](/foundations/port-offset)), so both products run at once, each on its own network and with its own containers.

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
