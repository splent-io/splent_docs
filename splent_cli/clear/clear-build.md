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

Clear Python bytecode cache and build artifacts from the workspace.

---

## Usage

```
splent clear:build
```

---

## Description

Asks for confirmation, then removes Python bytecode caches and build artifacts across the workspace. It walks the whole workspace (`$WORKING_DIR`), virtual environments and `.splent_cache/` included, and does not follow symlinked directories.

- The `dist/` and `build/` directories at the workspace root
- All `*.egg-info` directories (recursively)
- All `.pytest_cache/` directories (recursively)
- All `__pycache__/` directories (recursively)
- All stray `.pyc` files (recursively)

When it finishes it prints how many `__pycache__` directories it removed.

```
Are you sure you want to clear caches and build artifacts? [y/N]: y
  Cleared build artifacts (42 __pycache__ dirs removed).
```

The release commands run the same cleanup, silently, on the package they are about to build.

Useful before a clean test run, or when stale bytecode is causing unexpected behaviour after moving or renaming files.

{: .note }
This command has nothing to do with the SPLENT feature cache (`.splent_cache/`). To manage that, see the [cache commands](/cli/cache).
