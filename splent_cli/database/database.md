---
layout: default
title: Database
parent: SPLENT CLI
has_children: true
permalink: /cli/database
nav_order: 12
---

# Database

Commands for the active product's database. Each feature owns its Alembic migrations in its own `migrations/` directory, with its own version table `alembic_<feature>`, and the `splent_migrations` table records the last revision applied to each feature. [Per-feature migration system](/framework/database#per-feature-migration-system) explains the layout.

| Command | What it does |
|---------|--------------|
| [`db:migrate`](/cli/database/migrate) | Generates migration scripts from model changes |
| [`db:upgrade`](/cli/database/upgrade) | Applies the pending migrations |
| [`db:rollback`](/cli/database/rollback) | Rolls back a feature's migrations |
| [`db:status`](/cli/database/status) | Applied and latest revision of each feature |
| [`db:reset`](/cli/database/reset) | Drops every table, or one feature's, and migrates again |
| [`db:console`](/cli/database/console) | Opens a MariaDB console |
| [`db:dump`](/cli/database/dump) | Writes a SQL dump |
| [`db:seed`](/cli/database/seed) | Fills the database from the seeders |
| [`db:restore`](/cli/database/restore) | Loads a SQL dump |
| [`storage:migrate`](/cli/database/storage-migrate) | Moves the features' files of an older layout into their own folders |

`db:migrate`, `db:upgrade`, `db:reset` and `db:seed` visit the features in the UVL dependency order that [`feature:order`](/cli/feature/order) shows.

`db:migrate`, `db:upgrade`, `db:rollback`, `db:status`, `db:reset` and `db:seed` build the product's app, which imports every feature and the packages they declare. Those packages are installed in the product's image, and the CLI's has only the framework's. When a feature's package is missing in the CLI container, these commands, and the commands a feature contributes (`feature:<name> ...`), run in the product's web container and print there. What the attempt to build the app in the CLI container logged (the features' warnings, the traceback of the import that failed) is not printed first, since the web container builds the app again (CLI 1.49 and later; `SPLENT_DEBUG=1` shows it). A build that fails for another reason, or one that succeeds, prints what it logged as before. With the web container stopped, the message names the missing package and asks to start the product first.
