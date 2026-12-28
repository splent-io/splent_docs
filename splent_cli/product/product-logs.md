---
layout: default
title: product:logs
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/logs
nav_order: 7
---

# product:logs
{: .no_toc }

`product:logs` follows the logs of your product's own containers, the Compose project `<product>_<env>`. It needs a selected product (`SPLENT_APP`). Press `Ctrl+C` to stop.

```bash
splent product:logs
```

| You want | Use |
|----------|-----|
| The last lines, and exit | `splent product:logs --tail 100 --no-follow` |
| One container of the product | `splent product:logs --service my_first_app_web` |
| A feature's container | `docker logs <container>`, with the name [`product:containers`](/cli/product/containers) shows |
| A deployment started with [`product:deploy`](/cli/product/deploy) | `docker logs <product>_web_deploy` |

---

## Reference

| Option | Description |
|--------|-------------|
| `--dev` | Use the development Compose file |
| `--prod` | Use the production Compose file. It does not show a `product:deploy` deployment |
| `--tail N` | Lines to show from the end. Default 50 |
| `--no-follow` | Print the lines and exit |
| `--service NAME` | Only this Compose service, such as `<product>_web` or `<product>_db` |

Without `--dev` or `--prod` it uses `SPLENT_ENV`, and `dev` when that is unset. With no compose file for the environment it exits 1.
