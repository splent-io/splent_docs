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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

The `make` targets of the CLI repository run on your host, before you are inside the container. They create and repair the workspace `.env`, start the CLI container and open its shell. Once inside, you use `splent` commands instead.

The first time, run this from `splent_cli/`.

```bash
make setup
```

```
🛠️  SPLENT fix-workdir

  [✔] SPLENT_HOST_PROJECT_DIR set to /home/me/splent_workspace
  ...

🩺 SPLENT CLI pre-flight

  [✔] Docker installed, Docker version 29.2.1, build a5c7197d72
  ...

✅ Pre-flight passed.

🐳 Starting containers...
🐳 Using UID=1000 GID=1000
🧠 Entering SPLENT CLI...
(detached) /workspace$
```

Every step is safe to run again. From then on, `make cli` is all you need.

---

## What `make setup` does

<figure class="splent-figure">
<svg viewBox="0 0 760 200" role="img" aria-labelledby="mg-fig-title">
  <title id="mg-fig-title">The steps of make setup</title>
  <defs>
    <marker id="mg-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="30" width="164" height="70" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="102" y="60" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">env-prepare</text>
  <text x="102" y="82" text-anchor="middle" font-size="12" fill="var(--fg-muted)">creates, repairs .env</text>

  <rect x="208" y="30" width="164" height="70" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="290" y="60" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Pre-flight</text>
  <text x="290" y="82" text-anchor="middle" font-size="12" fill="var(--fg-muted)">Docker, Compose, .env</text>

  <rect x="396" y="30" width="164" height="70" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="478" y="60" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">compose up -d</text>
  <text x="478" y="82" text-anchor="middle" font-size="12" fill="var(--fg-muted)">starts the container</text>

  <rect x="584" y="30" width="164" height="70" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="666" y="60" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">cli-enter</text>
  <text x="666" y="82" text-anchor="middle" font-size="12" fill="var(--fg-muted)">quiet check, shell</text>

  <line x1="186" y1="65" x2="204" y2="65" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mg-arrow)"/>
  <line x1="374" y1="65" x2="392" y2="65" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mg-arrow)"/>
  <line x1="562" y1="65" x2="580" y2="65" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mg-arrow)"/>

  <path d="M 20 116 v 8 H 560 v -8" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <text x="290" y="144" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">make docker-up</text>
  <path d="M 20 160 v 8 H 748 v -8" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <text x="384" y="188" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">make setup</text>
</svg>
<figcaption>make setup is make docker-up followed by cli-enter, so the shell opens on a correct .env and a checked container.</figcaption>
</figure>

Each step is a target you can also run alone.

| Target | What it does |
|--------|--------------|
| [`make setup`](/cli/manage/setup) | Prepares `.env`, starts Docker and enters the CLI |
| [`make setup-rebuild`](/cli/manage/setup-rebuild) | Tears down, rebuilds the images from scratch and enters. **Destructive, asks first** |
| [`make docker-up`](/cli/manage/docker-up) | Prepares `.env`, then starts the container |
| [`make cli`](/cli/manage/cli) | Enters the running container |
| [`make help`](/cli/manage/help) | Lists every target |
| [`make env-prepare`](/cli/manage/env-prepare) | Creates `.env` from the template and repairs it |
| [`make env-check`](/cli/manage/env-check) | Validates `.env` |
| [`make fix-workdir`](/cli/manage/fix-workdir) | Repairs `SPLENT_HOST_PROJECT_DIR` and `WORKING_DIR` |
| [`make fix-app`](/cli/manage/fix-app) | Clears a dangling `SPLENT_APP` |
| [`make fix-env`](/cli/manage/fix-env) | Repairs, then validates |
| [`make preflight`](/cli/manage/preflight) | Runs the host checks only |

Only `make setup-rebuild` removes data.

---

## Knowing which product is selected

Inside the container, the prompt tells you.

