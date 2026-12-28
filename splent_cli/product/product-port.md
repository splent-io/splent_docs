---
layout: default
title: product:port
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/port
nav_order: 8
---

# product:port
{: .no_toc }

`product:port` prints the URL where your product is running, with the port Docker published.

```bash
splent product:port
```

```
  Product:  my_first_app
  Env:      dev
  Port:     5591 -> 5000

  URL: http://localhost:5591
```

The host is `10.10.10.10` when the workspace has a `.vagrant` folder, and `localhost` otherwise.

---

## Reference

| Option | Description |
|--------|-------------|
| `--env dev\|prod` | The environment to inspect. Default, `SPLENT_ENV` in `<product>/docker/.env`, or `dev` |

It needs a selected product (`SPLENT_APP`). It looks for the web service, `<product>_web` or `<product>_web_deploy`, in `docker-compose.<env>.yml` or `docker-compose.yml`. When there is none, it takes the first service whose name contains the product name.

| Error | What to do |
|-------|------------|
| `Missing <workspace>/<product>/docker/.env` | Generate it with `splent product:env --generate --all --dev` and `--merge` |
| `Container '<name>' not running or has no published ports.` | Start the product with `splent product:up` |
| `Container '<name>' publishes ... but none maps to the app port 5000.` | Publish the app port in the compose file |
