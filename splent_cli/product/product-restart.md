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

Restarts the active product's app without recreating its containers, and waits until it answers. In prod it restarts the web container. Run it when a change was not picked up by the hot reload, or after changing `.env` variables.

{: .note }
> `feature:add`, `feature:attach`, `feature:unlock`, `feature:remove` and `feature:detach` reload the app themselves. Use `product:restart` when something was not picked up.

---

## Example

```bash
splent product:restart
splent product:restart --prod
```

It ends with `done.` once the app answers.

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Restart the development app. |
| `--prod` | Restart the production web container. |
| `--full` | Run the whole entrypoint again, which reinstalls dependencies and applies migrations. |

Without `--dev` or `--prod` it uses `SPLENT_ENV`, and `dev` when that is unset. It works on the Compose project `<product>_<env>`.

{: .warning }
> Do not use `--full` after `db:rollback`. The entrypoint runs `db:upgrade`, which applies the migrations you just rolled back.

---

## What it does

### Development

1. Finds the product's web container.
2. Resolves the feature links again (`product:resolve` without `--force`), and compares the features of the environment (`features` plus `features_<env>`, the env of `--dev` or `--prod` when given) with `pip list` in the container. It runs `pip install -e` for each one not installed, an editable one from `/workspace/<feature>` and a pinned one from its link in `features/`. Nothing is uninstalled, and a feature that switched between editable and pinned is not reinstalled, so use `--full` for that. A failed install aborts the restart.
3. Reads `docker/.env` with bash, as the start script will. When bash cannot read it, nothing is restarted and the running app keeps running.
   ```
     my_first_app/docker/.env cannot be read by bash, so the app would not start. Nothing was restarted.
       /workspace/my_first_app/docker/.env: line 4: syntax error near unexpected token `('
     Write it again with  splent product:env --merge --dev
   ```
4. Restarts the feature containers (a proxy, a cache and the like) in the load order of `product:up`, so they pick up their configuration before Flask starts. A failed one is marked `✗` with Compose's last lines, the restart goes on, and the command ends with an error even when the app comes up.
   ```
       ⏳ cache@v1.5.6 ✓
       ⏳ proxy ✓
   ```
5. Kills the running Flask, watchmedo and gunicorn processes.
6. Loads the current `docker/.env`, so changed variables are picked up. Files the CLI writes quote every value bash would misread (see [product:env](/cli/product/env#values-the-shell-would-misread-are-quoted)).
7. Runs `scripts/05_0_start_app_dev.sh`, detached, in the container.
8. Waits up to 120 seconds for the app to answer on port 5000 in the container. Any HTTP status counts, a 500 included, since that is the app's own error.

With `--full`, steps 2 and 3 are skipped, since the entrypoint reinstalls everything, and step 7 runs `entrypoint.dev.sh`. The wait is up to 10 minutes, because the entrypoint also compiles the assets. A step that prints `FAIL [<step>]`, a migration for instance, ends the wait at once, and the command shows the end of `/var/log/splent/entrypoint.log`.

### Production

1. Restarts the feature stacks.
2. Restarts the web container with `docker restart`. Its command is `entrypoint.prod.sh`, so the whole entrypoint runs again, migrations included, and gunicorn starts as the main process. When `<product>_prod` has no web container, it restarts the deployment's `<product>_web_deploy`, so a deployment started with [`product:deploy`](/cli/product/deploy) is reached too.
3. Waits up to 180 seconds, the start period of the image's healthcheck, until the app answers below 500, the bar a feature that [deploys the product](/foundations/continuous-delivery#automatic-deployment) can roll back on. It stops waiting as soon as the container stops or restarts again.

Nothing is pip-installed, because the image carries its features. A feature change needs `product:build` and a deploy. Values in `deploy/.env` are read when a container is created, not when it restarts. `--full` does the same as without it.

---

## When the app does not come up

The command says why, shows the end of what the start wrote, and exits 1. Only what the logs gained after the restart is read, so an old traceback does not count. In dev, watchmedo starts Flask again every time it exits, so the command stops waiting at the first traceback.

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

```
  restarting my_first_app (prod) container
  waiting for the app to answer...
  my_first_app (prod) did not start, the container keeps restarting.

    ...
    alembic.util.exc.CommandError: Can't locate revision identified by '3f2a'

  See the whole log with  docker logs 1a2b3c4d5e6f
```

## Special cases

- **Nothing fails and nothing answers.** It gives up after 120 seconds with `the app did not answer within 120 s`.
- **The start cannot be launched.** `Failed to start <product> (<env>).`, exit 1. In prod, `Failed to restart <product> (prod).`
- **No compose file.** `No docker-compose file found for <product> (<env>)`, exit 1.
- **No web container running.** `No running container found for <product> (<env>)`, exit 1.

## Requirements

- A selected product (`SPLENT_APP`) and Docker running.

## See also

- [`product:run`](/cli/product/run) runs the entrypoint the first time.
- [`product:up`](/cli/product/up) and [`product:down`](/cli/product/down) start and stop the containers.
