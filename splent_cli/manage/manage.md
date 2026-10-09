---
layout: default
title: Manage
parent: SPLENT CLI
has_children: true
permalink: /cli/manage
nav_order: 0
---

# Manage the CLI environment
{: .no_toc }

Everything in the SPLENT CLI `Makefile`, the host-side targets that prepare your
`.env`, start the Docker container, and drop you into the CLI shell.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

## What "Manage" covers

These commands run **on the host machine**, *before* you are inside the
container. They are plain `make` targets (not `splent` subcommands) and they
exist to make the environment correct and reproducible.

- **Generate & repair** the workspace `.env`.
- **Validate** it (no duplicate, malformed, or stale entries).
- **Start / rebuild** the Docker container.
- **Enter** the running CLI shell.

> Inside the container you use `splent …` commands (features, products,
> database, …). Out here you use `make …`. This page is only about the latter.

---

## The Makefile layout

The CLI repo ships a small root `Makefile` that includes two files.

| File | Responsibility |
|------|----------------|
| `makefiles/Makefile.setup` | `.env` generation/repair/validation + Docker lifecycle |
| `makefiles/Makefile.cli`   | shortcuts to enter the running container |

Run `make` with no arguments (or `make help`) to list every target.

```
make help
```

---

## The environment model

Almost everything `make` does revolves around one file, the **workspace `.env`**.

### Where the `.env` lives

```
splent_workspace/
├── .env              ← the real file (git-ignored, host-specific)
├── splent_cli/
│   ├── .env.example  ← the committed template ("the egg")
│   ├── Makefile
│   └── scripts/
├── splent_framework/
└── <your products>/
```

The `.env` sits at the **workspace root**, one level above `splent_cli/`. It is
created by copying the committed `splent_cli/.env.example` template, so there is
**no chicken-and-egg problem**. Generating it never depends on anything that
needs the container or the `.env` itself.

### The variables

| Variable | Set by | Purpose |
|----------|--------|---------|
| `WORKING_DIR` | template | Workspace path **inside** the container, always `/workspace`. |
| `SPLENT_HOST_PROJECT_DIR` | `fix-workdir` | Real **host** path of the workspace. Used so product containers (docker-in-docker) bind-mount the correct host folder. |
| `SPLENT_APP` | `splent product:select` | The active product. Absent = *detached mode*. |
| `SPLENT_ENV` | `splent product:up` / `splent product:deploy` | Target environment (`dev` / `prod`). Those commands write it into the product's `docker/.env`, which the CLI loads whenever a product is selected. Optional here, defaults to `dev`. |
| `SPLENT_FORGE_USER` / `SPLENT_FORGE_TOKEN` | you, or `splent env:set forge` | Credentials for cloning/releasing features over HTTPS. `SPLENT_FORGE_TOKEN` falls back to `GITHUB_TOKEN`, and `SPLENT_FORGE_USER` to `GITHUB_USER`, when unset. |
| `SPLENT_FORGE_HOST`, `SPLENT_FORGE_SSH_HOST`, `SPLENT_FORGE_SSH_PORT`, `SPLENT_FORGE_API` | you (optional) | Which git forge hosts the features. Empty means `git.splent.io` (SSH on port 2223). Set them to use another Forgejo, Gitea or `github.com`. |
| `TWINE_USERNAME` / `TWINE_PASSWORD` | you | PyPI credentials for publishing. |

{: .note }
> `WORKING_DIR` is the path *inside* the container; `SPLENT_HOST_PROJECT_DIR` is
> the *host* path that gets mounted there. They describe the same folder from two
> sides. Keeping them consistent is what [`fix-workdir`](/cli/manage/fix-workdir)
> guarantees.

### The shell prompt reflects the `.env`

Once inside the container, the prompt tells you the product state at a glance.

| Prompt | Meaning |
|--------|---------|
| <span style="color:#8a8a8a">`(detached)`</span> `/workspace$` | No `SPLENT_APP`, no product selected. |
| <span style="color:#2ea043">`(my_product)`</span> `/workspace$` | `SPLENT_APP=my_product` and the folder exists. |
| <span style="color:#d29922">`(my_product?)`</span> `/workspace$` | `SPLENT_APP` is set but the folder is **missing**, a *dangling* product. Run [`make fix-app`](/cli/manage/fix-app). |

---

## Pre-flight validation that always runs

Every lifecycle target runs `scripts/preflight_cli.sh` before it starts or enters anything. `make docker-up`, `make setup` and `make setup-rebuild` first run [`env-prepare`](/cli/manage/env-prepare), which creates or repairs the `.env`, and only then the pre-flight. `make cli` and `make preflight` run the pre-flight directly. It makes the following checks, in order.

