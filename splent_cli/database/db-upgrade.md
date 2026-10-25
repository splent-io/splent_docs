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

Applies the pending migrations of every feature, or of one, without generating new scripts. Run it after pulling code, or after [`db:migrate`](/cli/database/migrate) wrote new files.

<figure class="splent-figure">
<svg viewBox="0 0 760 230" role="img" aria-labelledby="du-fig-title">
  <title id="du-fig-title">db:upgrade visits the features in UVL order and retries what failed</title>
  <defs>
    <marker id="du-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="125" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">UVL DEPENDENCY ORDER</text>

  <text x="20" y="66" font-size="13" font-weight="600" fill="var(--fg-strong)">Pass 1</text>
  <text x="20" y="84" font-size="11.5" fill="var(--fg-muted)">every feature</text>
  <text x="20" y="176" font-size="13" font-weight="600" fill="var(--fg-strong)">Pass 2</text>
  <text x="20" y="194" font-size="11.5" fill="var(--fg-muted)">what failed</text>

  <rect x="125" y="40" width="135" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <rect x="280" y="40" width="135" height="60" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <rect x="435" y="40" width="135" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <rect x="590" y="40" width="135" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <rect x="280" y="150" width="135" height="60" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>

  <g font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)" text-anchor="middle">
    <text x="192" y="64">auth</text>
    <text x="347" y="64">slider</text>
    <text x="502" y="64">media</text>
    <text x="657" y="64">profile</text>
    <text x="347" y="174">slider</text>
  </g>
  <g font-size="11" fill="var(--fg-muted)" text-anchor="middle">
    <text x="192" y="84">applied</text>
    <text x="347" y="84">fails, no media_item</text>
    <text x="502" y="84">applied</text>
    <text x="657" y="84">applied</text>
    <text x="347" y="194">applied</text>
  </g>

  <line x1="262" y1="70" x2="277" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#du-arrow)"/>
  <line x1="417" y1="70" x2="432" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#du-arrow)"/>
  <line x1="572" y1="70" x2="587" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#du-arrow)"/>
  <line x1="347" y1="102" x2="347" y2="146" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#du-arrow)"/>
  <text x="356" y="128" font-size="11.5" fill="var(--fg-muted)">retried</text>

  <text x="440" y="174" font-size="12" fill="var(--fg)">A pass that applies nothing</text>
  <text x="440" y="192" font-size="12" fill="var(--fg)">ends the run with exit 1.</text>
</svg>
<figcaption>On a fresh database slider can run before media, whose table it references. Each new pass retries only what failed, as long as the last one applied something.</figcaption>
</figure>

---

## Example

```
splent db:upgrade
```

Each applied feature prints `    <feature> -> <revision>`. One feature only.

```
splent db:upgrade splent_feature_auth
```

## Options

| Option | Description |
|--------|-------------|
| `FEATURE` | Optional. Only this feature. `auth`, `splent_feature_auth`, `splent_feature_auth@v1.2.0` and `splent-io/splent_feature_auth@v1.2.0` all name `splent_feature_auth`. |
| `--fresh-marker PATH` | Create this file when the database had no table but `splent_migrations` before the upgrade, and remove it when it had. The product's start passes it, and seeds a fresh database on it outside production (see [Startup script integration](/framework/database#startup-script-integration)). |
| `--lock-timeout SECONDS` | How long to wait for another `db:upgrade` migrating the same database. `600` by default. |

---

