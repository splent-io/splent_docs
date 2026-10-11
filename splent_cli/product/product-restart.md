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

Restart the active product's app without recreating containers (in prod, the web container is restarted), and wait until it answers.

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
3. **Reads `docker/.env` with bash**, the way the start script will. When bash cannot read it, the command stops before it restarts anything, so the running app keeps running.
   ```
     my_first_app/docker/.env cannot be read by bash, so the app would not start. Nothing was restarted.
       /workspace/my_first_app/docker/.env: line 4: syntax error near unexpected token `('
     Write it again with  splent product:env --merge --dev
   ```
4. **Restarts feature Docker containers** (nginx, redis, etc.) in the load order of `product:up` (UVL constraints, and each refiner after its base). Progress is shown per feature, without the `splent_feature_` prefix and with `@<version>` for a pinned feature. A feature that fails to restart is marked `✗`, with the last lines Compose printed, and the restart goes on. The command still ends with an error, even when the app comes up.
   ```
       ⏳ redis@v1.5.6 ✓
       ⏳ nginx ✓
   ```
5. Kills running Flask/watchmedo/gunicorn processes
6. Loads the current `docker/.env` file into the process environment
7. Re-runs the start script, `scripts/05_0_start_app_dev.sh`, detached inside the container
8. **Waits for the app to answer** on port 5000 inside the container, for up to 120 seconds

Feature containers are restarted first so that services like Redis or Nginx pick up configuration changes before Flask starts. Updated `.env` variables are picked up automatically. Files written by the CLI quote every value bash would misread (see [product:env](/cli/product/env#values-the-shell-would-misread-are-quoted)), and an older file with a bare `KEY=<SET>` is fixed by running `splent product:env --merge --dev` again.

The final `done.` means the app answers. Any HTTP status counts, a 500 included, since that is the application's own error and the browser shows it. When the app does not come up, the command says why, shows the end of what the start wrote to the container's log, and exits 1. An app that fails to import never stops on its own, because watchmedo starts Flask again every time it exits, so the command watches what the log gains after the restart and stops waiting at the first traceback.

```
  restarting my_first_app (dev)
  waiting for the app to answer...
  my_first_app (dev) did not start, the app failed to start.

    Traceback (most recent call last):
      File "/workspace/my_first_app/src/my_first_app/__init__.py", line 3, in <module>
        import missing_module
    ModuleNotFoundError: No module named 'missing_module'

  See the whole log with  docker exec 1a2b3c4d5e6f tail -n 100 /var/log/entrypoint.log
```

When nothing fails but nothing answers either, it gives up after 120 seconds with `the app did not answer within 120 s`. If the start could not even be launched in the container, it prints `Failed to start <product> (<env>).` and exits 1.

Only what the logs gain after the restart is read, so an old traceback from an earlier run does not count.

### With `--full`

1. Finds the product's web container
2. **Restarts feature Docker containers** in UVL dependency order (same as default). Symlinks are not re-resolved and no feature is reinstalled before this; the entrypoint does that
3. Kills running Flask/watchmedo/gunicorn processes
4. Loads the current `docker/.env` file into the process environment
5. Re-runs the full entrypoint (`entrypoint.dev.sh`)
6. Waits for the app to answer, for up to 10 minutes, since the entrypoint reinstalls the dependencies and compiles the assets first

This reinstalls dependencies, applies pending migrations, and restarts Flask. Use when you need a full re-setup without tearing down containers. A step of the entrypoint that fails (it prints `FAIL [<step>]`, a migration for instance) ends the wait at once, and the command shows the end of `/var/log/splent/entrypoint.log`, where the entrypoint writes its steps.

### With `--prod`

The command restarts the feature stacks and then the web container itself (`docker restart <container>`). The container's command is `entrypoint.prod.sh`, so the whole entrypoint runs again, migrations included, and gunicorn starts again as the container's main process. Killing gunicorn instead would stop the container. Nothing is pip-installed in prod, because the image carries its features. A feature change needs `product:build` and a redeploy. `--full` does the same in prod.

When `<product>_prod` has no web container, the running deployment container `<product>_web_deploy` is restarted, so `product:restart --prod` also reaches a deployment started with [`product:deploy`](/cli/product/deploy). Values in `deploy/.env` are read when a container is created, not when it restarts. If the restart fails, the command prints `Failed to restart <product> (prod).` and exits 1.

Then it waits, for up to 180 seconds, the start period of the image's healthcheck, until the app answers below 500. That is the bar the healthcheck sets and the one the [autodeploy](/foundations/continuous-delivery#automatic-deployment) agent rolls back on. It stops waiting as soon as the container stops or restarts again, and shows the last lines of `docker logs`.

```
  restarting my_first_app (prod) container
  waiting for the app to answer...
  my_first_app (prod) did not start, the container keeps restarting.

    ...
    alembic.util.exc.CommandError: Can't locate revision identified by '3f2a'

  See the whole log with  docker logs 1a2b3c4d5e6f
```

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
