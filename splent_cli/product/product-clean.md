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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:clean` stops your product's containers and deletes their volumes, the database included. It also empties the protected uploads and the application log.

{: .warning }
> This is irreversible. Every Docker volume of the product and its features is deleted.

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
  🛑  splent_io/splent_feature_cache@v1.5.6 stopped and volumes removed.

🗂️  Clearing uploads...
  ✔ Uploads cleared.

📋 Clearing application log...
  ✔ Log cleared.

✅ sample_splent_app (dev) fully cleaned. Run 'splent product:derive --dev' to start fresh.
```

The next start creates the database again and applies the migrations.

---

## What it cleans

| Step | Command |
|------|---------|
| Containers and volumes of the product and its features | `docker compose down -v` |
| The uploads in `PROTECTED_UPLOADS_DIR` | [`clear:uploads --yes`](/cli/clear/uploads) |
| The application log | [`clear:log`](/cli/clear/log) |

A sibling product running the same feature keeps its volumes. When a step fails, the command goes on with the next one, ends with `<product> (<env>) was not fully cleaned; see the warnings above.` and exits 1.

---

## Cleaning production

```bash
splent product:clean --prod
```

This cleans `<product>_prod`, the stack `product:up --prod` started. The uploads step deletes nothing here, because the web container is already down (see [Where it runs](/cli/clear/uploads#where-it-runs)).

A deployment started with [`product:deploy`](/cli/product/deploy) is not touched. Remove it and its volumes with `splent product:down --prod --v`.

---

## Reference

| Option | Description |
|--------|-------------|
| `--dev` | Use the development compose files |
| `--prod` | Use the production compose files |
| `--yes` | Do not ask for confirmation |

Without `--dev` or `--prod`, it uses `SPLENT_ENV`, and `dev` when that is unset. It needs a selected product (`SPLENT_APP`) and Docker running.

To reset only the database, use [`db:reset`](/cli/database/reset). To stop the containers and keep the volumes, use [`product:down`](/cli/product/down).
