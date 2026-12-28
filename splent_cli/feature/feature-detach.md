---
layout: default
title: feature:detach
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/detach
nav_order: 7
---

# feature:detach
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:detach` unpins a released version from the selected product and uninstalls it from the running app. The feature stays declared, now as the editable `<namespace>/<feature>`. To take it out of the product, run [`feature:remove`](/cli/feature/remove).

```bash
splent feature:detach splent-io/splent_feature_notes v1.2.0
```

```
  notes@v1.2.0 removed from pyproject.toml
    uninstalling from web container...
  done.
```

The snapshot in `.splent_cache` is kept. Comments, blank lines, key order and quote style stay as they were in `pyproject.toml`.

---

## When it refuses

| It says | What to do |
|---------|------------|
| `Cannot detach 'notes': the following features depend on it` | Detach or remove those features first |
| `notes has migrations applied (state: migrated).` | Run `splent db:rollback splent_feature_notes --steps 999` first, so no orphaned tables stay |

`--force` skips both checks.

---

## Reference

It needs a selected product (`SPLENT_APP`) with a `pyproject.toml`.

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_IDENTIFIER` | `<namespace>/<feature>`, or `<feature>` for `splent-io` |
| `VERSION` | The attached version, such as `v1.2.0` |
| `--force` | Skip the dependency and migration checks |

These messages exit 1.

| Message | What to do |
|---------|------------|
| `<short>@<version> is not attached to this product. Declared: ...` | Pass the version the product declares |
| `<short> is not declared in this product under '<namespace>'.` | Check the namespace |
| `<path> was left as it was, because <reason>` | Make the edit by hand. Nothing was written |

---

## See also

- [`feature:attach`](/cli/feature/attach) pins a version again.
- [`db:rollback`](/cli/database/rollback) rolls back migrations.
