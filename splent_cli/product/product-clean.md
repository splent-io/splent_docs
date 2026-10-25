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

Resets the product completely. It stops its containers, deletes their volumes, the database included, and empties the protected uploads and the log. Use it when the environment has drifted, or a change needs a fresh database.

{: .warning }
This is irreversible. Every Docker volume of the product and its features is deleted. Use `--yes` only in pipelines where that is the intent.

---

## Example

```bash
splent product:clean
```

```
⚠️  This will completely wipe sample_splent_app (dev):
  - Stop all Docker containers and DELETE ALL VOLUMES/DATA, the database included (irreversible)
  - Empty the protected uploads and the application log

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

In prod the last line says `Run 'splent product:up --prod' and then 'splent product:run --prod' to start fresh.`

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Use the development Compose file. |
| `--prod` | Use the production Compose file. |
| `--yes` | Do not ask for confirmation. |

Without `--dev` or `--prod` it uses `SPLENT_ENV`, and `dev` when that is unset.

---

## What it does

1. **`docker compose down -v`** for the product (project `<product>_<env>`) and for every feature of the environment (`features` plus `features_<env>`) that has a Compose file. Feature stacks are addressed under this product's project names, so a sibling product running the same feature keeps its volumes. The next start creates the database again and applies the migrations.
2. **[`clear:uploads --yes`](/cli/clear/uploads)** empties the protected uploads, `PROTECTED_UPLOADS_DIR`, without asking again. With `--prod` the production web container is down by then, so nothing is deleted from the CLI container (see [Where it runs](/cli/clear/uploads#where-it-runs)).
3. **[`clear:log`](/cli/clear/log)** truncates the application log.

Steps 2 and 3 run with `SPLENT_ENV` set to the chosen environment. A failed step prints a warning and the next one still runs. The command then prints `<product> (<env>) was not fully cleaned; see the warnings above.` and exits 1.

```
'docker compose down -v' failed (exit N), see the output above.
clear:uploads exited with errors, uploads may not be cleared.
clear:log exited with errors, the log may not be cleared.
```

## Special cases

- **A deployment.** `--prod` cleans the `product:up --prod` stack, `<product>_prod`. A deployment started with [`product:deploy`](/cli/product/deploy) runs as `<product>_deploy` and is not touched. Stop it, volumes included, with `splent product:down --prod --v`.

## See also

- [`product:derive --dev`](/cli/product/derive) brings the product back.
- [`db:reset`](/cli/database/reset) resets only the database.
- [`product:down`](/cli/product/down) stops the containers and keeps the volumes.
