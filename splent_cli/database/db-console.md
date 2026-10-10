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

Reads the database credentials (`MARIADB_USER`, `MARIADB_PASSWORD`, `MARIADB_HOSTNAME`, `MARIADB_DATABASE`) from the environment and opens a `mariadb` interactive session directly (`mysql` when `mariadb` is not on the `PATH`). Useful for quick database inspection without needing to remember connection parameters. With a product selected, the CLI loads those variables from `<product>/docker/.env`, or from `<product>/deploy/.env` while production is deployed (`<product>/docker/.env.deploy` for a deployment made before the deploy bundle that has not been moved yet). The workspace `.env` only fills in what the product file does not set, and a variable exported in your shell wins over both files.

`WORKING_DIR`, `SPLENT_APP` and `SPLENT_HOST_PROJECT_DIR` are the exception. They keep the value they already have, from your shell or the workspace `.env`, because a product `.env` carries the container's paths. Inside the CLI container your shell exports the workspace `.env` when you enter it, so there its values count as shell values.

The password is passed to the client in the `MYSQL_PWD` environment variable, as in db:dump and db:restore, so it never appears on the command line or in the process list.

If any of the four variables is missing, it lists them and points you at `splent product:env --merge --dev` to load the product's `.env`. If the client exits with an error, it prints `❌ Could not open the MariaDB console (mariadb exited N).` (or `mysql exited N`), tells you which host and user it tried, suggests `splent product:up` and exits 1.

---

## Requirements

- An active product (`SPLENT_APP`). Without one the command prints `No product selected. Run: splent product:select <name>` and exits 1.
- The database must be reachable.
- The `mariadb` client (or `mysql`) must be available where the command runs. `mariadb-client` is installed in the CLI image and in the production image.
