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

Rolls back a feature's migrations, the last one by default. The features that depend on it, by the UVL or as its refiners, roll back first, so no foreign key is left pointing at a dropped table.

---

## Example

```
splent db:rollback splent_feature_notes
```

```
  ⚠️  These features depend on splent_feature_notes and have applied migrations:
     • splent_feature_reports
     • splent_feature_notes_tags

  Roll back dependents first, then this feature? [y/N]:
```

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `FEATURE` | | The feature. `notes`, `splent_feature_notes`, `splent_feature_notes@v1.2.0` and `splent-io/splent_feature_notes@v1.2.0` all name `splent_feature_notes`. |
| `--steps N` | `1` | How many migrations to roll back, for the feature and for each dependent rolled back with it. |
| `--to-base` | off | Roll back every migration of the feature and of each dependent. Giving it with `--steps` is an error. |
| `--cascade` | off | Roll back the dependents without asking. |

---

## What it does

1. Finds the dependents that have applied migrations. A dependent is a feature whose UVL constraint names the target (`reports => notes` makes `reports` a dependent of `notes`), or a refiner of the target, even when the UVL does not relate them. A dependent of a dependent does not count.
2. Asks before rolling them back, unless `--cascade`.
3. Rolls back the dependents, in the reverse of the order their constraints appear in the UVL file, with the refiners the UVL does not name first. Then the target.
4. Moves the feature back to `installed` when it reaches base. A partial rollback leaves it `migrated`.
5. When a feature reaches base, offers to delete its migration files, so [`db:migrate`](/cli/database/migrate) can write them again from scratch. Declined, they stay, and `db:upgrade` applies them again.

```
  ⬇️  Rolling back splent_feature_notes_tags to base...
  ✅ splent_feature_notes_tags → base
  ⚠️  Deleting migration files is IRREVERSIBLE — the files cannot be recovered and the feature will need new migrations to be re-applied.
  Permanently delete 1 migration file(s)? (irreversible) [y/N]: y
  deleted: 1 file(s)
```

---

## Special cases

- **A step fails.** There is no transaction across features, and the command exits 1 with alembic's error. If a dependent fails, the target is left alone and the output lists the dependents already rolled back, as in `To recover, re-apply their migrations with 'splent db:upgrade splent_feature_notes', or fix the error above and re-run db:rollback.` If the target fails after its dependents, it says `The product is in a mixed state. Fix the error above and re-run db:rollback, or restore the rolled-back dependents with 'splent db:upgrade splent_feature_notes'.`
- **An orphan**, a feature removed from `pyproject.toml` that still has a `splent_migrations` row (`⚠ orphan` in [`db:status`](/cli/database/status)). It offers to remove the row. Its tables stay, so drop them by hand from [`db:console`](/cli/database/console).
  ```
    ⚠️  Feature 'splent_feature_notes' is not declared but has a DB entry (orphan).
    Remove the orphan entry from splent_migrations? [y/N]: y
    ✅ Removed 'splent_feature_notes' from splent_migrations.
  ```
- **A feature neither declared nor in the database.** The name is compared exactly, never as a substring, and the command exits with `Feature '<feature>' is not declared in this product.`
- **A pinned feature.** Its migration files belong to the shared cache snapshot, so they are never offered for deletion, with `<feature> is pinned (read-only), so its migration files stay. Run 'splent feature:unlock <feature>' to edit them.` The rollback itself still happens.
- **No `migrations/` directory.** It warns and exits cleanly.

## Requirements

- `SPLENT_APP` set, and a reachable database.
- The product is not deployed to production (`SPLENT_ENV=prod`). The CLI then reaches the production database, so the command refuses. Go back to development with `splent product:down --prod` and `splent product:up --dev`. See [the CLI while production is deployed](/cli/product/deploy#the-cli-while-production-is-deployed).
