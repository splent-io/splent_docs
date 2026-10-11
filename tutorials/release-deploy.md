---
layout: default
title: "5. Release and deploy"
parent: Tutorials
nav_order: 5
permalink: /tutorials/release-deploy
---

# Release and deploy
{: .no_toc }

Rehearse the release of `splent_feature_notes` without publishing anything, then deploy your product to production and create its first user.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Prerequisites

You have completed [Tutorial 4, Testing](/tutorials/testing). You are inside the CLI container with `my_first_app` selected and `splent_feature_notes` working with passing tests.

```
(my_first_app) /workspace$
```

---

# Part 1. Rehearse a release
{: .no_toc }

A release publishes a feature on two channels. The git forge ([git.splent.io](https://git.splent.io)) gets the commit, the tag and a release page, and PyPI gets the package. A PyPI version is **permanent** and can never be replaced or deleted. So before anything goes out, you rehearse.

`feature:release --dry-run` runs every step a real release runs before its first irreversible one. It works out the version, checks the channels, runs lint and the tests, writes the contract and builds the package. Then it stops and tells you what a real release would do and what would stop it today. It writes nothing, commits nothing and publishes nothing, so every reader can run it, with or without accounts.

---

## Step 1. Write the feature contract

The contract is the machine-readable summary of what your feature provides and requires. It lives in `pyproject.toml` and is used by other features, the CLI, and the release pipeline.

```bash
splent feature:contract splent_feature_notes --write
```
{: .e2e-cli data-e2e="t5-contract"}

You will see the inferred contract, the same one as in [Tutorial 3, Step 12](/tutorials/create-feature#step-12-view-the-feature-contract). Because you already accepted the update `feature:xray` offered there, it ends with this line.

```
  ✅ Contract is already up to date.
```
{: .e2e-expect}

Had the source changed since, it would write the new contract to `pyproject.toml` instead.

The contract scanner reads your routes, models, hooks, services, and imports automatically. No manual bookkeeping required.

{: .note }
> This step is optional. A release updates the contract itself. Running it first lets you review the contract before the release.

---

## Step 2. Rehearse the release

```bash
splent feature:release splent-io/splent_feature_notes --dry-run --bump major
```
{: .e2e-cli data-e2e="t5-dry-run" data-exit="1"}

`--bump major` answers the question the version wizard would ask. Leave it out and the wizard offers patch, minor and major interactively. The rehearsal starts by reading the current version, the highest of the forge's tags, the local tags and the `version` in `pyproject.toml`, which the scaffold set to `0.0.1`. The forge has no repository for your notes yet, and the wizard says so before falling back to what it has.

```
  DRY RUN  nothing will be written, committed, tagged, pushed or uploaded.

  Reading the current version...
  warn: the git host would not list the tags of splent-io/splent_feature_notes (splent-io/splent_feature_notes does not exist or this token cannot see it).
  Using the highest version this clone knows about, 0.0.1. It may be behind the remote.
  Current version: 0.0.1
  major bump: v1.0.0

  Rehearsing the release of splent-io/splent_feature_notes v1.0.0
```
{: .e2e-expect}

Then it goes through the same gates as a real release, in the same order.

```
  Git
  git      not a git repository of its own
           A release commits the version bump, tags it and pushes both. Initialise it with git init, commit, and add the forge repository as origin.

  Release gate (channels), read-only
  forge    blocked, SPLENT_FORGE_TOKEN is not set
           Without it a push, a tag and a release cannot be verified. Run 'splent tokens:setup' for instructions on obtaining tokens.
           To publish to PyPI only, re-run with --no-forge (explicit, one channel).
  pypi     blocked, PyPI credentials are not set
           Missing TWINE_PASSWORD or PYPI_PASSWORD. Run 'splent tokens:setup' for instructions on obtaining tokens.
           To publish to the forge only, re-run with --no-pypi (explicit, one channel).
           splent-io/splent_feature_notes is not on git.splent.io, or not visible without a token. A real release needs it to exist and your token to push to it.
           splent_feature_notes is free on PyPI. A first upload would create the project, permanently, under the account that uploads it.

  Pre-release checks (lint + tests)
  checks   ruff (lint + format)...
  checks   lint OK
  checks   tests...
  ...
  ✅ Test runs (feature × level): 3 passed.
  checks   tests OK

  Contract and package (in a temporary copy)
  contract up to date with the source
  build    building the package in a temporary copy...
  build    splent_feature_notes-1.0.0-py3-none-any.whl  (<size>)
  build    splent_feature_notes-1.0.0.tar.gz  (<size>)
  build    twine check passed, PyPI would accept the metadata
```
{: .e2e-expect}

- **Git**. A release commits the version bump, tags that commit and pushes both, so the feature has to be a git repository with the forge repository as `origin`. Yours is not one yet.
- **Release gate**. The same checks a real release makes before it touches anything, all of them read-only. They ask who the forge token belongs to and whether it can push to the repository, whether PyPI accepts the credentials and this name, and whether the previous release ever finished. Without credentials the gate cannot ask, so it is blocked, and the rehearsal adds what it can still find out without them. In this case, the repository is not on the forge and the PyPI name is free.
- **Pre-release checks**. `ruff` and your test suite, exactly as a real release runs them. A release that fails here stops before anything is changed.
- **Contract and package**. The version bump and the contract are written into a temporary copy of the feature, and the package is built there. The wheel and the sdist listed are the files a real release would upload. Your own `splent_feature_notes/` directory is not touched.

It ends with the plan, and with what stands in the way.

```
  A real release would
  version  0.0.1 -> 1.0.0 in [project].version of pyproject.toml
  contract refreshed from the source in pyproject.toml
  commit   "chore: release splent-io/splent_feature_notes to v1.0.0", locally
  pypi     upload splent_feature_notes 1.0.0 to PyPI (splent_feature_notes-1.0.0-py3-none-any.whl, splent_feature_notes-1.0.0.tar.gz), permanent
  forge    push main to https://git.splent.io/splent-io/splent_feature_notes
  tag      create v1.0.0 and push it to origin
  release  create the release v1.0.0 on git.splent.io
  snapshot .splent_cache/features/splent_io/splent_feature_notes@v1.0.0 (read-only clone of the tag)
  attach   ask whether to pin splent_feature_notes@v1.0.0 in my_first_app/pyproject.toml

  Dry run. Nothing was changed: no file, no commit, no tag, nothing pushed or uploaded.
  A real release would be refused right now:
    - the feature is not a git repository
    - forge: SPLENT_FORGE_TOKEN is not set
    - pypi: PyPI credentials are not set
```
{: .e2e-expect}

That is the expected result for this tutorial. Everything that depends only on your code passed, namely lint, tests, contract and package. What is left is what a real publication needs and a rehearsal does not. That means a repository on the forge, and credentials for both channels. The command exits with status 1 whenever a real release would be refused, so a script can use it as a check.

The order of a real release is the point of the plan. PyPI is published **before** anything is pushed, because a PyPI version can never be taken back while a tag that was never pushed costs nothing. If something fails halfway through a real release, [`release:resume`](/cli/release/resume) finishes it without bumping the version.

{: .note }
> **Optional. Publish for real, under your own name.**
>
> Everything above is all this tutorial needs, and the rest of it, and Tutorials 6 and 7, work on your editable copy of `splent_feature_notes`. Publish only if you want to try the real thing, and know that **a PyPI release is permanent**.
>
> A real release goes out under your own name, not SPLENT's.
>
> 1. **Accounts and tokens.** You need an account on the forge, [git.splent.io](https://git.splent.io). Registration there is closed, so ask the SPLENT maintainers for one. Create a repository `<you>/splent_feature_notes` in your own namespace. You also need a PyPI account with an API token. `splent tokens:setup` explains where to get both tokens; put `SPLENT_FORGE_USER`, `SPLENT_FORGE_TOKEN`, `TWINE_USERNAME` and `TWINE_PASSWORD` in the workspace `.env`, and check them with `splent check:forge` and `splent check:pypi`.
> 2. **A PyPI name of your own.** PyPI names are global, and the first person to upload `splent_feature_notes` owns that name forever. In `splent_feature_notes/pyproject.toml`, set `[project].name` to a name nobody else has, such as `splent-feature-notes-<you>`. Only the distribution name changes. The import package stays `splent_io.splent_feature_notes`, and the product keeps calling the feature `splent_feature_notes`.
> 3. **The repository.** Put the feature under git and point `origin` at your repository.
>    ```bash
>    cd /workspace/splent_feature_notes
>    git init -b main
>    git add .
>    git commit -m "splent_feature_notes"
>    git remote add origin ssh://git@git.splent.io:2223/<you>/splent_feature_notes.git
>    git push -u origin main
>    cd /workspace
>    ```
> 4. **Rehearse again** with the same `--dry-run` command until it ends with `Ready. The same command without --dry-run would release v1.0.0.`
> 5. **Release.** Run it without `--dry-run`, and answer **Y** when it asks to attach the new version to `my_first_app`.
>    ```bash
>    splent feature:release splent-io/splent_feature_notes --bump major
>    ```
>    The product now pins `splent-io/splent_feature_notes@v1.0.0`, served from a read-only snapshot in `.splent_cache/`, and records the PyPI name you chose under `[tool.splent.distributions]`, which is how the production image in Part 2 installs it from PyPI. Skip the warning box at the start of Part 2, since your notes is released and stays in the product.
>
> To go back to your editable copy before Tutorial 6, run `splent feature:detach splent-io/splent_feature_notes v1.0.0`, then `splent feature:add splent-io/splent_feature_notes`.

---

# Part 2. Deploy to production
{: .no_toc }

{: .note }
> This part does not require forge or PyPI accounts.

{: .warning }
> The production image installs every feature from PyPI (or from its git tag), at the version the product pins. Your `splent_feature_notes` is an editable checkout that was rehearsed, not released, so the image has nothing to install it from. Remove it from the product first.
> ```bash
> splent feature:remove splent_feature_notes
> ```
> {: .e2e-cli data-e2e="t5-remove"}
> ```
>   notes removed from features
>     uninstalling from web container...
>   done.
> ```
> {: .e2e-expect}
> The product deploys with the remaining features (auth, public, theme, settings, redis, session_redis and profile). Its source stays in `/workspace/splent_feature_notes`, and [Tutorial 6](/tutorials/refinement) adds it back. If you published it for real in Part 1, skip this, since it is pinned and stays in.

---

## Step 3. Build the production image

```bash
splent product:build
```
{: .e2e-cli data-e2e="t5-build" data-timeout="3600"}

{: .warning }
> **Heavy step. This can take several minutes.** `product:build` runs a multi-stage production Docker build. It installs the pinned features from PyPI and compiles the frontend assets with Webpack. The first build is slow; later builds reuse cached layers.

This runs pre-flight checks (UVL validation, contract consistency, every feature pinned and available), writes the deploy files, and then builds a multi-stage Docker image optimized for production. The build context is the product's own directory and nothing else. The image installs the framework and the CLI from PyPI at the versions `[tool.splent.runtime]` in `pyproject.toml` pins, and the pinned features from PyPI too, or from their git tag when PyPI does not serve that version. Released features ship their frontend bundles already compiled, so the Webpack step inside the image installs the product's npm dependencies and then skips every pinned feature. It would only compile unpinned features, and the pre-flight check made sure there are none. The final stage is a slim Python image. It receives the installed packages and the product from the build stage and leaves the compilers, Node.js and the `node_modules` the compilation used behind. The product's development extras are never installed.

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

Every pinned version here is on PyPI. When one is only tagged on the forge, a `features` line names it before the summary (`<feature>: not on PyPI, the image will install its git tag <version>`) and the image installs the tag, which is the same code.

Most of what it wrote lives in `my_first_app/deploy/`, the deploy bundle. It is everything a server needs to run the product, and it is meant to be committed with it.

- **`docker-compose.yml`**. The production Compose file. It merges the product and every feature service into one stack, names its own project and creates its own network.
- **`.env.example`**. Every production setting with its default. The secrets (the `SECRET_KEY`, the database passwords) are empty and marked as required, and the Compose file refuses to start until each one is set.
- **`README.md`**. How to run it, for whoever runs the server.

Next to them, `[tool.splent.runtime]` in `pyproject.toml` pins the framework and the CLI the image installs (`product:create` wrote it, and the build keeps it current), `docker/requirements.lock` pins every third-party package at the version this build installed, and `splent.contracts.json` and `docker/spl/` hold what the image reads about the features and the product line. A copy of the repository therefore deploys without SPLENT installed.

```bash
git clone <your repository> && cd my_first_app/deploy
cp .env.example .env    # fill in the required values
docker compose up -d
```

`product:deploy`, in the next step, runs exactly that from your workspace and fills in the values for you.

---

## Step 4. Deploy

Production publishes the same host ports as development (5591 for the app, plus the database and Redis ports), so stop the development containers first.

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
> If you forget, `product:deploy` lists the port conflicts and asks `Stop and remove the conflicting containers? [y/N]`. The default answer stops the deploy.

Now deploy.

```bash
splent product:deploy
```
{: .e2e-cli data-e2e="t5-deploy" data-timeout="1800"}

The command creates `deploy/.env` from `deploy/.env.example`, generates a random `SECRET_KEY`, and asks for the database passwords. Each one comes with a random suggestion, so pressing **Enter** twice is enough. Then it runs `docker compose up -d` in `deploy/` and waits for the app to answer.

```
  env      creating deploy/.env from deploy/.env.example
  secret   SECRET_KEY generated
  Value required for MARIADB_PASSWORD [<random>]:
  Value required for MARIADB_ROOT_PASSWORD [<random>]:
  deploying my_first_app (prod)...

  health   waiting for app to respond...
  health   HTTP 200

  URL: http://localhost:5591
  done.
```
{: .e2e-expect}

Open [http://localhost:5591](http://localhost:5591). The public home page is served by gunicorn from the production image, with the theme's stylesheet and the features' compiled bundles.

{: .note }
> Production behaves like production. The containers come back by themselves after a reboot or a crash, and every cookie is marked `Secure` when the request arrives over HTTPS. Here it arrives over plain HTTP, so the cookies are not marked and signing in below works without any setting. Behind a TLS proxy keep `SPLENT_TRUSTED_PROXIES=1`, which the product's template already sets, so the app sees the `https` and the cookies become `Secure`. [`product:deploy`](/cli/product/deploy#https-and-cookies) has the details.

---

## Step 5. Create the first user

The production database starts empty. `deploy/.env` sets `RUN_DB_SEED=false`, so the test users the development seeders create (`user1@example.com` among them) do not exist here, and nobody can sign in yet. Create the first account with the auth feature's own command.

```bash
splent feature:auth create-user admin@example.com --role admin
```
{: .e2e-cli data-e2e="t5-create-user"}

It asks for the password twice and does not echo it.

```
Password:
Repeat for confirmation:
  Created user admin@example.com with role admin.
```
{: .e2e-expect}

While production is deployed, the CLI builds the production app and talks to the production database, with the settings in `deploy/.env`. That is why this one command, run exactly as you would in development, reaches the right database. Open [http://localhost:5591/login](http://localhost:5591/login) and sign in as `admin@example.com` with the password you chose. `splent feature:auth list-users` lists the accounts, and `splent feature:auth set-password` changes one.

{: .note }
> Your product has no admin panel, because Tutorial 1 left the optional `admin` feature out. The `admin` role still matters. The auth feature gates its own accounts screen on it, so this user sees a **Users** item in the sidebar, which opens `/admin/users`. There you create, edit and deactivate accounts. Any other role only matters to routes that check it with `role_required()`.

{: .note }
> The command refuses an email that already has an account. In a script, set `AUTH_NEW_USER_PASSWORD` instead of answering the prompt, so the password stays out of the shell history. Commands that rewrite or invent data, such as `db:seed`, `db:reset` and `db:rollback`, refuse to run against production and tell you how to go back to development.

---

## Step 6. Shut down production

When you are done verifying, shut it down.

```bash
splent product:down --prod
```
{: .e2e-cli data-e2e="t5-down-prod"}

```
...
🛑 Production deployment stopped.
```
{: .e2e-expect}

The production database lives in a Docker volume, so the account you created is still there the next time you deploy.

---

## Step 7. Back to development

Restart the dev environment.

```bash
splent product:up --dev
splent product:run --dev
```
{: .e2e-cli data-e2e="t5-back-to-dev" data-timeout="1800"}

`product:run` ends with `entrypoint finished` once the web server answers. [http://localhost:5591](http://localhost:5591) is your development app again, with its seeded data and `user1@example.com` / `1234`.

---

## What you learned

| Concept | What it means |
|---------|---------------|
| **Feature contract** | Machine-readable summary of routes, models, hooks, services, and dependencies, inferred from source code |
| **Release rehearsal** | `feature:release --dry-run` runs the version, the channel gate, lint, tests and the build, then stops before anything irreversible |
| **Release pipeline** | One command bumps, publishes to PyPI first, then tags and releases on the forge, and snapshots to cache |
| **Your own PyPI name** | `[project].name` is the distribution name; the import package and the product's reference to the feature do not change |
| **Production deployment** | A Docker image built from the product alone, the `deploy/` bundle any server runs with `docker compose up -d`, and `product:deploy` |
| **First user** | `splent feature:auth create-user` creates an account in the production database |
| **Dev/prod isolation** | `--dev` and `--prod` flags keep environments fully separate |

---

## Next

Continue with Tutorial 6, [Extend with refinement](/tutorials/refinement), to override a service, extend a model, and add new routes without forking the base feature.
