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

Opens an interactive MariaDB console on the active product's database, with the credentials of its environment, so you never type the connection parameters.

---

## Example

```
splent db:console
```

---

## What it does

1. Reads `MARIADB_USER`, `MARIADB_PASSWORD`, `MARIADB_HOSTNAME` and `MARIADB_DATABASE` from the environment the CLI loads, the product's `docker/.env`, or `deploy/.env` while production is deployed. See [Precedence in the CLI](/foundations/sources-of-truth/env-files#precedence-in-the-cli).
2. Opens `mariadb`, or `mysql` when `mariadb` is not on the `PATH`, passing the password in `MYSQL_PWD` so it never shows on the command line or in the process list.

## Special cases

- **A variable is missing.** It lists the missing ones and points you at `splent product:env --merge --dev`.
- **The client fails.** It prints `❌ Could not open the MariaDB console (mariadb exited N).` (or `mysql exited N`), names the host and user it tried, suggests `splent product:up` and exits 1.

## Requirements

- An active product. Without one it prints `No product selected. Run: splent product:select <name>` and exits 1.
- A reachable database.
- The `mariadb` or `mysql` client where the command runs. The CLI image and the production image both install `mariadb-client`.
