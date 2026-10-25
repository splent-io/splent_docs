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

The `make` targets of the CLI repository run on the host, before you are inside the container. They create and repair the workspace `.env`, start the CLI container and open its shell. Inside the container you use `splent` commands instead.
{: .fs-4 .fw-300 }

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

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

## Targets

The root `Makefile` includes `makefiles/Makefile.setup` (the `.env` and the Docker lifecycle) and `makefiles/Makefile.cli` (entering the container). `make` with no target lists them all.

| Target | What it does |
|--------|--------------|
| [`make setup`](/cli/manage/setup) | Prepares `.env`, starts Docker and enters the CLI |
| [`make setup-rebuild`](/cli/manage/setup-rebuild) | Tears down, rebuilds the images from scratch and re-enters. **Destructive, asks first** |
| [`make docker-up`](/cli/manage/docker-up) | Prepares `.env`, then starts the container |
| [`make cli`](/cli/manage/cli) | Enters the running container |
| [`make help`](/cli/manage/help) | Lists every target |
| [`make env-prepare`](/cli/manage/env-prepare) | Creates `.env` from the template and repairs it |
| [`make env-check`](/cli/manage/env-check) | Validates `.env` |
| [`make fix-workdir`](/cli/manage/fix-workdir) | Repairs `SPLENT_HOST_PROJECT_DIR` and `WORKING_DIR` |
| [`make fix-app`](/cli/manage/fix-app) | Clears a dangling `SPLENT_APP` |
| [`make fix-env`](/cli/manage/fix-env) | Repairs, then validates |
| [`make preflight`](/cli/manage/preflight) | Runs the host checks only |

Only `make setup-rebuild` removes data. The `.env` repairs keep every other key.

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

The `.env` sits at the workspace root, one level above `splent_cli/`. It is a copy of the committed template, so creating it never needs the container.

| Variable | Set by | Purpose |
|----------|--------|---------|
| `WORKING_DIR` | template | The workspace path inside the container, always `/workspace` |
| `SPLENT_HOST_PROJECT_DIR` | `fix-workdir` | The same folder on the host, which product containers bind-mount through the Docker socket |
| `SPLENT_APP` | `splent product:select` | The selected product, which every command uses unless it is given another one (`SPLENT_APP=<name> splent <command>`, see [Another product for one command](/cli/product/select#another-product-for-one-command)). Unset means detached mode |
| `SPLENT_ENV` | `splent product:up`, `splent product:deploy` | `dev` or `prod`. Those commands write it into the product's `docker/.env`, which the CLI loads while a product is selected. Optional here, `dev` by default |
| `SPLENT_FORGE_USER`, `SPLENT_FORGE_TOKEN` | you, or `splent env:set forge` | Credentials to clone and release features over HTTPS. When unset they fall back to `GITHUB_USER` and `GITHUB_TOKEN` |
| `SPLENT_FORGE_HOST`, `SPLENT_FORGE_SSH_HOST`, `SPLENT_FORGE_SSH_PORT`, `SPLENT_FORGE_API` | you, optional | The forge that hosts the features. Empty means `git.splent.io`, SSH on port 2223. Set them for another Forgejo, Gitea or `github.com` |
| `TWINE_USERNAME`, `TWINE_PASSWORD` | you | PyPI credentials for publishing |

Inside the container, the prompt shows the product state.

| Prompt | Meaning |
|--------|---------|
| <span style="color:#8a8a8a">`(detached)`</span> `/workspace$` | No product selected |
| <span style="color:#2ea043">`(my_product)`</span> `/workspace$` | `SPLENT_APP=my_product` and the folder exists |
| <span style="color:#d29922">`(my_product?)`</span> `/workspace$` | `SPLENT_APP` names a missing folder. Run [`make fix-app`](/cli/manage/fix-app) |

### How the repairs write `.env`
{: #how-the-repairs-write-env }

`env-prepare`, `fix-workdir`, `fix-app` and `fix-env` share these rules.

- They rewrite the file through a temporary file next to it and keep its mode (the target's mode when `.env` is a symlink).
- They match indented and `export`-prefixed definitions too.
- A value with spaces or shell-special characters, such as a workspace under `my projects`, is written single-quoted, which Docker Compose, python-dotenv and bash all read literally.
- When `.env` exists but you cannot read and write it, they change nothing and exit 1.
  ```
  Cannot read and write <path>, so it was left untouched.
  Make it a regular file you own (for example: chmod 600 <path>), then re-run.
  ```

---

## The pre-flight

Every lifecycle target runs `scripts/preflight_cli.sh` before it starts or enters anything. `docker-up`, `setup` and `setup-rebuild` run [`env-prepare`](/cli/manage/env-prepare) first. `cli` and `preflight` run the pre-flight directly.

1. Docker is installed.
2. The Docker daemon answers without `sudo`.
3. Docker Compose v2 is available.
4. `~/.gitconfig` and `~/.ssh` can be bind-mounted.
5. The workspace `.env`, with the checks of [`make env-check`](/cli/manage/env-check).
6. The container exists, runs and has the Docker socket mounted, when a container is checked.

A duplicate or malformed key stops the run. A stale host path or a dangling product only warns and names the repair. A missing `.env` prints `• .env not created yet (make setup creates it from .env.example)` and carries on, and only `make preflight` and `make cli` can meet it.

During `make setup` the pre-flight runs twice, in full before starting the container and quietly after it, printing only problems.

---

## Common situations

| Situation | Run |
|-----------|-----|
| First time | `make setup` |
| Day to day, container already built | `make cli` |
| You moved or renamed the workspace folder | `make fix-workdir` |
| The prompt shows `(name?)` in yellow | `make fix-app` |
| Something is off with `.env` | `make env-check`, then the fix it names |
| After major Docker or dependency changes | `make setup-rebuild` |

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| `Container is bound to another workspace` | The container was created from another checkout, so its `/workspace` mount points elsewhere | [`make docker-up`](/cli/manage/docker-up) recreates it bound to this workspace |
| Prompt shows `(name?)` in yellow | `SPLENT_APP` names a missing folder | [`make fix-app`](/cli/manage/fix-app) |
| `Duplicate variable …` | A key is defined twice in `.env` | Keep one line, then [`make env-check`](/cli/manage/env-check) |
| `.env not found` | The workspace `.env` was never created | [`make env-prepare`](/cli/manage/env-prepare) |
| `Docker daemon is not responding` | Docker is not running | Start Docker, then [`make preflight`](/cli/manage/preflight) |
