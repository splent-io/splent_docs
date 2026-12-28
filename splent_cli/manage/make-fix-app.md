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

`make fix-app` clears a `SPLENT_APP` whose product folder is gone and returns the workspace to detached mode. You need it when the prompt shows the product in yellow with a `?`, usually after you delete or rename a selected product.

<span style="color:#d29922">`(my_product?)`</span> `/workspace$`

```bash
make fix-app
```

```
🛠️  SPLENT fix-app

  [✔] Cleared dangling SPLENT_APP='old_product' → detached mode
      Re-select a product later with: splent product:select <name>
```

It changes nothing when `SPLENT_APP` is unset or its folder exists. See [how the repairs write `.env`](/cli/manage#how-the-repairs-write-env).

Choose a product again with [`splent product:select`](/cli/product/select). To detach from inside the container, use [`splent product:deselect`](/cli/product/deselect).
