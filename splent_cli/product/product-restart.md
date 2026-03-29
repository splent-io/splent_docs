---
layout: default
title: "product:restart"
parent: Working with products
grand_parent: SPLENT CLI
permalink: /cli/product/restart
nav_order: 26
---

# product:restart
{: .no_toc }

Restart the active product's Flask app without recreating containers.

---

## Usage

```
splent product:restart [--dev|--prod]
```

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Restart development server (default) |
| `--prod` | Restart production server |

---

## How it works

1. Finds the product's web container
2. Kills running Flask/watchmedo/gunicorn processes
3. Re-runs the entrypoint (`entrypoint.dev.sh` or `entrypoint.prod.sh`)

The container itself is not restarted — only the app process inside it. This is faster than `product:down` + `product:up` + `product:run`.

---

## When to use it

- After editing feature code (if watchmedo didn't pick up the change)
- After changing configuration or environment variables
- After `feature:edit` to reload a feature from a new location

{: .warning }
> Do **not** use after `db:rollback` — the entrypoint re-runs `db:upgrade` which would re-apply the migrations you just rolled back.

---

## See also

- [product:run](/cli/product/run) — run the entrypoint (first time setup)
- [product:up](/cli/product/up) — start Docker containers
- [product:down](/cli/product/down) — stop Docker containers
