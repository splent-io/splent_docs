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
splent db:rollback <feature_name> [--steps N | --to-base] [--cascade]
```

The feature can be given as `notes`, `splent_feature_notes`, `splent_feature_notes@v1.2.0` or `splent-io/splent_feature_notes@v1.2.0`. All of them name the package `splent_feature_notes`.

### Examples

Roll back the last migration.

```
splent db:rollback splent_feature_notes
```

Roll back with cascade (also rolls back dependent features).

```
splent db:rollback splent_feature_auth --cascade
```

Roll back every migration of a feature.

```
splent db:rollback splent_feature_notes --to-base
```

---

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `--steps N` | `1` | Number of migrations to roll back. Applies to the target feature and to each dependent rolled back with it |
| `--to-base` | off | Roll back every migration of the feature, and of each dependent rolled back with it. Use it instead of `--steps`. Giving both is an error |
| `--cascade` | off | Also rollback dependent features without asking |

---

## Dependency awareness

Before rolling back, the command checks for features that **depend on** the target feature and have applied migrations. The UVL constraints name them, and so does the refinement metadata. A refiner's migrations change its base's tables, so every refiner of the target counts as a dependent even when the UVL does not relate the two.

```
$ splent db:rollback splent_feature_auth

  ⚠️  These features depend on splent_feature_auth and have applied migrations:
     • splent_feature_notes
     • splent_feature_profile

  Roll back dependents first, then this feature? [y/N]:
```

If you confirm, it rolls back the dependents first, then the target feature. This prevents FK constraint violations (e.g., dropping `user` table while `note` table still has a FK to it).

Only direct dependents count, the features whose UVL constraint names the target (`notes => auth` makes `notes` a dependent of `auth`); a feature that depends on `notes` is not rolled back with `auth`. Each dependent is rolled back the same `--steps` number of migrations as the target, or to base with `--to-base`. They are processed in the reverse of the order their constraints appear in the UVL file, not in a topological order. Refiners the UVL does not name are added after the UVL dependents, so they are rolled back first.

---

## Partial rollback

There is no transaction across features. If a dependent fails to roll back, the target is left alone and the command lists the dependents already rolled back, for example `To recover, re-apply their migrations with 'splent db:upgrade splent_feature_notes', or fix the error above and re-run db:rollback.` If the target fails after its dependents, it says `The product is in a mixed state. Fix the error above and re-run db:rollback, or restore the rolled-back dependents with 'splent db:upgrade splent_feature_notes'.` In both cases the command exits 1 and shows the error alembic reported.

---

## Orphan cleanup

If the feature is no longer declared in `pyproject.toml` but still has an entry in `splent_migrations` (shown as `⚠ orphan` in `db:status`), the command detects this and offers to remove the stale database entry.

```
$ splent db:rollback splent_feature_notes

  ⚠️  Feature 'splent_feature_notes' is not declared but has a DB entry (orphan).
  Remove the orphan entry from splent_migrations? [y/N]: y
  ✅ Removed 'splent_feature_notes' from splent_migrations.
```

This only removes the tracking entry. It does **not** drop tables. To remove the actual tables, use `splent db:console` and run `DROP TABLE` manually.

---

## Migration file cleanup

When a rollback reaches base (all migrations undone), the command asks whether to delete the migration files.

```
  ⬇️  Rolling back splent_feature_notes_tags to base...
  ✅ splent_feature_notes_tags → base
  ⚠️  Deleting migration files is IRREVERSIBLE — the files cannot be recovered and the feature will need new migrations to be re-applied.
  Permanently delete 1 migration file(s)? (irreversible) [y/N]: y
  deleted: 1 file(s)
```

This is useful when you want to regenerate migrations from scratch with `db:migrate`. If you decline, the files stay and can be re-applied with `db:upgrade`.

A pinned feature is never offered this. Its migration files belong to the shared cache snapshot that every product pinning that version reads, so the command prints `<feature> is pinned (read-only), so its migration files stay. Run 'splent feature:unlock <feature>' to edit them.` The rollback itself still happens.

---

## Safety checks

- **Feature not declared (no DB entry)**. The feature name is compared with the declared packages exactly, never as a substring. If it is not declared and has no DB entry, the command exits with `Feature '<feature>' is not declared in this product.`
- **Feature not declared (orphan)**. If the feature has a DB entry but is not declared, the command offers to clean up the orphan entry.
- **No migrations**. If the feature has no `migrations/` directory, the command shows a warning and exits cleanly (no crash).
- **Lifecycle state**. After rollback, the feature state regresses to `installed` (if fully rolled back) or stays at `migrated` (if partial).

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.
- Refuses to run while the product is deployed to production (`SPLENT_ENV=prod`). The CLI then reaches the production database, and this command would change it. Go back to development first with `splent product:down --prod` and `splent product:up --dev`. See [the CLI while production is deployed](/cli/product/deploy#the-cli-while-production-is-deployed).

---

## See also

- [db:migrate](/cli/database/migrate). Generate migration scripts
- [db:upgrade](/cli/database/upgrade). Apply pending migrations
- [db:status](/cli/database/status). Show migration status
- [product:restart](/cli/product/restart). Restart the app after changes
