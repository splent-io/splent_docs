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

Detach a versioned (pinned) feature from the active product without deleting the cached copy.
{: .fs-4 .fw-300 }

---

## Usage

```
splent feature:detach <namespace>/<feature_name> <version> [--force]
```

---

## Example

```
splent feature:detach splent-io/splent_feature_auth v1.2.7
```

---

## Description

This command does the following.

1. Checks that the namespace, name and version are valid, as [`feature:remove`](/cli/feature/remove) does. An invalid version prints `Invalid version '...'. Use letters, digits, '.', '-' and '_' only, as in v1.2.0.` and exits 1.
2. Checks that `<feature_name>@<version>` is declared in `pyproject.toml` (see [Requirements](#requirements)).
3. Checks that no other installed feature depends on `<feature_name>` (dependency guard).
4. Checks that the feature has not had migrations applied (migration state guard).
5. Drops the `@version` pin from the matching entry in `features`, `features_dev` or `features_prod` in `pyproject.toml`, leaving the bare `<namespace>/<feature_name>` (editable) entry in its place. Delete that line, or [`feature:remove`](/cli/feature/remove) it, if the feature should leave the product altogether.
   Any `[tool.splent.distributions]` entry for the feature is dropped too, since an editable checkout is never installed from PyPI.
6. Removes the versioned symlink at `<product>/features/<namespace>/<feature_name>@<version>`.
7. Removes the feature entry from `splent.manifest.json`.
8. Uninstalls the feature via `pip uninstall` in the web container and triggers Flask reload.

The running application picks up the removal automatically. No restart or `product:derive` needed. `.splent_cache` is left untouched. The versioned snapshot remains available for reuse.

Only the entries this command changes are edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended. When the edit cannot be made exactly, the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1, before any symlink or manifest entry changes.

---

## Safety guards

### Dependency guard

If another installed feature declares `<feature_name>` in its `[tool.splent.contract.requires].features` or `features_manual`, the command aborts. Requirements are matched by short name (`auth`), and pinned features are checked too.

```
  Cannot detach 'auth': the following features depend on it:
    - splent_feature_profile
  Remove those first, or use --force.
```

### Migration state guard

If the feature has state `migrated` in `splent.manifest.json`, the command aborts. `active` is not a blocker, because the framework marks every feature active on each start.

```
  auth has migrations applied (state: migrated).
  Roll them back first: splent db:rollback splent_feature_auth --steps 999
  Or use --force.
```

Roll back the feature's migrations before detaching to avoid leaving orphaned tables in the database.

---

## Options

| Option | Description |
|--------|-------------|
| `--force` | Skip both the dependency guard and the migration state guard. Use with care. |

---

## Requirements

- A product must be selected (`splent product:select`).
- `SPLENT_APP` must be set.
- `pyproject.toml` must exist in the product root.
- The namespace, name and version are validated first, as for `feature:remove` (`Invalid version '...'. Use letters, digits, '.', '-' and '_' only, as in v1.2.0.`).
- The `<feature_name>@<version>` must be declared in `pyproject.toml`. Otherwise the command prints `<short>@<version> is not attached to this product. Declared: <entries>.` (or `<short> is not declared in this product under '<namespace>'.`) and exits 1 with no change.

---

## See also

- [`feature:remove`](/cli/feature/remove). Remove a non-versioned (editable) feature
- [`feature:attach`](/cli/feature/attach). Re-attach a version to the product
- [`db:rollback`](/cli/database/rollback). Roll back migrations before detaching
- [`feature:status`](/cli/feature/status). Check current lifecycle states
