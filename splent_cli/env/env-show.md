---
layout: default
title: env:show
parent: Environment
grand_parent: SPLENT CLI
permalink: /cli/env/show
nav_order: 2
---

# env:show
{: .no_toc }

Display the current `.env` variables and check which ones are loaded in the shell session.

---

## Usage

```
splent env:show
```

---

## Description

Reads all variables from the `.env` file and prints them in a formatted table. Sensitive values (tokens, passwords) are automatically masked. Each variable is marked as loaded or missing from the current shell environment.

### Example output

```
Variable               Value                  Shell
─────────────────────  ─────────────────────  ──────
SPLENT_APP             sample_splent_app      ✔
GITHUB_USER            davidromero            ✔
GITHUB_TOKEN           ghp_****...****        ✔
TWINE_PASSWORD         pypi-****...****       ✔
DB_PASSWORD            (hidden)               ✔
```
