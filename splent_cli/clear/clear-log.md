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

Deletes the `app.log` file at the workspace root (`$WORKING_DIR/app.log`). The logging system creates it again on the next write. Requires an active product.

| Output | Meaning |
|--------|---------|
| `The 'app.log' file has been successfully cleared.` | The file was deleted. |
| `The 'app.log' file does not exist.` | Nothing to do. |
