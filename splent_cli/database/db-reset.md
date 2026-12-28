---
layout: default
title: db:reset
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/reset
nav_order: 5
---

# db:reset
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`db:reset` drops every table of the selected product's database and applies the migrations again. For fresh data on the same schema, use [`db:seed --reset`](/cli/database/seed).

```bash
splent db:reset
```

```
⚠️  WARNING: This will DROP all tables and empty the protected uploads. Are you sure? [y/N]: y
🗑️  Dropping all tables...
   Dropped alembic_splent_feature_notes
   Dropped notes
   ...
✅ All tables dropped.
📋 Recreating splent_migrations table...
The contents of the uploads directory /workspace/my_first_app/instance/protected_uploads have been successfully cleared.
⬆️  Applying migrations for 2 features...
  ✅ splent_feature_notes → 990210b54b52
  ✅ splent_feature_reports → 126da35a357f

🎉 Database reset complete.
```

{: .warning }
> Every row is lost, and the protected uploads are emptied too. The migration files stay.

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_NAME` | Reset only this feature and its refiners |
| `-y`, `--yes` | Do not ask for confirmation |

The `alembic_<feature>` tables and `splent_migrations` are dropped as well. The migrations run in the order [`feature:order`](/cli/feature/order) shows.

---

## Resetting one feature

```bash
splent db:reset shop
```

```
Reset feature: splent_feature_shop
  tables to drop : item, collection, collection_photo, shop_staff
  also re-applies: splent_feature_collections, splent_feature_shop_staff (refiners)
```

It drops the tables of the feature and of every declared feature that refines it, directly or through another refiner, and applies their migrations again, base first. The data of every other feature and the uploads stay. Use it after you change a model or a refinement.

`shop`, `splent_feature_shop` and `splent-io/splent_feature_shop@v1.2.0` all name the feature, which must be declared.

---

## Errors

| Message | What to do |
|---------|------------|
| `❌ <feature>: <error>` | A migration failed. The others still run, and the command ends with `Error: Migration re-apply failed for: <features>` and exit 1. Unlike [`db:upgrade`](/cli/database/upgrade#the-order-and-what-it-retries), it does not retry |
| `Error: '<name>' is not a feature of <product>. Declared features: ...` | Check the name. Nothing was dropped |
| `⚠️  '<feature>' owns no tables (nothing to drop).` | It is probably a refinement whose columns live in the base table. Reset the base feature |
| `Dropped so far: ...` and `Re-run splent db:reset <feature> once the database is reachable` | The database failed midway. Running it again is safe, since every drop is `DROP TABLE IF EXISTS` |
| `⚠️  Uploads were not cleared. The reset continues.` | Empty them with [`clear:uploads`](/cli/clear/uploads) |
| `Error: Cannot read the features of <product>/pyproject.toml: <reason>` | Fix the TOML. Nothing was dropped |

---

## Requirements

- A selected product (`SPLENT_APP`), and a reachable database.
- The product is not deployed to production (`SPLENT_ENV=prod`), since the CLI would then reach the production database. Go back with `splent product:down --prod` and `splent product:up --dev`. See [the CLI while production is deployed](/cli/product/deploy#the-cli-while-production-is-deployed).
