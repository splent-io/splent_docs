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

Deselect the active product and enter **detached mode**.

---

## Usage

```
splent product:deselect
```

The prompt changes from `(sample_splent_app) /workspace$` to `(detached) /workspace$`.

## Options

| Option | Description |
|--------|-------------|
| `--shell` | Print `unset SPLENT_APP` instead of the human-readable messages, so a script or shell prompt can `eval` the output. The workspace `.env` file is updated in both cases. |

```
eval "$(splent product:deselect --shell)"
```

---

## How it works

1. Removes `SPLENT_APP=...` from the workspace `.env` file.
2. The prompt updates automatically (via `PROMPT_COMMAND`).

If already in detached mode, the command changes nothing (idempotent). It prints `Already in detached mode.`, or `unset SPLENT_APP` with `--shell`.

{: .note }
> After deselecting, run `unset SPLENT_APP` in your shell to clear the variable from the current session.

---

## When to use it

Some commands require **detached mode** (no product selected).

| Command | Why detached |
|---------|-------------|
| `product:create` | Creating a new product |
| `spl:create` | Creating a new SPL |
| `spl:list` | Listing SPLs |
| `spl:features`, `spl:deps`, `spl:configurations`, `spl:fetch`, `spl:info`, `spl:publish`, etc. | Querying and maintaining SPL models |

---

[`product:test --product <name>`](/cli/product/test) works in both modes, so it is the way to test products other than the active one without deselecting.

---

## See also

- [product:select](/cli/product/select). Select a product
- [product:list](/cli/product/list). List available products
