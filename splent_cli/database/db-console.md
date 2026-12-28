---
layout: default
title: db:console
parent: Database
grand_parent: SPLENT CLI
permalink: /cli/database/console
nav_order: 6
---

# db:console
{: .no_toc }

`db:console` opens an interactive MariaDB console on the selected product's database, with the credentials of the product's environment.

```bash
splent db:console
```

It reads `MARIADB_HOSTNAME`, `MARIADB_USER`, `MARIADB_PASSWORD` and `MARIADB_DATABASE` from the product's `docker/.env`, or from `deploy/.env` while production is deployed. See [Precedence in the CLI](/foundations/sources-of-truth/env-files#precedence-in-the-cli).

The password travels in `MYSQL_PWD`, so it never shows on the command line or in the process list.

---

## Fixing what it reports

| Message | What to do |
|---------|------------|
| `No product selected. Run: splent product:select <name>` | Select a product. Exit 1 |
| `❌ Missing required environment variables:` and the list | Run `splent product:env --merge --dev` to bring them into `docker/.env` |
| `❌ Could not open the MariaDB console (mariadb exited N).` | The database is down or unreachable. Start it with `splent product:up` |
| `'mysql' is required but was not found on PATH.` | Neither `mariadb` nor `mysql` is installed where the command runs. Install the `mariadb-client` package. The CLI and production images have it |
