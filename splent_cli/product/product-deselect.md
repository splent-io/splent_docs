---
layout: default
title: "product:deselect"
parent: Working with products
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

---

## How it works

1. Removes `SPLENT_APP=...` from the workspace `.env` file.
2. Unsets the `SPLENT_APP` environment variable in the current shell session.
3. The prompt updates automatically (via `PROMPT_COMMAND`).

No manual `unset` or `source .env` needed — it works the same way as `product:select`, just in reverse.

---

## When to use it

Some commands require **detached mode** (no product selected):

| Command | Why detached |
|---------|-------------|
| `product:create` | Creating a new product |
| `product:test <name>` | Batch testing across products |
| `spl:create` | Creating a new SPL |
| `spl:list` | Listing SPLs |
| `spl:features`, `spl:deps`, `spl:configs`, etc. | Querying SPL definitions |

---

## See also

- [product:select](/cli/product/select) — select a product
- [product:list](/cli/product/list) — list available products
