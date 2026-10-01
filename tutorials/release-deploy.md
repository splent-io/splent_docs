---
layout: default
title: "5. Release and deploy"
parent: Tutorials
nav_order: 5
permalink: /tutorials/release-deploy
---

# Release and deploy
{: .no_toc }

Publish `splent_feature_notes` to PyPI, pin a versioned release, and deploy your product to production.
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

# Part 1. Release a feature
{: .no_toc }

{: .warning }
> **This part publishes real packages.** It requires an account on the git forge, [git.splent.io](https://git.splent.io), with a repository for the feature, and a PyPI account with an API token. Registration on git.splent.io is closed, so ask the SPLENT maintainers for an account. The package published to PyPI is **permanent**. It cannot be fully deleted. If you are just exploring SPLENT and do not want to publish anything, **skip to [Part 2, Deploy to production](#part-2-deploy-to-production)**.

---

## Step 1. Verify credentials

Before releasing, you need a forge token and a PyPI token. If you don't have them yet, run the setup command.

```bash
splent tokens:setup
```

It prints step-by-step instructions for both.

```
  SPLENT_FORGE_TOKEN
  Used by: feature:release, feature:versions, feature:upgrade,
           feature:search, check:forge

  How to get it:
    1. Go to git.splent.io → Settings → Applications
       → Access Tokens
    2. Generate new token
    3. Enable scopes: write:repository and write:organization
    4. Copy the token (shown only once)

  Add to your .env:
    SPLENT_FORGE_USER=<your git.splent.io username>
    SPLENT_FORGE_TOKEN=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
  ...
  TWINE_USERNAME + TWINE_PASSWORD
  Used by: feature:release, check:pypi
  ...
  Add to your .env:
    TWINE_USERNAME=__token__
    TWINE_PASSWORD=pypi-xxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

Put the four values in the workspace `.env` (`splent_workspace/.env`). The CLI reads that file on every run, so there is nothing to reload. Only a variable you exported in your shell yourself would take precedence over it.

Once configured, verify they work.

```bash
splent check:forge
```

```
git.splent.io Credentials Check

[✔] SPLENT_FORGE_USER = <your user>
[✔] SPLENT_FORGE_TOKEN = abcd********************************wxyz

Contacting the git.splent.io API...
[✔] Authenticated as <your user>
[✔] Name: -

Credentials for git.splent.io OK.
```

```bash
splent check:pypi
```

```
PyPI Credentials Check

[✔] TWINE_USERNAME = __token__
[✔] TWINE_PASSWORD = pypi****************************wxyz
[✔] Token format looks correct (pypi-...)

Contacting PyPI API...
[✔] Credentials valid (PyPI returned 400, expected for an empty upload)

PyPI credentials OK (PyPI).
```

{: .warning }
> Both checks must pass before `feature:release` will work. (`check:forge` was called `check:github` while the features lived on GitHub, and that name still works.) If either fails, follow the instructions from `splent tokens:setup` to fix them.

---

## Step 2. Write the feature contract

The contract is the machine-readable summary of what your feature provides and requires. It lives in `pyproject.toml` and is used by other features, the CLI, and the release pipeline.

```bash
splent feature:contract splent_feature_notes --write
```

You will see the inferred contract, the same one as in [Tutorial 3, Step 12](/tutorials/create-feature#step-12-view-the-feature-contract). Because you already accepted the update `feature:xray` offered there, it ends with this line.

```
  ✅ Contract is already up to date.
```

Had the source changed since, it would write the new contract to `pyproject.toml` instead.

The contract scanner reads your routes, models, hooks, services, and imports automatically. No manual bookkeeping required.

{: .note }
> This step is optional. `feature:release` automatically updates the contract before publishing. Running it manually lets you review the contract before the release.

---

## Step 3. Commit and push to the forge

`feature:release` needs a git repository with a clean working tree. If you have not initialized one yet, do it now.

```bash
cd /workspace/splent_feature_notes
git init
git add .
git commit -m "Initial release of splent_feature_notes"
git remote add origin ssh://git@git.splent.io:2223/splent-io/splent_feature_notes.git
git push -u origin main
```

{: .note }
> Replace the remote URL with the repository you created for the feature on git.splent.io. The feature needs to be hosted on the forge for the release pipeline to tag it and create the release.

---

## Step 4. Release the feature

Back in the CLI container, run the release command.

```bash
splent feature:release splent-io/splent_feature_notes
```

The semver wizard reads the current version (the highest of the forge's tags, the local tags and the `version` in `pyproject.toml`, which the scaffold set to `0.0.1`) and offers bump options.

```
  Reading the current version...
  Current version: v0.0.1

  Bump type:
    [1] patch  v0.0.2   bug fixes, no new features
    [2] minor  v0.1.0   new features, backward compatible
    [3] major  v1.0.0   breaking changes
    [4] cancel

  Choice: 3

  Will release as v1.0.0
  Proceed? [y/N]: y
```

After confirmation, the full pipeline runs.

Notice the gate at the top. Nothing is bumped, committed, tagged or
uploaded until both channels have confirmed they would accept this exact
version, so a bad token costs you a message rather than a burned version
number. PyPI is then published **before** the tag is pushed, because a
PyPI version can never be taken back while an unpushed tag costs nothing.
If something still fails halfway, finish it with
[`release:resume`](/cli/release/resume), which never bumps the version.

```
  Releasing splent_io/splent_feature_notes v1.0.0

  Release gate (channels)
  github   ready, splent-io/splent_feature_notes accepts push, tag and release as you
  pypi     ready, this upload would create splent_feature_notes and PyPI accepted
           the project name and the credentials

  contract updating from source code...
  contract written to pyproject.toml
  version  1.0.0 written to pyproject.toml
  commit   changes committed
  pypi     building package...
  pypi     upload complete
  tag      v1.0.0 created
  tag      v1.0.0 pushed to origin
  github   release created: https://git.splent.io/...
  snapshot splent_feature_notes@v1.0.0 (read-only)

  splent_io/splent_feature_notes v1.0.0 released.

  Attach splent_feature_notes@v1.0.0 to my_first_app? [Y/n]: y
  attach   linking to product...
    reinstalling in web container...
  done.
```

At the end, the release asks whether to attach the new version to the active product. Press **Y** to pin the release in `pyproject.toml` (replacing the editable reference) and reinstall it in the web container automatically.

You can also pass the version explicitly to skip the wizard, e.g. `splent feature:release splent-io/splent_feature_notes v1.0.0`

---

## Step 5. Pin a version manually (optional)

{: .note }
> If you pressed **Y** at the attach prompt in the previous step, the feature is already pinned. This step is only needed if you skipped the prompt or want to attach a different version later.

Pin a released version manually with `feature:attach`.

```bash
splent feature:attach splent-io/splent_feature_notes v1.0.0
```

Your product's `pyproject.toml` now says `splent-io/splent_feature_notes@v1.0.0` instead of `splent-io/splent_feature_notes`. The feature is pinned. It will not change unless you explicitly upgrade.

---

## Step 6. Resolve the product

```bash
splent product:resolve
```

This re-creates all symlinks. The notes symlink now points into `.splent_cache/` (read-only) instead of the workspace root (editable).

```
my_first_app/features/splent_io/
  splent_feature_notes@v1.0.0  ->  ../../../.splent_cache/features/splent_io/splent_feature_notes@v1.0.0
```

---

## Step 7. Validate the product

```bash
splent product:validate
```

This checks that the feature selection satisfies the UVL model, that the feature contracts are compatible, and that imports respect the UVL dependencies. It ends with this line.

```
  ✅ Product is valid.
```

---

# Part 2. Deploy to production
{: .no_toc }

{: .note }
> This part does not require forge or PyPI accounts. You can run it even if you skipped Part 1.

{: .warning }
> If you skipped Part 1, `splent_feature_notes` is not published on PyPI. The production build installs features from PyPI, so it would refuse to build with `splent_feature_notes` in the product. Remove it first.
> ```bash
> splent feature:remove splent_feature_notes
> ```
> ```
>   notes removed from features
>     uninstalling from web container...
>   done.
> ```
> The product deploys with the remaining features (auth, public, theme, settings, redis, session_redis and profile). Its source stays in `/workspace/splent_feature_notes`, and [Tutorial 6](/tutorials/refinement) adds it back.

---

## Step 8. Build the production image

```bash
splent product:build
```

{: .warning }
> **Heavy step. This can take several minutes.** `product:build` runs a multi-stage production Docker build. It installs the pinned features from PyPI and compiles the frontend assets with Webpack. The first build is slow; later builds reuse cached layers.

This runs pre-flight checks (UVL validation, contract consistency, every feature pinned and on PyPI), writes the deploy files, and then builds a multi-stage Docker image optimized for production. The image installs the pinned features from PyPI (they ship their frontend bundles already compiled), compiles the assets of any editable feature with Webpack in production mode, and strips dev dependencies.

```
🏗️  Building deployment artifacts for product: my_first_app

  validate UVL configuration is satisfiable
  contract no conflicts detected
  features  all 7 feature(s) versioned and on PyPI
📦 Generating .env.deploy.example...
✅ Created: /workspace/my_first_app/docker/.env.deploy.example

🐳 Generating docker-compose.deploy.yml...
✅ Created: /workspace/my_first_app/docker/docker-compose.deploy.yml

🐳 Building Docker image: my_first_app:0.0.1...
...
✅ Image built: my_first_app:0.0.1

🎯 product:build completed successfully.
```

The two generated files live in `my_first_app/docker/`.

- **`.env.deploy.example`**. A template of the production environment variables (database credentials, Redis URL, etc.) with placeholder `<SET>` values. `product:deploy` uses it to create the real `.env.deploy` in the next step, prompting you for any missing values.
- **`docker-compose.deploy.yml`**. Production Compose file that merges the product and all feature services into a single stack.

---

## Step 9. Deploy

Production publishes the same host ports as development (5591 for the app, plus the database and Redis ports), so stop the development containers first.

```bash
splent product:down --dev
```

```
...
🛑 Development environment stopped.
```

{: .note }
> If you forget, `product:deploy` lists the port conflicts and asks `Stop and remove the conflicting containers? [y/N]`. The default answer stops the deploy.

Now deploy.

```bash
splent product:deploy
```

The command creates `.env.deploy` from the template, generates a random `SECRET_KEY`, and asks for the database settings that are still unset. Each one comes with a suggestion (random passwords included), so pressing **Enter** four times is enough. Then it starts the production containers and waits for the app to answer.

```
  env      creating .env.deploy from template
  secret   SECRET_KEY generated
  Value required for MARIADB_DATABASE [my_first_app_db]:
  Value required for MARIADB_USER [my_first_app_db_user]:
  Value required for MARIADB_PASSWORD [<random>]:
  Value required for MARIADB_ROOT_PASSWORD [<random>]:
  deploying my_first_app (prod)...

  health   waiting for app to respond...
  health   HTTP 200

  URL: http://localhost:5591
  done.
```

Open [http://localhost:5591](http://localhost:5591). The public home page is served by gunicorn from the production image, with the theme's stylesheet and the features' compiled bundles. The **Log in** page works too, but the production database starts empty: `.env.deploy` sets `RUN_DB_SEED=false`, so the test user the development seeders create does not exist here, and signing in as `user1@example.com` is refused.

---

## Step 10. Shut down production

When you are done verifying, shut it down.

```bash
splent product:down --prod
```

```
...
🛑 Production deployment stopped.
```

---

## Step 11. Back to development

Restart the dev environment.

```bash
splent product:up --dev
splent product:run --dev
```

`product:run` ends with `entrypoint finished` once the web server answers. [http://localhost:5591](http://localhost:5591) is your development app again, with its seeded data and `user1@example.com` / `1234`.

---

## What you learned

| Concept | What it means |
|---------|---------------|
| **Feature contract** | Machine-readable summary of routes, models, hooks, services, and dependencies, inferred from source code |
| **Release pipeline** | One command bumps, tags, publishes to PyPI, and snapshots to cache |
| **Pinned vs editable** | Editable lives at workspace root (read-write); pinned lives in `.splent_cache/` (read-only) |
| **Production deployment** | Multi-stage Docker build, `.env.deploy`, and `product:deploy` |
| **Dev/prod isolation** | `--dev` and `--prod` flags keep environments fully separate |

---

## Next

Continue with Tutorial 6, [Extend with refinement](/tutorials/refinement), to override a service, extend a model, and add new routes without forking the base feature.
