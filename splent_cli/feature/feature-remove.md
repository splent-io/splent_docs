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

Takes a feature out of the active product, pinned or editable. It refuses while another feature depends on it or its migrations are applied, and the running app picks up the change with no restart. To keep the feature and only unpin its release, use [`feature:detach`](/cli/feature/detach).
{: .fs-4 .fw-300 }

---

## Example

```bash
splent feature:remove splent_feature_auth
splent feature:remove splent-io/splent_feature_auth
splent feature:remove splent_feature_auth --dev        # only from features_dev
```

## Options

| Option | Description |
|--------|-------------|
| `--namespace`, `-n` | The feature's namespace. Defaults to the one in the argument, otherwise `splent-io`. |
| `--dev` | Remove only from `features_dev`. |
| `--prod` | Remove only from `features_prod`. |
| `--force` | Skip the dependency guard and the migration guard. |

---

## What it does

1. **Checks the names.** A namespace holds letters, digits, `-` and `_`, and starts with a letter or a digit. A name is `splent_feature_<name>`, in lowercase letters, digits and `_`. Otherwise it exits 1.
   ```
     Invalid namespace '<namespace>'. Use letters, digits, '-' and '_', starting with a letter or a digit.
     Invalid feature name '<feature_name>'. Use splent_feature_<name>, where <name> starts with a lowercase letter and holds only lowercase letters, digits and '_'.
   ```
2. **Checks that the feature is declared** under that namespace (see [Not declared](#not-declared)).
3. **Runs the [dependency guard](#dependency-guard)** and the **[migration guard](#migration-guard)**.
4. **Removes the entry** from `pyproject.toml`, from every list (`features`, `features_dev`, `features_prod`) or only the one `--dev` or `--prod` names. Matching ignores the namespace spelling (`splent-io` and `splent_io`) and any `@version`.
5. **Removes the link** `<product>/features/<namespace>/<feature_name>` and the entry in `splent.manifest.json`.
6. **Uninstalls the package** with `pip uninstall` in the web container and reloads Flask, unless the feature is still declared in another list.

`.splent_cache` and the feature's own folder are never touched.

Only the entries this command changes are edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended. When the edit cannot be made exactly, the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1, before any link or manifest entry changes.

### Dependency guard

The command refuses while another installed feature lists this one in `[tool.splent.contract.requires].features` or `features_manual`. Requirements are matched by short name (`auth`), as contracts write them, and pinned features count too.

```
  Cannot remove 'auth': the following features depend on it:
    - splent_feature_profile
    - splent_feature_confirmemail
  Remove those first, or use --force.
```

### Migration guard

The command refuses while the feature's state in `splent.manifest.json` is `migrated`, so no orphaned tables stay in the database. `active` does not block, since the framework marks every feature active on each start.

```
  auth has migrations applied (state: migrated).
  Roll them back first: splent db:rollback splent_feature_auth --steps 999
  Or use --force.
```

### Not declared
{: #not-declared }

A feature not declared under that namespace prints `<short> not found in pyproject.toml under '<namespace>'.` and exits 1, touching nothing. When it is declared under another namespace, the message says which.

```
  auth not found in pyproject.toml under 'splent-io'.
  It is declared as drorganvidez/splent_feature_auth. Use --namespace drorganvidez.
```

---

## Requirements

- A selected product (`SPLENT_APP`).

## See also

- [`feature:detach`](/cli/feature/detach). Unpin a release and keep the feature as editable
- [`db:rollback`](/cli/database/rollback). Roll back a feature's migrations first
- [`feature:status`](/cli/feature/status). The lifecycle state of each feature
