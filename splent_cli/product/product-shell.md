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

`product:shell` opens a shell in your product's web container, or runs one command there.

| You want | Run |
|----------|-----|
| A shell, `bash` or else `sh` | `splent product:shell` |
| One command | `splent product:shell --cmd "splent db:status"` |
| Another container of the product | `splent product:shell --service my_first_app_db` |
| The web container in production | `splent product:shell --prod` |

`--cmd` exits with the command's exit code and works without a terminal, as in a pipe or CI.

`--prod` opens the web container of `<product>_prod`, or the one [`product:deploy`](/cli/product/deploy) started when that is the one running. `--service` does not reach a deployment. For its other containers, run `docker exec -it <container> bash`.

---

## Reference

| Option | Description |
|--------|-------------|
| `--dev` | Use the development Compose file |
| `--prod` | Use the production Compose file |
| `--service NAME` | Open the shell in this Compose service |
| `--cmd CMD` | Run `CMD` with `sh -c` and exit with its code |

Without `--dev` or `--prod` it uses `SPLENT_ENV`, and `dev` when that is unset. It needs a selected product (`SPLENT_APP`) and Docker running.

The web container is the service `<product>_web` (dev) or `<product>_web_deploy` (prod). In dev, when no service has that name, it is the container that mounts `/workspace`.

| Error | What to do |
|-------|------------|
| `No docker-compose file found for <product> (<env>).` | The product has no `docker-compose.<env>.yml` or `docker-compose.yml`. Check its `docker/` folder |
| `No running containers found for <product> (<env>).` | Start it with `splent product:up --<env>` |

Both exit 1.
