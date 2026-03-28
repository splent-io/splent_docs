# Model Extension Migrations — Open Problem

> Status: UNRESOLVED — March 2026

## The problem

`model_extender.py` injects mixin columns into SQLAlchemy models at runtime,
but the migration system doesn't know about these columns.

### What happens today

1. `auth_2fa` declares `extends_models = [{target = "User", mixin = "User2FAMixin"}]`
2. At startup, `FeatureIntegrator` applies the mixin → `User` class gets `totp_secret` column
3. `db:migrate` detects a new column on `user` table → generates migration
4. **Problem**: The migration goes under `auth`'s Alembic branch (auth owns the table)
5. If `auth_2fa` is uninstalled, the column is orphaned — no DOWN migration

### What should happen

1. The refiner (`auth_2fa`) owns the migration for columns it adds
2. `db:migrate` generates the migration under `auth_2fa`'s branch, not `auth`'s
3. `feature:detach auth_2fa` runs the DOWN migration first (removes columns)
4. If the DB has the columns but `auth_2fa` is not installed, `db:status` warns

## Design options

### Option A — Refiner owns its migration branch

- `auth_2fa` has its own `migrations/` directory
- `MigrationManager` resolves: "this column belongs to auth_2fa because it's declared in `extends_models`"
- `db:migrate auth_2fa` generates: `ALTER TABLE user ADD COLUMN totp_secret`
- `feature:detach auth_2fa` runs: `db:rollback auth_2fa` → `ALTER TABLE user DROP COLUMN totp_secret`
- **Challenge**: Alembic needs to know the migration targets a different feature's table

### Option B — Synthetic migration in the base feature

- When `auth_2fa` is installed, generate a migration under `auth`'s branch
- Tag the migration as "owned by auth_2fa"
- On uninstall, generate a reverse migration also under `auth`'s branch
- **Challenge**: Pollutes auth's migration history with another feature's changes

### Option C — Separate migration table for extensions

- New table: `splent_model_extensions` tracking which columns were added by which refiner
- `db:migrate` generates extension migrations in a separate Alembic env
- `db:rollback-extension auth_2fa` reverses the columns
- **Challenge**: Another migration env to manage, more complexity

## Recommendation

Option A is the cleanest. The refiner owns everything about its extension,
including the migration. The `MigrationManager` needs to:

1. Accept that a migration can target a table owned by another feature
2. Order migrations: base feature first, then refiners (already guaranteed by UVL)
3. On rollback: roll back the refiner's migration before the base's
4. On detach: require `db:rollback refiner` before removing

## What works today (safely)

- Service override — no migration impact
- Template override — no migration impact
- Hook replacement — no migration impact
- Route addition — no migration impact
- **Model extension — NOT SAFE for production until this is resolved**

## Next steps

1. Implement Option A in `MigrationManager`
2. Add `db:rollback <feature>` command
3. Add pre-check in `feature:detach` that refuses if migrations are pending rollback
4. Test: install auth_2fa → migrate → use → uninstall → verify clean DB
