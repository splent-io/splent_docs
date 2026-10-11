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

Makes sure the workspace `.env` exists and is correct. [`make setup`](/cli/manage/setup) and [`make docker-up`](/cli/manage/docker-up) run it for you. Run it alone to create the `.env` of a fresh clone without starting Docker.

---

## Example

```
make env-prepare
```

---

## What it does

It runs two targets, in order.

1. [`fix-workdir`](/cli/manage/fix-workdir) creates `../.env` from the committed `splent_cli/.env.example` when it is missing, then sets `SPLENT_HOST_PROJECT_DIR` to the real host path and `WORKING_DIR` to `/workspace`.
2. [`fix-app`](/cli/manage/fix-app) clears `SPLENT_APP` when it names a product folder that does not exist.

The template is committed, so creating the file never depends on the container or on the `.env` itself. Every other key is kept. See [how the repairs write `.env`](/cli/manage#how-the-repairs-write-env).

## Special cases

- **Secrets.** It never fills in `SPLENT_FORGE_TOKEN` or `TWINE_PASSWORD`. Add them to `../.env` by hand, or run [`splent env:set forge`](/cli/env/set) and `splent env:set pypi` inside the container.

## See also

- [`make env-check`](/cli/manage/env-check) validates without changing anything.
- [`make fix-env`](/cli/manage/fix-env) repairs, then validates.
