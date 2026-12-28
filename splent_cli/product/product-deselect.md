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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:deselect` clears the active product and leaves the workspace in **detached mode**, which some commands need.

```bash
splent product:deselect
```

```
  Product deselected.
  Run: unset SPLENT_APP SPLENT_APP_DIR
```

It removes `SPLENT_APP` and `SPLENT_APP_DIR` from the workspace `.env`. Run the `unset` it prints to clear them from the current shell too. Your prompt changes from `(my_first_app) /workspace$` to `(detached) /workspace$`.

When nothing is selected, it prints `Already in detached mode.`

---

## Commands that need detached mode

| Command | What it does |
|---------|--------------|
| `product:create` | Creates a product, unless you pass `--no-select` |
| `product:compare` | Compares two products |
| `spl:create`, `spl:list`, `spl:info`, `spl:fetch` | Create, list, describe and fetch SPLs |
| `spl:features`, `spl:deps`, `spl:configurations`, `spl:outdated` | Query an SPL model |
| `spl:add-feature`, `spl:remove-feature`, `spl:add-constraints` | Edit an SPL model |

[`spl:publish`](/cli/spl/publish) and [`product:test --product <name>`](/cli/product/test) run in both modes. [`spl:pin`](/cli/spl/pin) needs a selected product.

Deselecting affects every command, agent and release gate of the workspace. To run one command detached and keep the selection, give it an empty `SPLENT_APP`.

```bash
SPLENT_APP= splent spl:list
```

See [Another product for one command](/cli/product/select#another-product-for-one-command). To create a product while another one is selected, use [`product:create --no-select`](/cli/product/create).

---

## Reference

| Option | Description |
|--------|-------------|
| `--shell` | Print only `unset SPLENT_APP SPLENT_APP_DIR`, for a script. The `.env` is written too |

```bash
eval "$(splent product:deselect --shell)"
```

[`product:select`](/cli/product/select) selects a product again.
