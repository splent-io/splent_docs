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

Unpins a released version from the selected product, the reverse of [`feature:attach`](/cli/feature/attach). The entry in `pyproject.toml` goes back to the bare, editable `<namespace>/<feature_name>`, and the feature is uninstalled from the running web container. The snapshot in `.splent_cache` stays for reuse.

---

## Example

```bash
splent feature:detach splent-io/splent_feature_notes v1.2.7
```

## Options

| Option | Description |
|--------|-------------|
| `--force` | Skip the dependency guard and the migration guard. |

---

## What it does

1. Checks the namespace, name and version, as [`feature:remove`](/cli/feature/remove) does, and that `<feature_name>@<version>` is declared in the product.
2. Runs the [guards](#guards), unless `--force` is given.
3. Drops the `@<version>` from the entry in `features`, `features_dev` or `features_prod`, leaving the bare editable entry. Delete that line, or [`feature:remove`](/cli/feature/remove) the feature, for it to leave the product. Any `[tool.splent.distributions]` entry for the feature goes too.
4. Removes the symlink `<product>/features/<namespace>/<feature_name>@<version>`.
5. Removes the feature from `splent.manifest.json`.
6. Uninstalls it with `pip uninstall` in the web container, which reloads Flask.

Only the entries this command changes are edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended. When the edit cannot be made exactly, the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1, before any symlink or manifest entry changes.

## Guards

**Dependency guard.** Another installed feature, pinned ones included, lists the feature (by short name, `notes`) in its `[tool.splent.contract.requires].features` or `features_manual`.

```
  Cannot detach 'notes': the following features depend on it:
    - splent_feature_reports
  Remove those first, or use --force.
```

**Migration guard.** The feature is `migrated` in `splent.manifest.json`. Roll its migrations back first so no orphaned tables stay in the database. `active` does not block, since the framework marks every feature active on each start.

```
  notes has migrations applied (state: migrated).
  Roll them back first: splent db:rollback splent_feature_notes --steps 999
  Or use --force.
```

## Special cases

- **An invalid version.** It prints `Invalid version '...'. Use letters, digits, '.', '-' and '_' only, as in v1.2.0.` and exits 1.
- **A version that is not attached.** It prints `<short>@<version> is not attached to this product. Declared: <entries>.`, or `<short> is not declared in this product under '<namespace>'.`, and exits 1 with no change.

## Requirements

- A selected product (`SPLENT_APP`, see [`product:select`](/cli/product/select)) with a `pyproject.toml`.

## See also

- [`feature:remove`](/cli/feature/remove). Remove an editable feature
- [`feature:attach`](/cli/feature/attach). Attach a version again
- [`db:rollback`](/cli/database/rollback). Roll back migrations before detaching
- [`feature:status`](/cli/feature/status). Check the lifecycle states
