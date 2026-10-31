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

## Introduction

`feature:detach` unpins a released version from the selected product, the reverse of [`feature:attach`](/cli/feature/attach). The entry goes back to the bare, editable `<namespace>/<feature>`, and the feature is uninstalled from the running app. The snapshot in `.splent_cache` stays for the next time.

```bash
splent feature:detach splent-io/splent_feature_notes v1.2.0
```

```
  notes@v1.2.0 removed from pyproject.toml
    uninstalling from web container...
  done.
```

The feature is still declared, now as the editable copy. To take it out of the product, run [`feature:remove`](/cli/feature/remove) next, or delete the line.

Only the entries this command changes are edited in `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were.

---

## When a feature depends on it

```
  Cannot detach 'notes': the following features depend on it:
    - splent_feature_reports
  Remove those first, or use --force.
```

Another installed feature lists it in `[tool.splent.contract.requires]`, under `features` or `features_manual`. Detach or remove that feature first.

---

## When its migrations are applied

```
  notes has migrations applied (state: migrated).
  Roll them back first: splent db:rollback splent_feature_notes --steps 999
  Or use --force.
```

Roll the migrations back first, so no orphaned tables stay in the database. The state `active` does not block, since the framework marks every feature active on each start.

---

## Skipping the checks

```bash
splent feature:detach splent-io/splent_feature_notes v1.2.0 --force
```

`--force` skips both checks. Use it when you know the tables and the dependents can stay.

---

## Reference

### Arguments and options

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_IDENTIFIER` | `<namespace>/<feature>`, or `<feature>` for `splent-io` |
| `VERSION` | The attached version, such as `v1.2.0` |
| `--force` | Skip the dependency and migration checks |

### What changes

| Where | Change |
|-------|--------|
| `pyproject.toml` | `@<version>` dropped from the entry, in every list. The `[tool.splent.distributions]` entry goes |
| `features/<ns>/<feature>@<version>` | Removed |
| `splent.manifest.json` | The entry removed |
| Web container | `pip uninstall`, then Flask reloads |
| `.splent_cache` | Untouched |

### Messages

| Message | Exit | What to do |
|---------|------|------------|
| `Invalid version '...'` | 1 | Use letters, digits, `.`, `-` and `_`, as in `v1.2.0` |
| `<short>@<version> is not attached to this product. Declared: ...` | 1 | Pass the version the product declares |
| `<short> is not declared in this product under '<namespace>'.` | 1 | Check the namespace |
| `Cannot detach '<short>': the following features depend on it` | 1 | Remove the dependents first, or use `--force` |
| `<short> has migrations applied` | 1 | Run `db:rollback`, or use `--force` |
| `<path> was left as it was, because <reason>` | 1 | Make the edit by hand. Nothing was written |

---

## Requirements

- A selected product (`SPLENT_APP`, see [`product:select`](/cli/product/select)) with a `pyproject.toml`.

---

## See also

- [`feature:remove`](/cli/feature/remove) takes the feature out of the product.
- [`feature:attach`](/cli/feature/attach) attaches a version again.
- [`db:rollback`](/cli/database/rollback) rolls back migrations before detaching.
- [`feature:status`](/cli/feature/status) shows the lifecycle states.
