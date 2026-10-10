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

Features are visited in the UVL dependency order, the order [`feature:order`](/cli/feature/order) shows, so a feature migrates after the features it depends on (`auth` before `profile`), and a refiner after the feature it refines, even when the UVL does not relate them. The declaration order in `pyproject.toml` plays no part. That order only covers the dependencies the UVL model declares and the refinements. One feature's migration may add a foreign key onto a table of a feature it does not depend on in the UVL (for example `slider` and `partners` both reference `media_item`), and on a fresh database that feature can be visited first and fail. So when some features fail, `db:upgrade` retries them (`retrying <features> now that the rest has migrated`) as long as each pass makes progress. Only what still fails when nothing else can move is reported, and the command then exits 1 with `Error: Migration upgrade failed for: <features>`. `db:reset` and `db:migrate` walk the features in the same UVL order; only `db:upgrade` has the retry pass.

When the database points at a revision the feature's migration files do not contain (typically after pinning an older version of a feature), the error says so explicitly instead of failing silently. The message lists the ways out, `splent feature:unlock <feature>`, `splent db:rollback <feature> --to-base` and `splent db:reset`.

A product `pyproject.toml` that cannot be read (invalid TOML, a feature list that is not a list, one package declared with two versions) stops the command with `Error: Cannot read the features of <product>/pyproject.toml: <reason>`.

Use `db:upgrade` to apply existing migration scripts (e.g. after pulling new code or after `db:migrate` has generated new files). Use `db:migrate` to generate new scripts from model changes. It does not apply them automatically.

---

## A migration that needs a decision

A few migrations cannot guess what to do with the data that is already there, and stop until the product says it. The one you are most likely to meet is `auth0002_role` of `splent_feature_auth`, which adds the `role` column to `user` and has shipped with auth since v1.7.0. Up to v1.17.0 it promoted every existing account to `admin` by default. From v1.18.0 it no longer does, and it stops when there are several accounts and nobody said which role they get.

A database that already applied `auth0002_role` never runs it again, so it is not affected. You meet this when a product upgrades auth from a version before v1.7.0 (for example v1.6.2 to v1.18.0, as in [`feature:upgrade`](/cli/feature/upgrade)) on a database that already holds accounts.

New accounts get the role `user`. Before that column existed every account could reach every admin screen, so the accounts that already exist need a role, and only the operator knows which one. `AUTH_MIGRATION_LEGACY_ROLE` gives it. It is empty by default, and empty decides only where there is nothing to decide.

| Accounts in `user` | `AUTH_MIGRATION_LEGACY_ROLE` empty | Set to `admin`, `staff` or `user` |
|--------------------|------------------------------------|-----------------------------------|
| None | Nothing to backfill | Nothing to backfill |
| One | It stays `admin`, the old one-admin setup | It gets that role |
| Several | The migration stops before touching the table | They all get that role |

Several accounts with the variable empty stop the migration before any DDL, so the table is never left half migrated (MariaDB cannot roll an added column back). The message reaches `db:upgrade`.

```
auth0002_role found 3 existing accounts and AUTH_MIGRATION_LEGACY_ROLE is empty, so it does not know which role they get. Declare AUTH_MIGRATION_LEGACY_ROLE in the product's [tool.splent.config], as "user" if people can sign up on their own or "admin" to keep every existing account as an administrator. Then bring it into the environment this migration reads. In development run splent product:env --merge --dev and then splent db:upgrade again. In production splent product:build writes it to docker/.env.deploy.example, splent product:deploy brings it into docker/.env.deploy, and the container applies the migration when it starts. With user, promote your staff afterwards with splent feature:auth set-role <email> admin.
```

The message predates the deploy bundle. The files it names are now `deploy/.env.example`, which `product:build` writes, and `deploy/.env`, which `product:deploy` writes.

The migration reads the variable from the environment, and the CLI takes that environment from the product's `docker/.env` (`deploy/.env` while the product is deployed). A value written in `[tool.splent.config]` only reaches those files through the merge, so declaring it is not enough on its own. See [Merge flow](/foundations/sources-of-truth/env-files#merge-flow).

In development, declare the variable in the product's `pyproject.toml`, merge it into `docker/.env`, then migrate again.

```toml
[tool.splent.config]
AUTH_MIGRATION_LEGACY_ROLE = "user"
```

```
splent product:env --merge --dev
splent db:upgrade
splent feature:auth set-role admin@example.com admin
```

The migration itself does not need a restart, because `db:upgrade` reads `docker/.env` each time it runs. Restart with [`product:restart`](/cli/product/restart) only if the running app must see the new value too.

In production the production image runs the migrations when it starts, with the settings of `deploy/.env`. Declare the variable in `[tool.splent.config]` as above, rebuild with [`product:build`](/cli/product/build) so `deploy/.env.example` carries it, and deploy again with [`product:deploy`](/cli/product/deploy), which brings the new key into `deploy/.env`. On a host that runs the bundle without SPLENT, pull the rebuilt bundle and add the key to `deploy/.env` by hand. The container applies the migration when it starts. Typing the value only into `deploy/.env` works on that host, since the deploy [keeps a value you changed](/cli/product/deploy#environment-sync-strategy), but no template carries it, so another host does not get it.

Choose `user` when strangers could create accounts (a product with the signup feature), so none of them becomes an administrator, and promote your staff with `set-role` once the column exists. Choose `admin` to keep every existing account as an administrator. A value other than `admin`, `staff` or `user` is refused with the same advice. The migration prints how many accounts it backfilled (`auth0002_role: 3 existing user(s) backfilled to role 'user'.`), and `splent feature:auth list-users` shows them. The variable is read only by this migration, so changing it later changes nothing.

---

## The login throttle table

`auth0003_throttle`, which ships with auth v1.19.0, creates `auth_throttle_failure`, the table where the login form and the API token endpoint count failed logins for every worker together. It needs no decision and backfills nothing. Until it has run, logins keep working and each worker counts on its own, with a warning in the log that ends `Run splent db:upgrade.` In production the container applies it when it starts. See [Failed logins](/cli/product/deploy#failed-logins).

---

## Requirements

- `SPLENT_APP` must be set.
- The database must be reachable.
- Migration scripts must already exist in `migrations/versions/`.