| Prompt | Meaning |
|--------|---------|
| <span style="color:#8a8a8a">`(detached)`</span> `/workspace$` | No product selected |
| <span style="color:#2ea043">`(my_product)`</span> `/workspace$` | `SPLENT_APP=my_product` and the folder exists |
| <span style="color:#d29922">`(my_product?)`</span> `/workspace$` | `SPLENT_APP` names a missing folder. Run [`make fix-app`](/cli/manage/fix-app) |

---

## The workspace `.env`

```
splent_workspace/
├── .env              ← the real file (git-ignored, host-specific)
├── splent_cli/
│   ├── .env.example  ← the committed template
│   ├── Makefile
│   └── scripts/
├── splent_framework/
└── <your products>/
```

It sits at the workspace root, one level above `splent_cli/`, and starts as a copy of the committed template.

| Variable | Set by | Purpose |
|----------|--------|---------|
| `WORKING_DIR` | template | The workspace inside the container, always `/workspace` |
| `SPLENT_HOST_PROJECT_DIR` | `fix-workdir` | The same folder on the host. Product containers bind-mount it through the Docker socket |
| `SPLENT_APP` | `splent product:select` | The selected product's name. Unset means detached mode. See [Another product for one command](/cli/product/select#another-product-for-one-command) |
| `SPLENT_APP_DIR` | `splent product:select` | The folder the selected product is checked out in, which need not be its name |
| `SPLENT_ENV` | `splent product:up`, `splent product:deploy` | `dev` or `prod`, written into the product's `docker/.env`, which the CLI loads while the product is selected. `dev` when unset |
| `SPLENT_FORGE_USER`, `SPLENT_FORGE_TOKEN` | you, or `splent env:set forge` | Your forge account, to clone and release over HTTPS. `GITHUB_USER` and `GITHUB_TOKEN` are read when they are unset |
| `SPLENT_FORGE_HOST`, `SPLENT_FORGE_SSH_HOST`, `SPLENT_FORGE_SSH_PORT`, `SPLENT_FORGE_API` | you, optional | The forge that hosts the features. Empty means `git.splent.io`, SSH on port 2223 |
| `TWINE_USERNAME`, `TWINE_PASSWORD` | you, or `splent env:set pypi` | PyPI credentials for publishing |

### How the repairs write `.env`
{: #how-the-repairs-write-env }

`env-prepare`, `fix-workdir`, `fix-app` and `fix-env` change only the keys they repair, indented and `export`-prefixed ones included, and keep every other line.

- They write through a temporary file next to `.env` and keep its mode, or its target's when `.env` is a symlink.
- A value with spaces or shell-special characters, such as a workspace under `my projects`, is written single-quoted. Docker Compose, python-dotenv and bash all read it literally.
- When you cannot read and write `.env`, they change nothing and exit 1.

```
Cannot read and write <path>, so it was left untouched.
Make it a regular file you own (for example: chmod 600 <path>), then re-run.
```

---

## The pre-flight

Every target that starts or enters the container first runs the host [pre-flight](/cli/manage/preflight). It checks Docker, Compose, your git and SSH setup and the `.env`. A duplicate or malformed key stops it. A stale host path or a dangling product only warns and names the repair.

---

## Fixing common problems

| Symptom | Run |
|---------|-----|
| You moved or renamed the workspace folder | [`make fix-workdir`](/cli/manage/fix-workdir) |
| The prompt shows `(name?)` in yellow | [`make fix-app`](/cli/manage/fix-app) |
| `Duplicate variable …` | Keep one line, then [`make env-check`](/cli/manage/env-check) |
| `.env not found` | [`make env-prepare`](/cli/manage/env-prepare) |
| `Container is bound to another workspace` | [`make docker-up`](/cli/manage/docker-up) recreates it for this workspace |
| `Docker daemon is not responding` | Start Docker, then [`make preflight`](/cli/manage/preflight) |
| The image is stale after Docker or dependency changes | [`make setup-rebuild`](/cli/manage/setup-rebuild) |
