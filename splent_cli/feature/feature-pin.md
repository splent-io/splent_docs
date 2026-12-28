---
layout: default
title: feature:pin
parent: Feature Release
grand_parent: SPLENT CLI
permalink: /cli/feature/pin
nav_order: 3
---

# feature:pin
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:pin` pins every editable feature of the selected product to its newest release in `.splent_cache`. Run it after [`feature:release`](/cli/feature/release), then run [`product:resolve`](/cli/product/resolve) to move the links.

```bash
splent feature:pin
```

```
  feature:pin

  ✓  notes                → v1.3.0
  ✓  mailer               → v1.3.2

  ✅ Pinned 2 feature(s) in pyproject.toml.
  Run 'splent product:resolve' to update symlinks.
```

- It looks only in `.splent_cache/features/<namespace>/`, never on the forge.
- Versions are compared as versions, so `v1.10.0` beats `v1.9.0` and `v1.2.3` beats `v1.2.3-rc1`.
- A feature with no release in the cache is skipped with `no cached version found, skipping`. Release it, or fetch one with `feature:clone`.
- A release with a PyPI name of its own also gets its `[tool.splent.distributions]` entry, as in [`feature:attach`](/cli/feature/attach).
- Comments, blank lines, key order and quote style stay as they were in `pyproject.toml`.

---

## Reference

| Option | Description |
|--------|-------------|
| `--dry-run` | Show what would change and write nothing |

It needs a selected product (`SPLENT_APP`).

---

## See also

- [`feature:attach`](/cli/feature/attach) pins one feature to a chosen version.
- [`feature:outdated`](/cli/feature/outdated) checks the pins against the forge.
