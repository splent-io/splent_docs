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
2. Re-resolves the feature symlinks (`product:resolve` without `--force`), then compares the features declared in `pyproject.toml` with `pip list` inside the container and installs with `pip install -e` every declared feature that is not installed yet (an editable one from `/workspace/<feature>`, a pinned one from its symlink under `features/`). Nothing is uninstalled, and a feature that is installed but switched mode (editable to pinned or back) is not reinstalled; use `--full` for that. If any install fails, the restart is aborted.
3. **Restarts feature Docker containers** (nginx, redis, etc.) in UVL dependency order. Progress is shown per feature.
   ```
       ⏳ redis ✓
       ⏳ nginx ✓
   ```
4. Kills running Flask/watchmedo/gunicorn processes
5. Loads the current `docker/.env` file into the process environment
6. Re-runs the start script, `scripts/05_0_start_app_dev.sh` in dev. With `--prod`, it restarts the production container's app with `scripts/05_1_start_app_prod.sh`.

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
