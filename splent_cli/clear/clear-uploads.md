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

Empties the active product's uploads directory, `<product>/src/<product>/static/uploads`, where features such as media keep public uploads. The directory itself stays. [`db:reset`](/cli/database/reset) runs it too.

---

## Example

```
splent clear:uploads
```

| Output | Meaning |
|--------|---------|
| `The contents of the 'uploads' directory have been successfully cleared.` | Everything inside was deleted |
| `The 'uploads' directory does not exist.` | Nothing to do |
| `Error clearing the 'uploads' directory <path>. Could not delete <n> entries.` | Some entries are left, one line each. Exit 1 |
| `Cannot clear the 'uploads' directory. <reason>` | The product directory was not found, the product name is invalid, or the path is outside the product. Nothing was deleted. Exit 1 |

---

## Special cases

- **Symlinks inside the directory** are removed, never followed.
- **A directory that does not resolve inside the product**, such as a symlink pointing elsewhere, is left alone.
