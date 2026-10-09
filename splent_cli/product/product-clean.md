---
layout: default
title: product:clean
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/clean
nav_order: 10
---

# product:clean
{: .no_toc }

Nuclear reset. Stop all containers, wipe volumes (the database included), and clear uploads and logs. `splent --help` lists it as `DESTRUCTIVE: stop containers, wipe volumes and the DB, clear files.`

---

## Usage

```
splent product:clean [--dev] [--prod] [--yes]
```

### Options

| Option | Description |
|--------|-------------|
| `--dev` | Use the development Docker Compose file. |
| `--prod` | Use the production Docker Compose file. |
| `--yes` | Skip the confirmation prompt. |

If neither `--dev` nor `--prod` is given, `SPLENT_ENV` is used (defaults to `dev`).

---

## What it does

Executes three steps in order.

### 1. Docker Compose down --volumes

Runs `docker compose down -v` for the product itself (project `<product>_<env>`) and for every feature of the environment in `pyproject.toml` (`features` plus `features_<env>`) that has a Compose file. Feature stacks are addressed under this product's own project names, so a sibling product running the same feature keeps its volumes. All containers are stopped and all named volumes are deleted. This also deletes the database volume, so there is no separate database reset. The next start creates the database again and applies the migrations. With `--prod` this is the `product:up --prod` stack, `<product>_prod`. A deployment started with [`product:deploy`](/cli/product/deploy) runs under `<product>_deploy` and is not touched; stop it with `splent product:down --prod --v`.

A failed `down` prints `'docker compose down -v' failed (exit N), see the output above.` after the stack's name, and the remaining steps still run.

### 2. Clear uploads

Runs `splent clear:uploads` to empty the uploads directory. On failure it prints `clear:uploads exited with errors, uploads may not be cleared.`

### 3. Clear application log

Runs `splent clear:log` to truncate the application log file. On failure it prints `clear:log exited with errors, the log may not be cleared.`

`clear:uploads` and `clear:log` run with `SPLENT_ENV` set to the selected environment.

If any step fails, the command prints `<product> (<env>) was not fully cleaned; see the warnings above.` and exits 1.

---

### Example output

```
⚠️  This will completely wipe sample_splent_app (dev):
  - Stop all Docker containers and DELETE ALL VOLUMES/DATA, the database included (irreversible)
  - Clear uploads and application log

Continue? [y/N]: y

🐳 Stopping containers and removing volumes...
  🛑  sample_splent_app stopped and volumes removed.
  🛑  splent_io/splent_feature_redis@v1.5.6 stopped and volumes removed.

🗂️  Clearing uploads...
  ✔ Uploads cleared.

📋 Clearing application log...
  ✔ Log cleared.

✅ sample_splent_app (dev) fully cleaned. Run 'splent product:derive --dev' to start fresh.
```

In prod the last line reads `Run 'splent product:up --prod' and then 'splent product:run --prod' to start fresh.`

---

## When to use this

- After pulling breaking changes that require a clean database schema.
- When the environment has drifted and you need a guaranteed clean slate.
- Before running integration tests that require a pristine state.

{: .warning }
This command is irreversible. All data in Docker volumes and the database will be permanently deleted. Use `--yes` only in automated pipelines where you are certain this is the intended action.

---

## See also

- `product:derive --dev`. Bring the product back after a clean.
- `db:reset`. Reset only the database without touching Docker or files.
- `product:down`. Stop containers without removing volumes.
