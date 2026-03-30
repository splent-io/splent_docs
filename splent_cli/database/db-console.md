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

Open an interactive MariaDB console using the credentials from `.env`.

---

## Usage

```
splent db:console
```

---

## Description

Reads the database credentials (`MARIADB_USER`, `MARIADB_PASSWORD`, `MARIADB_HOSTNAME`, `MARIADB_DATABASE`) from the environment and opens a `mysql` interactive session directly. Useful for quick database inspection without needing to remember connection parameters.

---

## Requirements

- The database must be reachable.
- `mysql` client must be available in the container (`mariadb-client` installed in the CLI image).
