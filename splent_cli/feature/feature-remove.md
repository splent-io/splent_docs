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

## Introduction

`feature:remove` takes a feature out of the selected product, pinned or editable. The running app picks up the change with no restart. To keep the feature and only unpin its release, use [`feature:detach`](/cli/feature/detach) instead.

```bash
splent feature:remove splent-io/splent_feature_notes
```

```
  notes removed from features
    uninstalling from web container...
  done.
```

The entry leaves `pyproject.toml`, and its symlink and manifest entry go with it. The feature's own folder and `.splent_cache` are never touched.

Only the entries this command changes are edited in `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were.

---

## Removing it from one environment

```bash
splent feature:remove splent_feature_notes --dev
```

`--dev` removes it only from `features_dev`, and `--prod` only from `features_prod`. Without either, every list is searched. A feature still declared in another list stays installed.

---

## Naming the namespace

```bash
splent feature:remove splent_feature_notes --namespace alice
```

The namespace comes from the argument, from `--namespace` (`-n`), or is `splent-io`. Matching ignores the spelling (`splent-io` and `splent_io`) and any `@version`.

When the feature lives under another namespace, the message says so.

```
  notes not found in pyproject.toml under 'splent-io'.
  It is declared as alice/splent_feature_notes. Use --namespace alice.
```

---

## When a feature depends on it
{: #dependency-guard }

```
  Cannot remove 'notes': the following features depend on it:
    - splent_feature_reports
  Remove those first, or use --force.
```

Another installed feature, pinned ones included, lists it in `[tool.splent.contract.requires]`, under `features` or `features_manual`. Remove that feature first.

---

## When its migrations are applied
{: #migration-guard }

```
  notes has migrations applied (state: migrated).
  Roll them back first: splent db:rollback splent_feature_notes --steps 999
  Or use --force.
```

Roll them back first, so no orphaned tables stay in the database. The state `active` does not block, since the framework marks every feature active on each start.

`--force` skips this check and the one above.

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `--namespace`, `-n` | The feature's namespace, when the argument has none. Defaults to `splent-io` |
| `--dev` | Remove only from `features_dev` |
| `--prod` | Remove only from `features_prod` |
| `--force` | Skip the dependency and migration checks |

### Messages

| Message | Exit | What to do |
|---------|------|------------|
| `Invalid namespace '...'` | 1 | Use letters, digits, `-` and `_`, starting with a letter or a digit |
| `Invalid feature name '...'` | 1 | Use `splent_feature_<name>`, in lowercase letters, digits and `_` |
| `<short> not found in pyproject.toml under '<namespace>'.` | 1 | Pass the namespace it is declared under |
| `<short> is not in features_dev, it is declared in <lists>.` | 0 | Drop `--dev` or `--prod` |
| `Cannot remove '<short>': the following features depend on it` | 1 | Remove the dependents first, or use `--force` |
| `<short> has migrations applied` | 1 | Run `db:rollback`, or use `--force` |
| `<path> was left as it was, because <reason>` | 1 | Make the edit by hand. Nothing was written |

---

## Requirements

- A selected product (`SPLENT_APP`, see [`product:select`](/cli/product/select)).

---

## See also

- [`feature:detach`](/cli/feature/detach) unpins a release and keeps the feature as editable.
- [`db:rollback`](/cli/database/rollback) rolls back a feature's migrations first.
- [`feature:status`](/cli/feature/status) shows the lifecycle state of each feature.
