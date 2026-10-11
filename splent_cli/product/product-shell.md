---
layout: default
title: product:shell
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/shell
nav_order: 5
---

# product:shell
{: .no_toc }

Opens a shell in the active product's main container, or runs one command there. It opens `bash`, and `sh` when the container has no `bash`.

---

## Example

```bash
splent product:shell
splent product:shell --cmd "splent db:status"
splent product:shell --service my_first_app_db
```

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Use the development Compose file. |
| `--prod` | Use the production Compose file. |
| `--service NAME` | Open the shell in this Compose service instead of the main container. |
| `--cmd CMD` | Run `CMD` with `sh -c` and exit with its exit code, so a script or CI job sees a failure. It is never retried with another shell. |

Without `--dev` or `--prod` it uses `SPLENT_ENV`, and `dev` when that is unset.

---

## What it does

1. Checks that Docker is running and that the product has `docker-compose.<env>.yml` or `docker-compose.yml`.
2. Finds the main container in the Compose project `<product>_<env>` by its service, `<product>_web` (dev) or `<product>_web_deploy` (prod), or else the one with `/workspace` mounted.
3. Runs `bash` in it, and `sh` when docker exits 126 or 127, with `--service` too. Without a terminal (a pipe or CI) it runs without `-t`.

## Special cases

- **A deployment.** [`product:deploy`](/cli/product/deploy) runs the `<product>_deploy` project. With `--prod`, when `<product>_prod` has no web container running, the command uses the running `<product>_web_deploy` container. `--service` has no such fallback, so for another container of the deployment run `docker exec -it <container> bash`.
- **No compose file.** It prints `❌ No docker-compose file found for <product> (<env>).` and exits 1.
- **No container.** It prints `❌ No running containers found for <product> (<env>).` with `Run: splent product:up --<env>`, and exits 1.

## Requirements

- A selected product (`SPLENT_APP`) and Docker running.
