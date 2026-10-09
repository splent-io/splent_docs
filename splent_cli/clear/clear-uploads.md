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

Deletes all files and subdirectories inside the active product's uploads directory, `<product>/src/<product>/static/uploads`, where features such as media store public uploads. The directory itself is preserved. Symlinks inside it are removed, never followed. If the directory does not resolve strictly inside the product directory (for example a symlink pointing elsewhere), nothing is deleted. Requires an active product. Also called by [`db:reset`](/cli/database/reset), which warns and continues when the uploads cannot be cleared.

| Output | Meaning |
|--------|---------|
| `The contents of the 'uploads' directory have been successfully cleared.` | Everything inside the directory was deleted. |
| `The 'uploads' directory does not exist.` | Nothing to do. |
| `Error clearing the 'uploads' directory <path>. Could not delete <n> entries.` | Some entries could not be deleted. One line per entry follows. Exits with status 1. |
| `Cannot clear the 'uploads' directory. <reason>` | The product directory was not found, the product name is invalid, or the path is outside the product. Nothing was deleted. Exits with status 1. |
