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

You have completed [Tutorial 4 -- Testing](/tutorials/testing). You are inside the CLI container with `my_first_app` selected and `splent_feature_notes` working with passing tests.

```
(my_first_app) /workspace$
```

---

## Step 1 -- Verify credentials

Before releasing, you need GitHub and PyPI tokens. If you don't have them yet, run:

```bash
splent tokens
```

This prints step-by-step instructions for obtaining:
- A **GitHub personal access token** (for creating releases and pushing tags)
- A **PyPI API token** (for publishing packages)

Once configured, verify they work:

```bash
splent check:github
```

```
  ✅ GitHub credentials OK.
```

```bash
splent check:pypi
```

```
  ✅ PyPI credentials OK.
```

{: .warning }
> Both checks must pass before `feature:release` will work. If either fails, follow the instructions from `splent tokens` to fix them.

---

## Step 2 -- Write the feature contract

The contract is the machine-readable summary of what your feature provides and requires. It lives in `pyproject.toml` and is used by other features, the CLI, and the release pipeline.

```bash
splent feature:contract splent_feature_notes --write
```

You will see output like:

```
  feature:contract -- splent_feature_notes
  ────────────────────────────────────────────────────

  Scanning source code...

  Inferred contract:

  [tool.splent.contract.provides]
  routes     = ["/notes/", "/notes/create", "/notes/<int:id>/edit", "/notes/<int:id>/delete"]
  blueprints = ["notes_bp"]
  models     = ["Note"]
  commands   = []
  hooks      = ["layout.authenticated_sidebar"]
  services   = ["NoteService"]
  docker     = []

  [tool.splent.contract.requires]
  features   = ["auth"]
  env_vars   = []

  Written to pyproject.toml.
```

The contract scanner reads your routes, models, hooks, services, and imports automatically. No manual bookkeeping required.

---

## Step 3 -- Commit and push to GitHub

`feature:release` needs a git repository with a clean working tree. If you have not initialized one yet:

```bash
cd /workspace/splent_feature_notes
git init
git add .
git commit -m "Initial release of splent_feature_notes"
git remote add origin git@github.com:splent-io/splent_feature_notes.git
git push -u origin main
```

{: .note }
> Replace the remote URL with your own GitHub repository. The feature needs to be hosted on GitHub for the release pipeline to tag and publish it.

---

## Step 4 -- Release the feature

Back in the CLI container:

```bash
splent feature:release splent-io/splent_feature_notes
```

The semver wizard fetches the latest tag from GitHub and offers bump options:

```
  Fetching current version from GitHub...
  No tags found — this will be the first release.

  Bump type:
    [1] patch  v0.0.1   bug fixes, no new features
    [2] minor  v0.1.0   new features, backward compatible
    [3] major  v1.0.0   breaking changes
    [4] cancel

  Choice: 3

  Will release as v1.0.0
  Proceed? [y/N]: y
```

After confirmation, the full pipeline runs:

```
  Releasing splent_io/splent_feature_notes v1.0.0

  contract updating from source code...
  contract written to pyproject.toml
  version  1.0.0 written to pyproject.toml
  commit   changes committed and pushed
  tag      v1.0.0 created
  tag      v1.0.0 pushed to origin
  github   release created: https://github.com/...
  pypi     building package...
  pypi     upload complete
  snapshot splent_feature_notes@v1.0.0 (read-only)

  splent_io/splent_feature_notes v1.0.0 released.
```

You can also pass the version explicitly to skip the wizard: `splent feature:release splent-io/splent_feature_notes v1.0.0`

---

## Step 5 -- Pin the released version

Right now `my_first_app` uses the editable (unversioned) copy of notes. Switch it to the pinned release.

First, detach the editable reference:

```bash
splent feature:detach splent_feature_notes
```

Then attach the versioned release:

```bash
splent feature:attach splent-io/splent_feature_notes v1.0.0
```

Your product's `pyproject.toml` now says `splent-io/splent_feature_notes@v1.0.0` instead of `splent-io/splent_feature_notes`. The feature is pinned -- it will not change unless you explicitly upgrade.

---

## Step 6 -- Sync the product

```bash
splent product:sync
```

This re-creates all symlinks. The notes symlink now points into `.splent_cache/` (read-only) instead of the workspace root (editable):

```
my_first_app/features/splent_io/
  splent_feature_notes@v1.0.0  ->  ../../../.splent_cache/features/splent_io/splent_feature_notes@v1.0.0
```

---

## Step 7 -- Validate the product

```bash
splent product:validate
```

This checks that all UVL constraints are satisfied and all feature contracts are compatible. You should see:

```
  product:validate -- my_first_app
  ────────────────────────────────

  UVL constraints:    PASS
  Feature contracts:  PASS
  Missing features:   0

  Product is valid.
```

---

## Step 8 -- Deploy to production

### 8a -- Stop the dev server

```bash
splent product:down --dev
```

### 8b -- Build the production image

```bash
splent product:build
```

This runs pre-flight checks (UVL validation, contract consistency, missing features) and then builds a multi-stage Docker image optimized for production. The image installs pinned features from PyPI, compiles frontend assets with Webpack in production mode, and strips dev dependencies.

### 8c -- Deploy

```bash
splent product:deploy
```

The command prompts for production credentials (database host, Redis URL, secret key) if `.env.deploy` is not yet configured. Once confirmed, it starts the production containers.

```
  product:deploy -- my_first_app
  ──────────────────────────────

  Loading .env.deploy...
  Starting production containers...
  Applying migrations...
  Running seeds...

  Production is live at http://localhost:5269
```

Open your browser at `http://localhost:5269` and verify that the notes feature works -- create a note, edit it, delete it.

### 7d -- Shut down production

When you are done verifying:

```bash
splent product:down --prod
```

---

## Step 9 -- Back to development

Restart the dev environment:

```bash
splent product:up --dev
splent product:run --dev
```

Your dev server is back at `http://localhost:5269` with hot-reload, debug toolbar, and the test database.

---

## CI/CD note

All `splent` commands accept a `--ci` flag that suppresses interactive prompts and reads configuration from environment variables. A typical CI pipeline looks like:

```bash
splent product:validate --ci
splent feature:test --ci
splent product:build --ci
splent product:deploy --ci
```

---

## What you learned

| Concept | What it means |
|---------|---------------|
| **Feature contract** | Machine-readable summary of routes, models, hooks, services, and dependencies -- inferred from source code |
| **Release pipeline** | One command bumps, tags, publishes to PyPI, and snapshots to cache |
| **Pinned vs editable** | Editable lives at workspace root (read-write); pinned lives in `.splent_cache/` (read-only) |
| **Production deployment** | Multi-stage Docker build, `.env.deploy`, and `product:deploy` |
| **Dev/prod isolation** | `--dev` and `--prod` flags keep environments fully separate |

---

## Next

[Tutorial 6 -- Extend with refinement](/tutorials/refinement): override a service, extend a model, and add new routes without forking the base feature.
