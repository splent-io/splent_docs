---
layout: default
title: product:down
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/down
nav_order: 2
---

# product:down
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:down` stops your product and the stacks of its features. Other products' containers are never touched.

```bash
splent product:down
```

```
🛑  my_first_app: stopped successfully
🛑  splent_io/splent_feature_cache@v1.5.6: stopped successfully
🛑 Development environment stopped.
```

| Command | Stops |
|---------|-------|
| `splent product:down` | Production when it is running, development otherwise |
| `splent product:down --dev` | `<product>_dev` and the stacks of `features` and `features_dev` |
| `splent product:down --prod` | The deployment of [`product:deploy`](/cli/product/deploy) (`<product>_deploy`), and what `product:up --prod` started (`<product>_prod` and its feature stacks) |

---

## Removing the volumes

```bash
splent product:down --prod --v
```

```
Remove the volumes of the PRODUCTION deployment my_first_app_deploy and my_first_app_prod (database, uploads)?
```

`--v`, with two dashes, also removes the volumes of the product and its features, after that question.

{: .warning }
> This deletes the database and the uploads. Without `--dev` or `--prod`, `--v` applies to production when production is running, and the command says so first.

---

## Reference

| Option | Description |
|--------|-------------|
| `--dev` | Stop development |
| `--prod` | Stop production |
| `--v` | Also remove the volumes, after a confirmation |

| Message | Meaning |
|---------|---------|
| `<name>: 'docker compose down' failed (exit N).` | The other stacks are still stopped. The command ends with `N stack(s) did not stop: <names>.` and exits 1 |
| `No production stack found for <product>: ...` | Neither `deploy/docker-compose.yml` nor `docker/docker-compose.prod.yml` exists. Nothing is stopped |
| `⚠️ pyproject.toml not found.` | Only the product's own stack is stopped |

It needs a selected product (`SPLENT_APP`) and Docker running.
