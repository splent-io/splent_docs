---
layout: default
title: db:rollback
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/rollback
nav_order: 3
---

# db:rollback
{: .no_toc }

Roll back migrations for a specific feature, respecting UVL dependencies.

---

## Usage

```
splent db:rollback <feature_name> [--steps N] [--cascade]
```

### Examples

Roll back the last migration:

```
splent db:rollback splent_feature_notes
```

Roll back with cascade (also rolls back dependent features):

```
splent db:rollback splent_feature_auth --cascade
```

---

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `--steps N` | `1` | Number of migrations to roll back |
| `--cascade` | off | Also rollback dependent features without asking |

---

## Dependency awareness

Before rolling back, the command checks the UVL constraints for features that **depend on** the target feature and have applied migrations:

```
$ splent db:rollback splent_feature_auth

  ⚠️  These features depend on splent_feature_auth and have applied migrations:
     • splent_feature_notes
     • splent_feature_profile

  Roll back dependents first, then this feature? [y/N]:
```

If you confirm, it rolls back the dependents in reverse UVL order first, then the target feature. This prevents FK constraint violations (e.g., dropping `user` table while `note` table still has a FK to it).

---

## Safety checks

- **Feature not declared**: If the feature is not in the product's `pyproject.toml`, the command exits with a clear error.
- **No migrations**: If the feature has no `migrations/` directory, the command shows a warning and exits cleanly (no crash).
- **Lifecycle state**: After rollback, the feature state regresses to `installed` (if fully rolled back) or stays at `migrated` (if partial).

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.

---

## See also

- [db:migrate](/cli/database/migrate) — generate and apply migrations
- [db:upgrade](/cli/database/upgrade) — apply pending migrations
- [db:status](/cli/database/status) — show migration status
- [product:restart](/cli/product/restart) — restart the app after changes
