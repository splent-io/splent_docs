# Model Extension Migrations — RESOLVED

> Status: RESOLVED — March 2026

## The problem

`model_extender.py` injects mixin columns into SQLAlchemy models at runtime.
The question was: who owns the migration for those columns, and how do you
roll back when the refiner is uninstalled?

## The solution

**The refiner owns its own migrations with manual `ALTER TABLE` operations.**

The existing migration infrastructure already supports this:

### How it works

1. The refiner feature has its own `migrations/` directory with `env.py`:
   ```python
   from splent_framework.migrations.feature_env import run_feature_migrations

   FEATURE_NAME = "splent_feature_auth_2fa"
   FEATURE_TABLES = set()  # Empty — no autogenerate for shared tables

   run_feature_migrations(FEATURE_NAME, FEATURE_TABLES)
   ```

2. The refiner writes manual migrations:
   ```python
   # migrations/versions/001_add_totp_columns.py
   def upgrade():
       op.add_column("user", sa.Column("totp_secret", sa.String(32), nullable=True))
       op.add_column("user", sa.Column("totp_enabled", sa.Boolean, default=False))

   def downgrade():
       op.drop_column("user", "totp_enabled")
       op.drop_column("user", "totp_secret")
   ```

3. `db:upgrade` applies the refiner's migrations **after** the base feature's
   (guaranteed by UVL load order: `auth_2fa => auth`).

4. `db:rollback splent_feature_auth_2fa` runs the downgrade, removing the columns.

5. `feature:detach splent_feature_auth_2fa` is blocked if the feature state
   is `migrated` or `active` — the developer must rollback first.

### Why FEATURE_TABLES = set() is the key

- `FEATURE_TABLES = set()` means Alembic autogenerate **ignores all tables**
  for this feature. It won't try to generate migrations for the `user` table
  (which belongs to auth).
- The refiner's migrations are **manual** — the developer writes explicit
  `add_column` / `drop_column` operations.
- `db:migrate` for this feature detects no schema changes (empty tables set),
  generates an empty migration, and auto-removes it. Only manual migrations persist.
- `db:upgrade` still applies any existing migration files in `versions/`.

### What already existed and made this work

| Mechanism | How it helps |
|-----------|-------------|
| `FEATURE_TABLES` filter in `env.py` | Prevents cross-feature autogenerate interference |
| Per-feature Alembic version table (`alembic_<feature>`) | Each feature tracks its own revision independently |
| `splent_migrations` central table | Tracks which revision each feature is at |
| UVL-ordered migration application | Base feature migrates before refiner |
| `feature:detach` guard | Blocks uninstall if migrations are applied |
| `db:rollback <feature>` | Rolls back a specific feature's migrations |

### The lifecycle

```
1. Install auth_2fa (feature:attach)
2. db:upgrade → applies auth_2fa's manual migration (ADD COLUMN)
3. Feature state → "migrated"
4. Use the feature normally
5. Want to uninstall:
   a. db:rollback splent_feature_auth_2fa → runs downgrade (DROP COLUMN)
   b. Feature state → "installed"
   c. feature:detach splent_feature_auth_2fa → removes from product
```

### Convention for refiners that extend models

- Set `FEATURE_TABLES = set()` in `env.py` (never claim another feature's tables)
- Write migrations manually with explicit `op.add_column()` / `op.drop_column()`
- Never use `db:migrate` autogenerate for shared tables — it will correctly skip
- Always provide a `downgrade()` that cleanly reverses the changes
- The model mixin (used at runtime) and the migration (used at DB level) must declare the same columns
