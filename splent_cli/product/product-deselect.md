---
layout: default
title: "product:deselect"
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/deselect
nav_order: 3
---

# product:deselect
{: .no_toc }

Clears the active product and enters **detached mode**. Some commands, such as `product:create` and most `spl:*` commands, only run detached.

---

## Example

```bash
splent product:deselect
```

It removes `SPLENT_APP` from the workspace `.env`, and the prompt changes from `(sample_splent_app) /workspace$` to `(detached) /workspace$`. Run `unset SPLENT_APP` to clear the variable from the current shell. Already detached, it changes nothing and prints `Already in detached mode.`

## Options

| Option | Description |
|--------|-------------|
| `--shell` | Print `unset SPLENT_APP` instead of the messages, so a script or a prompt can `eval` it. The workspace `.env` is updated either way. |

```bash
eval "$(splent product:deselect --shell)"
```

---

## Commands that need detached mode

| Command | What it does |
|---------|--------------|
| `product:create` | Creates a new product |
| `spl:create` | Creates a new SPL |
| `spl:list` | Lists SPLs |
| `spl:features`, `spl:deps`, `spl:configurations`, `spl:fetch`, `spl:info`, `spl:publish` and the like | Query and maintain SPL models |

[`product:test --product <name>`](/cli/product/test) works in both modes, so you can test another product without deselecting.

## See also

- [`product:select`](/cli/product/select) selects a product.
- [`product:list`](/cli/product/list) lists the products.
