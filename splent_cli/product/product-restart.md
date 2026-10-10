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

Restart the active product's app without recreating containers (in prod, the web container is restarted).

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

If neither `--dev` nor `--prod` is given, `SPLENT_ENV` is used (defaults to `dev`). The command works on the product's own Compose project, `<product>_<env>`, and needs its compose file (`docker-compose.<env>.yml` or `docker-compose.yml`). Without one it prints `No docker-compose file found for <product> (<env>)` and exits 1. Docker must be installed and running. When no web container is running, it prints `No running container found for <product> (<env>)` and exits 1.

---

## How it works

### Default (no flags)

1. Finds the product's web container
2. Re-resolves the feature symlinks (`product:resolve` without `--force`), then compares the features of the environment being restarted (`features` plus `features_<env>`, where `<env>` comes from `--dev`/`--prod` when given, even if `SPLENT_ENV` says otherwise) with `pip list` inside the container. It installs with `pip install -e` every declared feature that is not installed yet (an editable one from `/workspace/<feature>`, a pinned one from its symlink under `features/`). Nothing is uninstalled, and a feature that is installed but switched mode (editable to pinned or back) is not reinstalled; use `--full` for that. If any install fails, the restart is aborted.
3. **Restarts feature Docker containers** (nginx, redis, etc.) in the load order of `product:up` (UVL constraints, and each refiner after its base). Progress is shown per feature, without the `splent_feature_` prefix and with `@<version>` for a pinned feature. A feature that fails to restart is marked `✗` and the restart goes on.
   ```
       ⏳ redis@v1.5.6 ✓
       ⏳ nginx ✓
   ```
4. Kills running Flask/watchmedo/gunicorn processes
5. Loads the current `docker/.env` file into the process environment
6. Re-runs the start script, `scripts/05_0_start_app_dev.sh`, detached inside the container

Feature containers are restarted first so that services like Redis or Nginx pick up configuration changes before Flask starts. Updated `.env` variables are picked up automatically. The final `done.` means the start script was launched, not that the app already answers. If it could not be launched, the command prints `Failed to start <product> (<env>).` and exits 1.

The start script runs after the product's `docker/.env` is sourced with bash, inside the container and after `done.` is printed. A line bash cannot read stops it there, and the app never starts. Files written by the CLI quote every value bash would misread (see [product:env](/cli/product/env#values-the-shell-would-misread-are-quoted)). An older file with a bare `KEY=<SET>` is fixed by running `splent product:env --merge --dev` again.

### With `--full`

1. Finds the product's web container
2. **Restarts feature Docker containers** in UVL dependency order (same as default). Symlinks are not re-resolved and no feature is reinstalled before this; the entrypoint does that
3. Kills running Flask/watchmedo/gunicorn processes
4. Loads the current `docker/.env` file into the process environment
5. Re-runs the full entrypoint (`entrypoint.dev.sh`)

This reinstalls dependencies, applies pending migrations, and restarts Flask. Use when you need a full re-setup without tearing down containers.

### With `--prod`

The command restarts the feature stacks and then the web container itself (`docker restart <container>`). The container's command is `entrypoint.prod.sh`, so the whole entrypoint runs again, migrations included, and gunicorn starts again as the container's main process. Killing gunicorn instead would stop the container. Nothing is pip-installed in prod, because the image carries its features. A feature change needs `product:build` and a redeploy. `--full` does the same in prod.

When `<product>_prod` has no web container, the running deployment container `<product>_web_deploy` is restarted, so `product:restart --prod` also reaches a deployment started with [`product:deploy`](/cli/product/deploy). Values in `.env.deploy` are read when a container is created, not when it restarts. If the restart fails, the command prints `Failed to restart <product> (prod).` and exits 1.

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
