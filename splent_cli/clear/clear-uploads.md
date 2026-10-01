---
layout: default
title: clear:uploads
parent: Clear
grand_parent: SPLENT CLI
permalink: /cli/clear/uploads
nav_order: 4
---

# clear:uploads
{: .no_toc }

Clear the contents of the `uploads/` directory without removing the folder itself.

---

## Usage

```
splent clear:uploads
```

---

## Description

Deletes all files and subdirectories inside the active product's uploads directory. The directory itself is preserved so that the application continues to function correctly. Requires an active product. Also called internally by [`db:reset`](/cli/database/reset).
