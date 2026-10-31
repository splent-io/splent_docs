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

## Introduction

`feature:pin` pins every editable feature of the selected product to its newest release in `.splent_cache`. Run it after [`feature:release`](/cli/feature/release), to turn the product's editable entries into pinned ones.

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

Each editable entry in `features`, `features_dev` and `features_prod` becomes `<namespace>/<feature>@<version>`, with the namespace spelled as it was. Then run [`product:resolve`](/cli/product/resolve) to move the links.

Only the entries this command changes are edited in `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were.

---

## Previewing the pins

```bash
splent feature:pin --dry-run
```

It prints the same lines and writes nothing.

```
  Dry run — 2 feature(s) would be pinned.
```

---

## Which version it picks

The newest version in `.splent_cache/features/<namespace>/`, ordered as versions. `v1.10.0` is above `v1.9.0`, and `v1.2.3` is above `v1.2.3-rc1`. A folder whose suffix is not a version, such as a branch checkout, is ignored.

The forge is never asked. A feature with no release in the cache is skipped, so run `feature:release` or `feature:clone` first.

```
  ⚠  notes                no cached version found — skipping
```

A release published under a PyPI name of its own also gets its `[tool.splent.distributions]` entry, as [`feature:attach`](/cli/feature/attach) writes it.

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `--dry-run` | Show what would change and write nothing |

### Messages

| Message | Exit | What to do |
|---------|------|------------|
| `No editable features to pin.` | 0 | Nothing to do, or no editable feature has a cached release |
| `no cached version found — skipping` | 0 | Release the feature, or fetch a release with `feature:clone` |
| `<path> was left as it was, because <reason>` | 1 | Make the edit by hand. Nothing was written |

---

## Requirements

- A selected product (`SPLENT_APP`).

---

## See also

- [`feature:attach`](/cli/feature/attach) pins one feature to a chosen version.
- [`feature:outdated`](/cli/feature/outdated) checks the pinned versions against the forge.
- [`product:resolve`](/cli/product/resolve) updates the links after pinning.