1. Docker is installed.
2. The Docker daemon is reachable without `sudo`.
3. Docker Compose v2 is available.
4. `~/.gitconfig` and `~/.ssh` are sane for bind-mounting.
5. **The workspace `.env`**. Duplicate/overlapping/malformed keys, a stale
   `SPLENT_HOST_PROJECT_DIR`, a dangling `SPLENT_APP`, and drift from the
   template. *(This is the same logic as [`make env-check`](/cli/manage/env-check),
   embedded into the pre-flight, a single source of truth.)*
6. The container exists, is running, and has the Docker socket mounted
   *(only when checking a specific container)*.

A **hard** problem (duplicate/malformed keys) stops the run; a
**recoverable** one (stale host path, dangling product) only warns and points
you at the repair command. A **missing** `.env` is not a problem here.
During `make setup`, `make docker-up` and `make setup-rebuild` it never comes
up, because `env-prepare` has already created the file. Only `make preflight`
and `make cli` can meet a workspace with no `.env`. Then the pre-flight prints
`• .env not created yet (make setup creates it from .env.example)` and carries
on. (Run on its own, [`make env-check`](/cli/manage/env-check) still fails on
a missing `.env`.)

{: .highlight }
The pre-flight runs twice during `make setup`, once **before** starting the
container (full output) and once **after**, to verify the container itself. The
second pass runs in quiet mode. It re-validates everything but only prints
problems, so you never see the same green checks twice.

---

## Targets at a glance

### Lifecycle

| Target | What it does |
|--------|--------------|
| [`make setup`](/cli/manage/setup) | Full setup (ensure+validate `.env`, start Docker, enter the CLI). |
| [`make setup-rebuild`](/cli/manage/setup-rebuild) | Tear down, rebuild images from scratch, re-enter. |
| [`make docker-up`](/cli/manage/docker-up) | Ensure `.env`, then start the container. |
| [`make cli`](/cli/manage/cli) | Enter the running container (day-to-day shortcut). |
| [`make help`](/cli/manage/help) | List every target. |

{: .warning }
> **Only one target is destructive.** [`make setup-rebuild`](/cli/manage/setup-rebuild)
> deletes volumes and prunes Docker images. It **asks for confirmation first** and
> refuses to run unattended without `FORCE=1`. Every other target is safe. The
> `.env` repairs preserve all your other keys, and nothing else removes data.

### `.env` management

| Target | What it does |
|--------|--------------|
| [`make env-prepare`](/cli/manage/env-prepare) | Create `.env` from the template and repair it. |
| [`make env-check`](/cli/manage/env-check) | Validate `.env` (duplicates, paths, dangling product). |
| [`make fix-workdir`](/cli/manage/fix-workdir) | Repair `SPLENT_HOST_PROJECT_DIR` / `WORKING_DIR`. |
| [`make fix-app`](/cli/manage/fix-app) | Clear a dangling `SPLENT_APP` (back to detached). |
| [`make fix-env`](/cli/manage/fix-env) | Repair workdir + app, then re-validate. |
| [`make preflight`](/cli/manage/preflight) | Run host pre-flight checks only. |

---

## Common workflows

**First time**.

```
make setup
```

**Day-to-day (container already built)**.

```
make cli
```

**You moved or renamed the workspace folder**.

```
make fix-workdir      # re-points SPLENT_HOST_PROJECT_DIR at the new path
```

**Your prompt shows `(something?)` in yellow**.

```
make fix-app          # clears the dangling product → detached
```

**Something feels off with the `.env`**.

```
make env-check        # tells you exactly what; then fix-workdir / fix-app / fix-env
```

**After major Docker or dependency changes**.

```
make setup-rebuild
```

---

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| `Container is bound to another workspace` | the container was created from another checkout, so its `/workspace` mount points at a different folder | [`make docker-up`](/cli/manage/docker-up), which recreates it bound to this workspace |
| Prompt shows `(name?)` in yellow | `SPLENT_APP` points to a missing folder | [`make fix-app`](/cli/manage/fix-app) |
| `Duplicate variable …` | a key is defined twice in `.env` | edit `.env`, keep one line, re-run [`make env-check`](/cli/manage/env-check) |
| `.env not found` | the workspace `.env` was never created | [`make env-prepare`](/cli/manage/env-prepare) |
| `Docker daemon is not responding` | Docker isn't running | start Docker, re-run [`make preflight`](/cli/manage/preflight) |
