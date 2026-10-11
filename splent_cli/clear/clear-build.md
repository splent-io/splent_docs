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

Deletes Python bytecode caches and build artifacts across the workspace. Run it before a clean test run, or when stale bytecode misbehaves after you move or rename files. It does not touch the feature cache, which the [cache commands](/cli/cache) manage.

---

## Example

```
splent clear:build
```

```
Are you sure you want to clear caches and build artifacts? [y/N]: y
  Cleared build artifacts (42 __pycache__ dirs removed).
```

---

## What it deletes

After you confirm, it walks the whole workspace (`$WORKING_DIR`), virtual environments and `.splent_cache/` included, without following symlinked directories, and deletes

- `dist/` and `build/` at the workspace root,
- every `*.egg-info`, `.pytest_cache/` and `__pycache__/` directory,
- every stray `.pyc` file.

The release commands run the same cleanup, silently, on the package they are about to build.
