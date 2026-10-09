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

Remove a local (non-versioned) feature from the active product.
{: .fs-4 .fw-300 }

---

## Usage

```
splent feature:remove [<namespace>/]<feature_name> [--namespace <namespace>] [--dev | --prod] [--force]
```

---

## Examples

```
splent feature:remove splent_feature_auth
```

With explicit namespace.

```
splent feature:remove splent-io/splent_feature_auth
```

Only from the dev list.

```
splent feature:remove splent_feature_auth --dev
```

---

## Description

This command does the following.

1. Checks that `<namespace>` and `<feature_name>` are valid. A namespace holds letters, digits, `-` and `_`, and starts with a letter or a digit. A name has the form `splent_feature_<name>`, in lowercase letters, digits and `_`. Otherwise it prints one of these messages and exits 1.
   ```
     Invalid namespace '<namespace>'. Use letters, digits, '-' and '_', starting with a letter or a digit.
     Invalid feature name '<feature_name>'. Use splent_feature_<name>, where <name> starts with a lowercase letter and holds only lowercase letters, digits and '_'.
   ```
2. Checks that the feature is declared under that namespace (see [Not declared](#not-declared)).
3. Checks that no other installed feature depends on `<feature_name>` (dependency guard).
4. Checks that the feature has not had migrations applied (migration state guard).
5. Removes the feature entry from `pyproject.toml`. Without flags every list is searched (`features`, `features_dev`, `features_prod`); `--dev` or `--prod` restricts it to one. Matching ignores the namespace spelling (`splent-io` = `splent_io`) and any `@version`.
6. Removes the symlink at `<product>/features/<namespace>/<feature_name>`.
7. Removes the feature entry from `splent.manifest.json`.
8. Uninstalls the feature via `pip uninstall` in the web container and triggers Flask reload, unless the feature is still declared in another list (e.g. you used `--dev` and it is also in `features`).

The running application picks up the removal automatically. No restart or `product:derive` needed. `.splent_cache` and the feature's folder are never touched.

### Not declared

If the feature is not declared under that namespace, the command prints `<short> not found in pyproject.toml under '<namespace>'.` and exits 1 without touching links, the manifest or the web container. When it is declared under another namespace it adds `It is declared as <entry>. Use --namespace <ns>.`

```
  auth not found in pyproject.toml under 'splent-io'.
  It is declared as drorganvidez/splent_feature_auth. Use --namespace drorganvidez.
```

Only the entries this command changes are edited in the product's `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were. The edited file is parsed again and compared with what was intended. When the edit cannot be made exactly, the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1, before any symlink or manifest entry changes.

---

## Safety guards

### Dependency guard

If another installed feature declares `<feature_name>` in its `[tool.splent.contract.requires].features` or `features_manual`, the command aborts. Requirements are matched by short name (`auth`), the way contracts write them, and pinned features are checked too.

```
  Cannot remove 'auth': the following features depend on it:
    - splent_feature_profile
    - splent_feature_confirmemail
  Remove those first, or use --force.
```

Remove the dependent features first, then remove this one.

### Migration state guard

If the feature has state `migrated` in `splent.manifest.json`, the command aborts. `active` is not a blocker, because the framework marks every feature active on each start.

```
  auth has migrations applied (state: migrated).
  Roll them back first: splent db:rollback splent_feature_auth --steps 999
  Or use --force.
```

Roll back the feature's migrations before removing it to avoid leaving orphaned tables in the database.

---

## Options

| Option | Description |
|--------|-------------|
| `--namespace`, `-n` | Override the feature namespace. Defaults to the one in the argument, otherwise `splent-io`. |
| `--dev` | Only remove from `features_dev`. |
| `--prod` | Only remove from `features_prod`. |
| `--force` | Skip both the dependency guard and the migration state guard. Use with care. |

---

## Requirements

- A product must be selected (`splent product:select`).
- `SPLENT_APP` must be set.

---

## See also

- [`feature:detach`](/cli/feature/detach). Remove a versioned (pinned) feature
- [`db:rollback`](/cli/database/rollback). Roll back a feature's migrations before removal
- [`feature:status`](/cli/feature/status). Check current lifecycle states
