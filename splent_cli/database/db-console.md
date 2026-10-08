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

Open an interactive MariaDB console using the credentials from the product's `docker/.env`.

---

## Usage

```
splent db:console
```

---

## Description

Reads the database credentials (`MARIADB_USER`, `MARIADB_PASSWORD`, `MARIADB_HOSTNAME`, `MARIADB_DATABASE`) from the environment and opens a `mysql` interactive session directly. With a product selected, the CLI loads those variables from `<product>/docker/.env`, or from `<product>/docker/.env.deploy` while production is deployed. The workspace `.env` only fills in what the product file does not set, and a variable exported in your shell wins over both files. Useful for quick database inspection without needing to remember connection parameters.

If any of the four variables is missing, it lists them and points you at `splent product:env --merge --dev` to load the product's `.env`. If `mysql` exits with an error, it tells you which host and user it tried and suggests `splent product:up`.

---

## Requirements

- An active product (`SPLENT_APP`).
- The database must be reachable.
- `mysql` client must be available in the container (`mariadb-client` installed in the CLI image).
