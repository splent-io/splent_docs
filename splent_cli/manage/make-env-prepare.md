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

Ensure the workspace `.env` exists and is correct.

---

## Usage

```
make env-prepare
```

## What it does

`env-prepare` is exactly [`fix-workdir`](/cli/manage/fix-workdir) followed by
[`fix-app`](/cli/manage/fix-app).

1. **`fix-workdir`**. If `../.env` does not exist, it is created from the
   committed `splent_cli/.env.example` template; then `SPLENT_HOST_PROJECT_DIR`
   is set to the real host path and `WORKING_DIR` to `/workspace`.
2. **`fix-app`**. If `SPLENT_APP` points to a product folder that no longer
   exists, it is cleared (back to detached mode).

The result is a correct `.env`, **every time**, with no chicken-and-egg problem. The
template is committed to the repo, so creating the file never depends on the
container or on the `.env` itself.

## When to use

You normally never call it directly. [`make setup`](/cli/manage/setup) and
[`make docker-up`](/cli/manage/docker-up) run it for you. Call it on its own to
bootstrap a `.env` on a fresh clone without starting Docker.

{: .note }
`env-prepare` does **not** fill in your `SPLENT_FORGE_TOKEN` / `TWINE_PASSWORD`. Those
are secrets. Open `../.env` and add them by hand, or run
[`splent env:set forge`](/cli/env/set) and `splent env:set pypi` from inside
the container, which write exactly those variables.

## Related

- [`make env-check`](/cli/manage/env-check). Validate without changing anything.
- [`make fix-env`](/cli/manage/fix-env). Repair, then validate.
