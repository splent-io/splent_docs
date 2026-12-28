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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`db:rollback` undoes a feature's migrations, the last one by default. The features that depend on it roll back first.

```bash
splent db:rollback splent_feature_notes
```

```
  ⚠️  These features depend on splent_feature_notes and have applied migrations:
     • splent_feature_reports
     • splent_feature_notes_tags

  Roll back dependents first, then this feature? [y/N]:
```

A feature can be named `notes`, `splent_feature_notes`, `splent_feature_notes@v1.2.0` or `splent-io/splent_feature_notes@v1.2.0`.

| Option | Default | Description |
|--------|---------|-------------|
| `--steps N` | `1` | How many migrations to roll back, in the feature and in each dependent |
| `--to-base` | off | Roll back every migration, in the feature and in each dependent. Not with `--steps` |
| `--cascade` | off | Roll back the dependents without asking |

```bash
splent db:rollback splent_feature_notes --steps 3
splent db:rollback splent_feature_notes --to-base
```

---

## Which features are dependents

A dependent is a feature whose UVL constraint names the target (`reports => notes`), or a refiner of the target. A dependent of a dependent does not count. Only those with applied migrations are rolled back, the refiners first, then the UVL dependents in reverse constraint order, then the target.

{: .warning }
> There is no transaction across features. If a dependent fails, the target is left alone and the output lists the dependents already rolled back, with the `splent db:upgrade` lines that restore them. If the target fails after its dependents, the product is in a mixed state. Fix the error and run `db:rollback` again, or restore the dependents.

---

## Starting a feature's migrations over

When a feature reaches base it moves back to `installed`, and the command offers to delete its migration files, so that [`db:migrate`](/cli/database/migrate) can write them again.

```
  ⬇️  Rolling back splent_feature_notes_tags to base...
  ✅ splent_feature_notes_tags → base
  ⚠️  Deleting migration files is IRREVERSIBLE, the files cannot be recovered and the feature will need new migrations to be re-applied.
  Permanently delete 1 migration file(s)? (irreversible) [y/N]: y
  deleted: 1 file(s)
```

Say no and the files stay, so `db:upgrade` applies them again. The files of a pinned feature are never offered. Run [`feature:unlock`](/cli/feature/unlock) to edit them.

---

## Cleaning up an orphan

An orphan is a feature that left `pyproject.toml` and still has a `splent_migrations` row, shown as `orphan` in [`db:status`](/cli/database/status).

```bash
splent db:rollback splent_feature_memos
```

```
  ⚠️  Feature 'splent_feature_memos' is not declared but has a DB entry (orphan).
  Remove the orphan entry from splent_migrations? [y/N]: y
  ✅ Removed 'splent_feature_memos' from splent_migrations.
```

Its tables stay. To drop them, [add the feature back and roll it back](/cli/feature/remove#tables) instead. Once the entry is forgotten, drop them by hand from [`db:console`](/cli/database/console).

---

## Errors

| Message | What to do |
|---------|------------|
| `❌ Feature '<feature>' is not declared in this product.` | Check the name. It must match a declared feature exactly |
| `ℹ️  Feature '<feature>' has no migrations ...` | Nothing to roll back. It exits 0 |
| `Error: Use either --steps or --to-base, not both.` | Pick one |
| `❎ Cancelled.` | You declined. It exits 1 and changes nothing |

---

## Requirements

- A selected product (`SPLENT_APP`), and a reachable database.
- The product is not deployed to production (`SPLENT_ENV=prod`), since the CLI would then reach the production database. Go back with `splent product:down --prod` and `splent product:up --dev`. See [the CLI while production is deployed](/cli/product/deploy#the-cli-while-production-is-deployed).
