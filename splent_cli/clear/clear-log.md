---
layout: default
title: clear:log
parent: Clear
grand_parent: SPLENT CLI
permalink: /cli/clear/log
nav_order: 3
---

# clear:log
{: .no_toc }

`clear:log` deletes `$WORKING_DIR/app.log`. Rotated copies such as `app.log.1` stay. It needs a selected product.

```bash
splent clear:log
```

```
The 'app.log' file has been successfully cleared.
```

| Output | Meaning |
|--------|---------|
| `The 'app.log' file has been successfully cleared.` | The file was deleted |
| `The 'app.log' file does not exist.` | Nothing to do |
| `Error clearing the 'app.log' file: <error>` | The file could not be deleted. Exit 1 |

---

## When there is a file to clear

| Product | Logs to |
|---------|---------|
| With the `logging.py` that `product:create` writes | The console, and a file only when the app config sets `LOG_FILE` |
| Without `logging.py` | Errors to `LOG_FILE`, or to `app.log` in the current directory |

`clear:log` finds the file only when that path is `$WORKING_DIR/app.log`.
