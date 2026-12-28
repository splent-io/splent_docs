---
layout: default
title: Doctor
command: doctor
parent: SPLENT CLI
permalink: /cli/doctor
nav_order: 22
---

# doctor
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`doctor` runs every diagnostic check of the workspace and sums them up. Run it when something is broken and you do not know where to start. To check that a product is valid before you deploy it, use [`product:validate`](/cli/product/validate).

```bash
splent doctor
```

Each check prints its full output where the `…` are.

```
  SPLENT Doctor

  ── Environment ──

  check:env

  [✔] Python 3.13.12
  [✔] WORKING_DIR = /workspace
  [✔] .env file found
  [✔] SPLENT_APP = my_first_app
  …

  check:pyproject
  …

  ── Product ──
  …

  ── Services ──
  …

  ── Credentials ──
  …

  ── Summary ──
  Passed: 11

  All checks passed.
```

A failed check does not stop the others. It exits 0 when every check passes and 1 when any fails.

---

## What it runs

| Section | Check | What it looks at |
|---------|-------|------------------|
| Environment | [`check:env`](/cli/check/env) | Python, environment variables, CLI and framework versions |
| Environment | [`check:pyproject`](/cli/check/pyproject) | The product's `pyproject.toml`, its dependencies and UVL |
| Environment | [`check:docker`](/cli/check/docker) | The Docker binary, Compose and the daemon |
| Environment | [`check:infra`](/cli/check/infra) | Ports, services, networks and images |
| Product | [`check:product`](/cli/check/product) | Static links, env vars, symlinks, config overwrites and stale contracts |
| Product | [`check:features`](/cli/check/features) | The feature cache, symlinks and install state |
| Product | [`feature:status`](/cli/feature/status) | The lifecycle state of each feature |
| Services | [`product:containers`](/cli/product/containers) | The containers of the product and its features |
| Services | [`db:status`](/cli/database/status) | The migration state of each feature |
| Credentials | [`check:forge`](/cli/check/github) | Credentials and API access on every host |
| Credentials | [`check:pypi`](/cli/check/pypi) | PyPI credentials and token format |

A check that waits for input nobody gives counts as failed and shows `aborted (no input)`.

{: .note }
> When `WORKING_DIR` or `SPLENT_APP` is unset, or names a folder that does not exist, `doctor` warns at the top. Fix that first, because most checks depend on them.

---

## Reference

| Option | Description |
|--------|-------------|
| `--fast` | Skip the checks that need the network or the database, `db:status`, `check:forge` and `check:pypi`. They show `(skipped)` |
