---
layout: default
title: clear:build
parent: Clear
grand_parent: SPLENT CLI
permalink: /cli/clear/pycache
nav_order: 1
---

# clear:build
{: .no_toc }

`clear:build` deletes Python bytecode caches and build artifacts across the workspace. Run it when stale bytecode misbehaves after you move or rename files.

```bash
splent clear:build
```

```
Are you sure you want to clear caches and build artifacts? [y/N]: y
  Cleared build artifacts (42 __pycache__ dirs removed).
```

Answer `n`, or press Enter, and it deletes nothing.

---

## What it deletes

It walks the whole workspace (`$WORKING_DIR`), virtual environments and `.splent_cache/` included, without following symlinked directories.

- `dist/` and `build/` at the workspace root
- Every `*.egg-info`, `.pytest_cache/` and `__pycache__/` directory
- Every stray `.pyc` file

The cached features themselves stay. The [cache commands](/cli/cache) manage them.
