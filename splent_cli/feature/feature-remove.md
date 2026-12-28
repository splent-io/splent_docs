---
layout: default
title: feature:remove
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/remove
nav_order: 5
---

# feature:remove
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:remove` takes a feature out of the selected product, pinned or editable, and uninstalls it from the running app. To only unpin its release, use [`feature:detach`](/cli/feature/detach).

```bash
splent feature:remove splent-io/splent_feature_notes
```

```
  notes removed from features
    uninstalling from web container...
  done.
```

The entry, its symlink and its manifest entry are removed. The feature's own folder and `.splent_cache` are never touched. Comments, blank lines, key order and quote style stay as they were in `pyproject.toml`.

A feature still declared in another list stays installed.

---

## Dropping its tables too
{: #tables }

Removing a feature in use leaves its tables in the database, with their data. To drop them, roll it back before you remove it.

```bash
splent db:rollback splent_feature_notes --to-base
splent feature:remove splent-io/splent_feature_notes
```

If you removed it first, the command warns you and prints how to do it.

```
  ⚠ Any tables it created stay in the database, with their data.
    To drop them, add it back, roll it back and remove it again:
      splent feature:add splent-io/splent_feature_notes
      splent db:rollback splent_feature_notes --to-base
      splent feature:remove splent-io/splent_feature_notes
```

---

## When it refuses

| It says | What to do |
|---------|------------|
| `Cannot remove 'notes': the following features depend on it` | Remove those features first |
| `notes has migrations applied (state: migrated).` | Run `splent db:rollback splent_feature_notes --to-base` first, so no orphaned tables stay |
| `notes not found in pyproject.toml under 'splent-io'.` | Add the `--namespace` the next line of the message gives you |

`--force` skips the first two checks.

---

## Reference

It needs a selected product (`SPLENT_APP`).

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_NAME` | `<namespace>/splent_feature_<name>`, or the name alone |
| `--namespace`, `-n` | The namespace, when the argument has none. Defaults to `splent-io` |
| `--dev` | Remove only from `features_dev`. By default, from every list |
| `--prod` | Remove only from `features_prod` |
| `--force` | Skip the dependency and migration checks |

| Message | Exit | What to do |
|---------|------|------------|
| `Invalid namespace '...'` or `Invalid feature name '...'` | 1 | Use `<namespace>/splent_feature_<name>` |
| `<short> is not in features_dev, it is declared in <lists>.` | 0 | Drop `--dev` or `--prod` |
| `<path> was left as it was, because <reason>` | 1 | Make the edit by hand. Nothing was written |

---

## See also

- [`db:rollback`](/cli/database/rollback) rolls back a feature's migrations.
- [`feature:status`](/cli/feature/status) shows the lifecycle state of each feature.
