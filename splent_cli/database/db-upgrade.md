---
layout: default
title: db:upgrade
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/upgrade
nav_order: 2
---

# db:upgrade
{: .no_toc }

Apply pending migrations for all features or a single one, without generating new scripts.

---

## Usage

```
splent db:upgrade [<feature_name>]
```

The feature can be given as `auth`, `splent_feature_auth`, `splent_feature_auth@v1.2.0` or `splent-io/splent_feature_auth@v1.2.0`. All of them name the package `splent_feature_auth`.

### Examples

Upgrade all features.

```
splent db:upgrade
```

Upgrade a single feature.

```
splent db:upgrade splent_feature_auth
```

---

## Description

Runs `alembic upgrade head` for each feature that has a `migrations/` directory and pending migrations. After applying, updates the `splent_migrations` tracking table.

Features without a `models` module (e.g. config-only features like `admin` or `phpmyadmin`) are silently skipped, and no error is shown.

Each applied feature prints `    <feature> -> <revision>` and its lifecycle state advances to `migrated`. A declared feature that ships no migrations has nothing to apply, so it is moved to `migrated` too. `db:upgrade <feature>` on such a feature prints `<feature> has no migrations, nothing to apply.` and exits 0.

Features are visited in the UVL dependency order, the order [`feature:order`](/cli/feature/order) shows, so a feature migrates after the features it depends on (`auth` before `profile`). The declaration order in `pyproject.toml` plays no part. That order only covers dependencies the UVL model declares. One feature's migration may add a foreign key onto a table of a feature it does not depend on in the UVL (for example `slider` and `partners` both reference `media_item`), and on a fresh database that feature can be visited first and fail. So when some features fail, `db:upgrade` retries them (`retrying <features> now that the rest has migrated`) as long as each pass makes progress. Only what still fails when nothing else can move is reported, and the command then exits 1 with `Error: Migration upgrade failed for: <features>`. `db:reset` and `db:migrate` walk the features in the same UVL order; only `db:upgrade` has the retry pass.

When the database points at a revision the feature's migration files do not contain (typically after pinning an older version of a feature), the error says so explicitly instead of failing silently. The message lists the ways out, `splent feature:unlock <feature>`, `splent db:rollback <feature> --to-base` and `splent db:reset`.

A product `pyproject.toml` that cannot be read (invalid TOML, a feature list that is not a list, one package declared with two versions) stops the command with `Error: Cannot read the features of <product>/pyproject.toml: <reason>`.

Use `db:upgrade` to apply existing migration scripts (e.g. after pulling new code or after `db:migrate` has generated new files). Use `db:migrate` to generate new scripts from model changes. It does not apply them automatically.

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.
- Migration scripts must already exist in `migrations/versions/`.
