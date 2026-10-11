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

Follows the logs of the active product's own containers, the Compose project `<product>_<env>`. Press `Ctrl+C` to stop.

---

## Example

```bash
splent product:logs
splent product:logs --tail 100 --no-follow
splent product:logs --service my_first_app_web
```

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Use the development Compose file. |
| `--prod` | Use the production Compose file. |
| `--tail N` | Lines to show from the end. Default 50. |
| `--no-follow` | Print the lines and exit. |
| `--service NAME` | Only this Compose service, such as `<product>_web` or `<product>_db`. |

Without `--dev` or `--prod` it uses `SPLENT_ENV`, and `dev` when that is unset.

Feature stacks are not included. Read them with `docker logs <container>`, and see [`product:containers`](/cli/product/containers) for the names. A deployment started with [`product:deploy`](/cli/product/deploy) is the `<product>_deploy` project, not `--prod`, so read it with `docker logs <product>_web_deploy`.
