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

Delete the `app.log` file.

---

## Usage

```
splent clear:log
```

---

## Description

Deletes the `app.log` file at the workspace root (`$WORKING_DIR/app.log`). It touches no other path, and leaves rotated copies such as `app.log.1` alone. Requires an active product.

A generated product does not write that file by default. Its `logging.py` (created by `product:create`) logs to the console, and adds a file only when the app config sets `LOG_FILE`, writing to that path. The framework's fallback logging, used only by a product without `logging.py`, writes errors to `LOG_FILE` or to `app.log` in the current directory. So `clear:log` only finds a file when one of these points at `$WORKING_DIR/app.log`. Otherwise it reports that the file does not exist.

| Output | Meaning |
|--------|---------|
| `The 'app.log' file has been successfully cleared.` | The file was deleted. |
| `The 'app.log' file does not exist.` | Nothing to do. |
| `Error clearing the 'app.log' file: <error>` | The file could not be deleted. Exits with status 1. |
