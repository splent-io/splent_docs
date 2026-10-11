---
layout: default
title: make fix-app
parent: Manage
grand_parent: SPLENT CLI
permalink: /cli/manage/fix-app
nav_order: 8
---

# make fix-app
{: .no_toc }

Clears a dangling `SPLENT_APP` and returns the workspace to detached mode. Run it when the prompt inside the container shows the product in yellow with a `?`, or when [`make env-check`](/cli/manage/env-check) reports a dangling `SPLENT_APP`.

<span style="color:#d29922">`(my_product?)`</span> `/workspace$`

The `?` means the product is selected but its folder is gone, usually because you deleted or renamed it after [`splent product:select`](/cli/product/select).

---

## Example

```
make fix-app
```

```
🛠️  SPLENT fix-app

  [✔] Cleared dangling SPLENT_APP='old_product' → detached mode
      Re-select a product later with: splent product:select <name>
```

---

## What it does

It reads `SPLENT_APP` from `../.env`.

| `SPLENT_APP` | Action |
|--------------|--------|
| unset | Nothing, already detached |
| set, the folder exists | Nothing, the selection is valid |
| set, the folder is missing | Removes the line, so the workspace is detached |

Running it again changes nothing. See [how the repairs write `.env`](/cli/manage#how-the-repairs-write-env).

## See also

- [`splent product:select`](/cli/product/select) chooses a product again.
- [`splent product:deselect`](/cli/product/deselect) detaches from inside the container.