## What it does
{: #description }

1. Takes the migration lock of the database (see [Two replicas at once](#two-replicas-at-once)), and with `--fresh-marker` records whether the database is empty.
2. Takes the features with a `migrations/` directory in the UVL dependency order that [`feature:order`](/cli/feature/order) shows. A feature comes after the features it depends on (`auth` before `profile`), and a refiner after the feature it refines, even when the UVL does not relate them. The declaration order in `pyproject.toml` plays no part.
3. Runs `alembic upgrade head` for each, records the revision in `splent_migrations` and moves the feature to `migrated`. A feature without a `models` module, such as `admin` or `phpmyadmin`, is skipped silently.
4. Moves a declared feature that ships no migrations to `migrated` too, since it has nothing to apply.
5. Retries the features that failed, with `retrying <features> now that the rest has migrated`, as long as each pass applies something.
6. Reports what still fails when nothing else can move, and exits 1 with `Error: Migration upgrade failed for: <features>`.

The UVL order covers only the declared dependencies and the refinements. A migration may add a foreign key onto the table of a feature it does not depend on in the UVL (`slider` and `partners` both reference `media_item`), and on a fresh database it can run first and fail, hence the retry. [`db:reset`](/cli/database/reset) and `db:migrate` use the same order without it.

### Two replicas at once
{: #two-replicas-at-once }

The whole upgrade holds a named lock of the database server (`GET_LOCK('splent_migrate:<database>')` on MariaDB), so two replicas that start together never run the same migration at once. The second says `another db:upgrade is migrating this database, waiting for it (lock splent_migrate:<database>)...`, waits, and then finds nothing to apply. `--fresh-marker` is decided under that lock and before anything is migrated, so only the replica that migrates an empty database finds it empty, and only that one seeds it.

When the lock is not released within `--lock-timeout`, nothing is migrated and the command exits 1.

```
Error: Another db:upgrade held the migration lock splent_migrate:<database> for more than 600s. Nothing was migrated. If no other replica or command is migrating, the lock belongs to a connection that is still open: find it with SELECT IS_USED_LOCK('splent_migrate:<database>') and SHOW PROCESSLIST.
```

A database server without named locks, such as the SQLite some tests use, runs the upgrade without one.

## Special cases

- **One feature that ships no migrations.** `db:upgrade <feature>` prints `<feature> has no migrations, nothing to apply.` and exits 0.
- **The database is at a revision the files do not contain**, usually after pinning an older version of a feature. The error says so and lists the ways out, `splent feature:unlock <feature>`, `splent db:rollback <feature> --to-base` and `splent db:reset`.
- **An unreadable `pyproject.toml`** (invalid TOML, a feature list that is not a list, one package with two versions) stops it with `Error: Cannot read the features of <product>/pyproject.toml: <reason>`.

---

## A migration that needs a decision

`auth0002_role` of `splent_feature_auth` adds the `role` column to `user`, and needs to know which role the accounts already there get. You meet it on a database that holds accounts and has not applied `auth0002_role` yet, when a product upgrades auth from a version older than v1.7.0, as in [`feature:upgrade`](/cli/feature/upgrade).

New accounts get the role `user`. The existing ones get the role `AUTH_MIGRATION_LEGACY_ROLE` names, since only the operator knows the right one. It is empty by default.

| Accounts in `user` | `AUTH_MIGRATION_LEGACY_ROLE` empty | Set to `admin`, `staff` or `user` |
|--------------------|------------------------------------|-----------------------------------|
| None | Nothing to backfill | Nothing to backfill |
| One | It gets `admin` | It gets that role |
| Several | The migration stops before touching the table | They all get that role |

With several accounts and the variable empty, the migration stops before any DDL, so the table is never left half migrated (MariaDB cannot roll back an added column), and `db:upgrade` shows its message.

```
auth0002_role found 3 existing accounts and AUTH_MIGRATION_LEGACY_ROLE is empty, so it does not know which role they get. Declare AUTH_MIGRATION_LEGACY_ROLE in the product's [tool.splent.config], as "user" if people can sign up on their own or "admin" to keep every existing account as an administrator. Then bring it into the environment this migration reads. In development run splent product:env --merge --dev and then splent db:upgrade again. In production splent product:build writes it to deploy/.env.example, splent product:deploy brings it into deploy/.env, and the container applies the migration when it starts. With user, promote your staff afterwards with splent feature:auth set-role <email> admin.
```

The migration reads the variable from the environment, which the CLI takes from the product's `docker/.env` (`deploy/.env` while the product is deployed). A value in `[tool.splent.config]` reaches those files only through the merge, so declaring it is not enough on its own. See [Merge flow](/foundations/sources-of-truth/env-files#merge-flow).

### In development

Declare the variable, merge it into `docker/.env`, then migrate again.

```toml
[tool.splent.config]
AUTH_MIGRATION_LEGACY_ROLE = "user"
```

```
splent product:env --merge --dev
splent db:upgrade
splent feature:auth set-role admin@example.com admin
```

`db:upgrade` reads `docker/.env` each time it runs, so the migration needs no restart. Restart with [`product:restart`](/cli/product/restart) only if the running app must see the value too.

### In production

The production container applies the migrations when it starts, with the settings of `deploy/.env`.

1. Declare the variable in `[tool.splent.config]`, as above.
2. Rebuild with [`product:build`](/cli/product/build), so `deploy/.env.example` carries it.
3. Deploy again with [`product:deploy`](/cli/product/deploy), which brings the new key into `deploy/.env`.

On a host that runs the bundle without SPLENT, pull the rebuilt bundle and add the key to `deploy/.env` by hand. Typing the value only into `deploy/.env` works on that host, since the deploy [keeps a value you changed](/cli/product/deploy#environment-sync-strategy), but no template carries it to another host.

### Which role

Choose `user` when strangers can create accounts (a product with the signup feature), so none of them becomes an administrator, and promote your staff with `set-role` once the column exists. Choose `admin` to keep every existing account as an administrator. Any other value is refused with the same advice. The migration prints how many accounts it backfilled (`auth0002_role: 3 existing user(s) backfilled to role 'user'.`), and `splent feature:auth list-users` shows them. Only this migration reads the variable, so changing it later changes nothing.

---

## The login throttle table

`auth0003_throttle`, part of auth v1.19.0 and later, creates `auth_throttle_failure`, where the login form and the API token endpoint count failed logins for every worker together. It needs no decision. Until it runs, logins keep working and each worker counts on its own, with a log warning that ends `Run splent db:upgrade.` In production the container applies it when it starts. See [Failed logins](/cli/product/deploy#failed-logins).

---

## Requirements

- `SPLENT_APP` set, and a reachable database.
- Migration scripts in `migrations/versions/`.
