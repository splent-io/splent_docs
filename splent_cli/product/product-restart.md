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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:restart` restarts your product's app without recreating its containers, and waits until it answers. Run it when the hot reload missed a change, or after you change `docker/.env`.

```bash
splent product:restart
```

```
    ⏳ cache@v1.5.6 ✓
    ⏳ proxy ✓
  restarting my_first_app (dev)
  waiting for the app to answer...
  done.
```

| Command | Restarts | Waits up to |
|---------|----------|-------------|
| `splent product:restart` | The feature containers and Flask, with the current `docker/.env` | 120 seconds |
| `splent product:restart --full` | The same, running the whole entrypoint, which reinstalls dependencies, applies migrations and compiles the assets | 10 minutes |
| `splent product:restart --prod` | The feature containers and the production web container | 180 seconds |

`feature:add`, `feature:attach`, `feature:unlock`, `feature:remove` and `feature:detach` already reload the app.

{: .warning }
> Do not use `--full` after `db:rollback`. The entrypoint runs `db:upgrade`, which applies the migrations you just rolled back.

---

## In development

Without `--full`, it first links the features again and installs the ones that changed in `pyproject.toml`. Those are new features, pinned ones at another version, and ones that switched between editable and pinned. Nothing is uninstalled. When there are [dependency overrides](/cli/product/build#dockerrequirementsoverrides) and the image has uv, uv installs them.

Any HTTP status on port 5000 counts as an answer, a 500 included.

---

## In production

`--prod` restarts the web container of `<product>_prod`, or `<product>_web_deploy` when only the deployment runs. The whole production entrypoint runs again, migrations included. The app must answer below 500.

| You changed | Do |
|-------------|----|
| The features | `product:build` and a deploy. A restart installs nothing |
| A value in `deploy/.env` | [`product:deploy`](/cli/product/deploy). A restart does not read it |

`--full` changes nothing in production.

---

## When the app does not come up

The command says why, shows the end of the log and exits 1. In development it stops waiting at the first traceback, or at a step that prints `FAIL [<step>]`.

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

When bash cannot read `docker/.env`, nothing is restarted and the running app keeps running.

```
  my_first_app/docker/.env cannot be read by bash, so the app would not start. Nothing was restarted.
    /workspace/my_first_app/docker/.env: line 4: syntax error near unexpected token `('
  Write it again with  splent product:env --merge --dev
```

The file `product:env` writes [quotes the values bash would misread](/cli/product/env#values-the-shell-would-misread-are-quoted).

---

## Reference

| Option | Description |
|--------|-------------|
| `--dev` | Restart the development app |
| `--prod` | Restart the production web container |
| `--full` | Run the whole entrypoint again, in development |

Without `--dev` or `--prod`, it uses `SPLENT_ENV`, and `dev` when that is unset. It needs a selected product (`SPLENT_APP`) and Docker running.

| Message | What to do |
|---------|------------|
| `N feature(s) failed to install; aborting restart.` | Fix the install error shown above it |
| `The app is up, but N feature service(s) did not restart: <names>.` | Check those features' containers. Exits 1 |
| `the app did not answer within <N> s` | Look at the log the command names |
| `the container keeps restarting` | The production entrypoint fails. Look at `docker logs` |
| `Failed to start <product> (<env>).` | The start could not be launched in the container |
| `No docker-compose file found for <product> (<env>)` | The product has no compose file for that environment |
| `No running container found for <product> (<env>)` | Start it with [`product:up`](/cli/product/up) |
