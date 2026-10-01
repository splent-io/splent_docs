---
layout: default
title: "product:restart"
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/restart
nav_order: 4
---

# product:restart
{: .no_toc }

Restart the active product's Flask app without recreating containers.

---

## Usage

```
splent product:restart [--dev|--prod] [--full]
```

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Restart development server |
| `--prod` | Restart production server |
| `--full` | Re-run the full entrypoint (reinstall deps, migrations, etc.) |

If neither `--dev` nor `--prod` is given, `SPLENT_ENV` is used (defaults to `dev`). The command works on the product's own Compose project, `<product>_<env>`.

---

## How it works

### Default (no flags)

1. Finds the product's web container
2. Resolves symlinks and detects feature changes (new, removed, mode switches). Installs any changed features via `pip`.
3. **Restarts feature Docker containers** (nginx, redis, etc.) in UVL dependency order. Progress is shown per feature.
   ```
       ⏳ redis ✓
       ⏳ nginx ✓
   ```
4. Kills running Flask/watchmedo/gunicorn processes
5. Loads the current `docker/.env` file into the process environment
6. Re-runs the start script, `scripts/05_0_start_app_dev.sh`

{: .note }
> In prod mode the default path looks for `scripts/05_0_start_app_prod.sh`, which the product template does not generate (the production start script is `05_1_start_app_prod.sh`). Use `--prod --full` to restart a production container.

Feature containers are restarted first so that services like Redis or Nginx pick up configuration changes before Flask starts. Updated `.env` variables are picked up automatically.

### With `--full`

1. Finds the product's web container
2. **Restarts feature Docker containers** in UVL dependency order (same as default). Symlinks are not re-resolved and no feature is reinstalled before this; the entrypoint does that
3. Kills running Flask/watchmedo/gunicorn processes
4. Loads the current `docker/.env` file into the process environment
5. Re-runs the full entrypoint (`entrypoint.dev.sh` or `entrypoint.prod.sh`)

This reinstalls dependencies, applies pending migrations, and restarts Flask. Use when you need a full re-setup without tearing down containers.

---

## When to use it

- After editing feature code (if watchmedo didn't pick up the change)
- After changing `.env` variables (`product:env --merge`)
- After `feature:add` / `feature:attach` if the hot reload didn't work as expected

{: .note }
> `feature:add`, `feature:attach`, `feature:unlock`, `feature:remove`, and `feature:detach` already trigger a hot reload automatically. You only need `product:restart` if something didn't pick up correctly.

{: .warning }
> Do **not** use `--full` after `db:rollback`. The entrypoint re-runs `db:upgrade` which would re-apply the migrations you just rolled back.

---

## See also

- [product:run](/cli/product/run). Run the entrypoint (first time setup)
- [product:up](/cli/product/up). Start Docker containers
- [product:down](/cli/product/down). Stop Docker containers
