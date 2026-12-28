---
layout: default
title: make env-prepare
parent: Manage
grand_parent: SPLENT CLI
permalink: /cli/manage/env-prepare
nav_order: 5
---

# make env-prepare
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`make env-prepare` creates the workspace `.env` when it is missing and repairs it. [`make setup`](/cli/manage/setup) and [`make docker-up`](/cli/manage/docker-up) run it for you.

```bash
make env-prepare
```

```
🛠️  SPLENT fix-workdir

  • Created .env from .env.example
  [✔] SPLENT_HOST_PROJECT_DIR set to /home/me/splent_workspace
  [✔] WORKING_DIR already correct (/workspace)

🛠️  SPLENT fix-app

  [✔] No product selected (already detached), nothing to fix
```

---

## What it runs

1. [`fix-workdir`](/cli/manage/fix-workdir) creates `../.env` from `splent_cli/.env.example` when it is missing. Then it sets `SPLENT_HOST_PROJECT_DIR` to the real host path and `WORKING_DIR` to `/workspace`.
2. [`fix-app`](/cli/manage/fix-app) clears `SPLENT_APP` when it names a product folder that does not exist.

Every other key is kept. See [how the repairs write `.env`](/cli/manage#how-the-repairs-write-env). To validate without changing anything, use [`make env-check`](/cli/manage/env-check). To repair and then validate, use [`make fix-env`](/cli/manage/fix-env).

---

## Adding your credentials

It never fills in `SPLENT_FORGE_TOKEN` or `TWINE_PASSWORD`. Add them to `../.env` by hand, or run [`env:set`](/cli/env/set) inside the container.

```bash
splent env:set forge
splent env:set pypi
```
