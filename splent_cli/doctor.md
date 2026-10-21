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

Runs the workspace's diagnostic checks in one go and sums them up. Run it when something is broken. It never prompts and never writes.

---

## Example

```bash
splent doctor
splent doctor --fast    # skip network and database checks
```

Abridged. Each check prints its own full output where the `…` are.

```
  SPLENT Doctor

  ── Environment ──

  check:env

  [✔] Python 3.13.12
  [✔] WORKING_DIR = /workspace
  [✔] .env file found
  [✔] SPLENT_APP = my_first_app
  [✔] SPLENT_ENV = dev
  [✔] CLI 1.36.0 / Framework 1.20.0 — compatible
  [✔] SPLENT_FORGE_TOKEN set (git.splent.io)
  [✔] PyPI token set (TWINE_PASSWORD)

  check:pyproject
  …

  check:docker
  …

  check:infra
  …

  ── Product ──
  …

  ── Services ──
  …

  ── Credentials ──

  check:forge

git.splent.io Credentials Check

[✔] SPLENT_FORGE_USER = splent-dev
…
Credentials for git.splent.io OK.

  check:pypi
  …

  ── Summary ──
  Passed: 11

  All checks passed.
```

It exits 0 when every check passes and 1 otherwise.

## Options

| Option | Description |
|--------|-------------|
| `--fast` | Skip the slow checks, `check:forge`, `check:pypi` and `db:status`. They print `(skipped)`, and the summary adds `Skipped: 3`. |

---

## What it runs

Eleven standalone commands in four sections, each printing its own output under its name. A check that exits non zero or stops with an error counts as failed, and doctor goes on. A check that waits for input prints `aborted (no input)`. Before the first section, doctor warns once when `WORKING_DIR` or `SPLENT_APP` is unset or points to a missing directory, since nearly every check resolves its paths from them.

| Section | Command | What it checks |
|---------|---------|----------------|
| Environment | [`check:env`](/cli/check/env) | Python, env vars, CLI and framework versions |
| Environment | [`check:pyproject`](/cli/check/pyproject) | pyproject.toml parsing, dependencies, UVL |
| Environment | [`check:docker`](/cli/check/docker) | Docker binary, Compose, daemon |
| Environment | [`check:infra`](/cli/check/infra) | Docker infrastructure (ports, services, networks) |
| Product | [`check:product`](/cli/check/product) | Static links, env vars, symlinks, config overwrites |
| Product | [`check:features`](/cli/check/features) | Feature cache, symlinks, install state |
| Product | [`feature:status`](/cli/feature/status) | Lifecycle state of each feature |
| Services | [`product:containers`](/cli/product/containers) | Docker containers of the product and its features |
| Services | [`db:status`](/cli/database/status) | Migration status of each feature |
| Credentials | [`check:forge`](/cli/check/github) | Forge credentials and API access, skipped with `--fast` |
| Credentials | [`check:pypi`](/cli/check/pypi) | PyPI credentials and token format, skipped with `--fast` |

[`check:product`](/cli/check/product#stale-contracts) reports stale feature contracts with the hint `splent feature:contract <feature> --write`.

## doctor vs product:validate

| Command | Question |
|---------|----------|
| `splent doctor` | Is my **environment** healthy? Python, Docker, credentials, symlinks |
| [`splent product:validate`](/cli/product/validate) | Is my **product** valid? UVL satisfiability, contracts, imports, collisions between refiners |

Run `doctor` when something is broken, and `product:validate` before deploying.
