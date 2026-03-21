---
layout: default
title: clear:pycache
parent: Clear
grand_parent: SPLENT CLI
permalink: /cli/clear/pycache
nav_order: 1
---

# clear:pycache
{: .no_toc }

Clear Python bytecode cache and build artifacts from the workspace.

---

## Usage

```
splent clear:pycache
```

---

## Description

Removes all Python bytecode cache and build artifacts across the workspace:

- All `__pycache__/` directories (recursively)
- All `.pyc` files (recursively)
- The `.pytest_cache/` directory inside the active product's modules
- The `build/` directory at the workspace root

Useful before a clean test run, or when stale bytecode is causing unexpected behaviour after moving or renaming files.

{: .note }
This command has nothing to do with the SPLENT feature cache (`.splent_cache/`). To manage that, see the [cache commands](/cli/cache).
