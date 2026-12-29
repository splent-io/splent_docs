---
layout: default
title: "5. Release and deploy"
parent: Tutorials
nav_order: 5
permalink: /tutorials/release-deploy
---

# Release and deploy
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Rehearse the release of `splent_feature_notes` without publishing anything, then deploy your product to production and create its first user.
{: .fs-5 .fw-300 }

---

## Prerequisites

You have completed [Tutorial 4, Testing](/tutorials/testing). You are inside the CLI container with `my_first_app` selected and `splent_feature_notes` working with passing tests.

```
(my_first_app) /workspace$
```

---

# Part 1. Rehearse a release
{: .no_toc }

A release publishes a feature in two places. The forge ([git.splent.io](https://git.splent.io)) gets the commit, the tag and a release page, and PyPI gets the package. A PyPI version is **permanent**, so you rehearse first.

The rehearsal publishes nothing and needs no account.

---

## Step 1. Write the feature contract

```bash
splent feature:contract splent_feature_notes --write
```
{: .e2e-cli data-e2e="t5-contract"}

It prints the contract, as in [Tutorial 3, Step 12](/tutorials/create-feature#step-12-view-the-feature-contract), and ends with this line.

```
  ✅ Contract is already up to date.
```
{: .e2e-expect}

{: .note }
> This step is optional. A release updates the contract itself, but running it first lets you review it.

---

## Step 2. Rehearse the release

```bash
splent feature:release splent-io/splent_feature_notes --dry-run --bump major
```
{: .e2e-cli data-e2e="t5-dry-run" data-exit="1"}

`--bump major` takes the version from `0.0.1` to `1.0.0`. Without it, the command asks for patch, minor or major. The warning is expected, since the forge has no repository for your notes.

```
  DRY RUN  nothing will be written, committed, tagged, pushed or uploaded.

  Reading the current version...
  warn: the git host would not list the tags of splent-io/splent_feature_notes (splent-io/splent_feature_notes does not exist or this token cannot see it).
  Set SPLENT_FORGE_TOKEN to raise the rate limit and read private repositories.
  Using the highest version this clone knows about, 0.0.1. It may be behind the remote.
  Current version: 0.0.1
  major bump: v1.0.0

  Rehearsing the release of splent-io/splent_feature_notes v1.0.0
```
{: .e2e-expect}

Then it runs the checks of a real release, in the same order.

```
  Git
  git      no 'origin' remote
           The release pushes main and the tag to origin. Add it with: git remote add origin ssh://git@git.splent.io:443/splent-io/splent_feature_notes.git
  git      <n> uncommitted change(s), the release commit would include them all

  Release gate (channels), read-only
  forge    blocked, SPLENT_FORGE_TOKEN is not set
           Without it a push, a tag and a release cannot be verified. Run 'splent env:tokens' for instructions on obtaining tokens.
           To publish to PyPI only, re-run with --no-forge (explicit, one channel).
  pypi     blocked, PyPI credentials are not set
           Missing TWINE_PASSWORD or PYPI_PASSWORD. Run 'splent env:tokens' for instructions on obtaining tokens.
           To publish to the forge only, re-run with --no-pypi (explicit, one channel).
           splent-io/splent_feature_notes is not on git.splent.io, or not visible without a token. A real release needs it to exist and your token to push to it.
           splent_feature_notes is free on PyPI. A first upload would create the project, permanently, under the account that uploads it.

  Pre-release checks (lint + tests)
  checks   ruff (lint + format)...
  checks   lint OK
  checks   tests...
  ...
  ✅ Test runs: 3 passed.
  checks   tests OK

  Contract and package (in a temporary copy)
  contract up to date with the source
  build    building the package in a temporary copy...
  build    splent_feature_notes-1.0.0-py3-none-any.whl  (<size>)
  build    splent_feature_notes-1.0.0.tar.gz  (<size>)
  build    twine check passed, PyPI would accept the metadata
```
{: .e2e-expect}

| Check | What it looks at |
|-------|------------------|
| **Git** | The feature is a git repository with the forge repository as `origin`. Yours has no `origin` yet, and what you changed since the scaffold is not committed |
| **Release gate** | Your forge token can push, PyPI accepts your credentials and the name, and the previous release finished. It is blocked here because you have no credentials |
| **Pre-release checks** | `ruff` and your tests |
| **Contract and package** | Builds the package in a temporary copy. Your `splent_feature_notes/` is not touched |

It ends with what a real release would do and what stops it today.

```
  A real release would
  version  0.0.1 -> 1.0.0 in [project].version of pyproject.toml
  contract refreshed from the source in pyproject.toml
  commit   "chore: release splent-io/splent_feature_notes to v1.0.0", locally, with <n> uncommitted change(s)
  pypi     upload splent_feature_notes 1.0.0 to PyPI (splent_feature_notes-1.0.0-py3-none-any.whl, splent_feature_notes-1.0.0.tar.gz), permanent
  forge    push main to https://git.splent.io/splent-io/splent_feature_notes
  tag      create v1.0.0 and push it to origin
  release  create the release v1.0.0 on git.splent.io
  snapshot .splent_cache/features/splent_io/splent_feature_notes@v1.0.0 (read-only clone of the tag)
  attach   ask whether to pin splent_feature_notes@v1.0.0 in my_first_app/pyproject.toml

  Dry run. Nothing was changed: no file, no commit, no tag, nothing pushed or uploaded.
  A real release would be refused right now:
    - the repository has no 'origin' remote
    - forge: SPLENT_FORGE_TOKEN is not set
    - pypi: PyPI credentials are not set
```
{: .e2e-expect}

**This is the expected result.** Your code passed (lint, tests, contract and package). What is missing is a repository on the forge and the credentials. The command exits with status 1 when a real release would be refused.

If a real release fails halfway, [`release:resume`](/cli/release/resume) finishes it without bumping the version.

{: .note }
> **Optional. Publish for real, under your own name.**
>
> The next tutorials do not need it. **A PyPI release is permanent.**
>
> 1. Get an account on [git.splent.io](https://git.splent.io) (registration is closed, so ask for it at [drorganvidez@us.es](mailto:drorganvidez@us.es)) and create the repository `<you>/splent_feature_notes`. Get a PyPI API token too. `splent env:tokens` says where each token goes, and `splent check:forge` and `splent check:pypi` check them.
> 2. In `splent_feature_notes/pyproject.toml`, set `[project].name` to a PyPI name nobody has, such as `splent-feature-notes-<you>`. The import package and the feature name in the product stay the same.
> 3. Commit the feature and push it to your repository.
>    ```bash
>    cd /workspace/splent_feature_notes
>    git add . && git commit -m "feat: the notes feature"
>    git remote add origin ssh://git@git.splent.io:443/<you>/splent_feature_notes.git
>    git push -u origin main && cd /workspace
>    ```
> 4. Rehearse until the dry run ends with `Ready.`, then release without `--dry-run` and answer **Y** to attach v1.0.0 to `my_first_app`.
>    ```bash
>    splent feature:release splent-io/splent_feature_notes --bump major
>    ```
>    `splent-io/` is the namespace the product knows the feature by. The tag goes to the repository `origin` points at.
>
> The product now pins v1.0.0 and production installs it from PyPI, so skip the warning at the start of Part 2. To go back to your editable copy before Tutorial 6, run `splent feature:detach splent-io/splent_feature_notes v1.0.0`, then `splent feature:add splent-io/splent_feature_notes`.

---

# Part 2. Deploy to production
{: .no_toc }

{: .note }
> This part needs no forge or PyPI account.

{: .warning }
> The production image installs only released features, and your `splent_feature_notes` is not released. Remove it from the product first. If you published it for real in Part 1, skip this.
> ```bash
> splent feature:remove splent_feature_notes
> ```
> {: .e2e-cli data-e2e="t5-remove"}
> ```
>   notes removed from features
>     uninstalling from web container...
>   ⚠ Any tables it created stay in the database, with their data.
>   ...
>   done.
> ```
> {: .e2e-expect}
> Its tables and its source in `/workspace/splent_feature_notes` stay, and [Tutorial 6](/tutorials/refinement) adds it back.

---

## Step 3. Build the production image

```bash
splent product:build
```
{: .e2e-cli data-e2e="t5-build" data-timeout="3600"}

{: .warning }
> **This can take several minutes the first time.** Later builds reuse cached layers.

It checks the product, writes the deploy files and builds the production image. See [`product:build`](/cli/product/build).

```
🏗️  Building deployment artifacts for product: my_first_app

  validate UVL configuration is satisfiable
  contract no conflicts detected
  features  all 7 feature(s) versioned and on PyPI
📦 Generating deploy/.env.example...
✅ Created: /workspace/my_first_app/deploy/.env.example

🐳 Generating deploy/docker-compose.yml...
✅ Created: /workspace/my_first_app/deploy/docker-compose.yml
✅ Created: /workspace/my_first_app/splent.contracts.json

🐳 Building Docker image: my_first_app:0.0.1...
...
✅ Image built: my_first_app:0.0.1

🎯 product:build completed successfully.
```
{: .e2e-expect}

A `features` line may also say `<feature>: not on PyPI, the image will install its git tag <version>`. That is fine, it is the same code.

`my_first_app/deploy/` is the deploy bundle, with everything a server needs. Commit it with the product.

| File | Holds |
|------|-------|
| `docker-compose.yml` | The product and every feature service in one stack, with its own project name and network |
| `.env.example` | Every production setting with its default. The secrets (`SECRET_KEY`, the database passwords) are empty and marked required, and Compose refuses to start until each is set |
| `README.md` | How to run it, for whoever runs the server |

The build also writes `docker/requirements.lock` (every third-party package in the image), `splent.contracts.json` and `docker/spl/`, and updates `[tool.splent.runtime]` in `pyproject.toml`.

A server deploys from a clone of the repository, without SPLENT. You do not need to run this now.

```bash
git clone <your repository> && cd my_first_app/deploy
cp .env.example .env    # fill in the required values
docker compose up -d
```

In the next step, `product:deploy` does the same from your workspace and fills in the values for you.

---

## Step 4. Deploy

Production uses the same ports as development, so stop development first.

```bash
splent product:down --dev
```
{: .e2e-cli data-e2e="t5-down-dev"}

```
...
🛑 Development environment stopped.
```
{: .e2e-expect}

{: .note }
> If you forget, `product:deploy` lists the port conflicts and asks `Stop and remove the conflicting containers? [y/N]`. The default, No, stops the deploy.

Then deploy.

```bash
splent product:deploy
```
{: .e2e-cli data-e2e="t5-deploy" data-timeout="1800"}

It asks for the Redis and database passwords and suggests a random one for each. Press **Enter** three times. It saves them in `deploy/.env` with a random `SECRET_KEY`, starts the containers and waits for the app to answer.

```
  env      creating deploy/.env from deploy/.env.example
  Value required for REDIS_PASSWORD [<random>]:
  secret   SECRET_KEY generated
  Value required for MARIADB_PASSWORD [<random>]:
  Value required for MARIADB_ROOT_PASSWORD [<random>]:
  deploying my_first_app (prod)...

  health   waiting for app to respond...
  health   ready

  URL: http://localhost:5591
  done.
```
{: .e2e-expect}

Open [http://localhost:5591](http://localhost:5591). You see the home page, now in production.

{: .note }
> The containers start again by themselves after a reboot or a crash. On a server behind a TLS proxy, keep `SPLENT_TRUSTED_PROXIES=1`, which the product's template sets, so the app marks its cookies `Secure`. See [`product:deploy`](/cli/product/deploy#https-and-cookies).

---

## Step 5. Create the first user

The production database starts empty, without the test users (`deploy/.env` sets `RUN_DB_SEED=false`). Create the first account.

```bash
splent feature:auth create-user admin@example.com --role admin
```
{: .e2e-cli data-e2e="t5-create-user"}

It asks for the password twice. Nothing shows while you type.

```
Password:
Repeat for confirmation:
  Created user admin@example.com with role admin.
```
{: .e2e-expect}

Open [http://localhost:5591/login](http://localhost:5591/login) and sign in as `admin@example.com`.

While production is deployed, the CLI works on the production database. `splent feature:auth list-users` lists the accounts, and `splent feature:auth set-password` changes a password.

{: .note }
> With the `admin` role you see a **Users** item in the sidebar of the app pages. The home page has no sidebar. The item opens `/admin/users`, where you create, edit and deactivate accounts. Other roles matter only to routes that check them with `role_required()`.

{: .note }
> In a script, set `AUTH_NEW_USER_PASSWORD` instead of answering the prompt, to keep the password out of the shell history. `db:seed`, `db:reset`, `db:rollback` and other commands that rewrite or invent data refuse to run against production.

---

## Step 6. Shut down production

Stop it when you are done.

```bash
splent product:down --prod
```
{: .e2e-cli data-e2e="t5-down-prod"}

```
...
🛑 Production deployment stopped.
```
{: .e2e-expect}

The database stays in a Docker volume, so the account is still there the next time you deploy.

---

## Step 7. Back to development

Start development again.

```bash
splent product:up --dev
splent product:run --dev
```
{: .e2e-cli data-e2e="t5-back-to-dev" data-timeout="1800"}

`product:up` starts the development containers, and `product:run` installs the features, applies the migrations and starts the server. It ends with `entrypoint finished` once the web server answers. [http://localhost:5591](http://localhost:5591) is your development app again, with `user1@example.com` and `1234`.

---

## Next

Continue with Tutorial 6, [Extend with refinement](/tutorials/refinement), to override a service, extend a model and add routes without forking the base feature.
