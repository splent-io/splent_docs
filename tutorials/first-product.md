---
layout: default
title: "1. Your first product"
parent: Tutorials
nav_order: 1
permalink: /tutorials/first-product
---

# Your first product
{: .no_toc }

Create a product from a Software Product Line, configure its features, and launch it in the browser.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Prerequisites

You have completed [Getting started](/getting-started) and are inside the CLI container.

```
(detached) /workspace$
```

If not, enter the container now.

```bash
cd splent_cli
make cli
```

---

## Step 1. Browse the SPL catalog

```bash
splent spl:list
```
{: .e2e-cli data-e2e="t1-spl-list"}

```
  SPL models (1)

  sample_splent_spl  not fetched  v4
                     Sample SPLENT app, the product line the tutorials use
```
{: .e2e-expect}

An **SPL** (Software Product Line) is a reusable feature model that defines which features exist, which are mandatory, which are optional, and how they depend on each other. Think of it as a blueprint for an entire family of applications.

`sample_splent_spl` is the product line every tutorial uses. Its model is published on [UVLHub](https://www.uvlhub.io), and `not fetched` means it has not been downloaded yet. The next step downloads it.

---

## Step 2. Create the product

```bash
splent product:create my_first_app
```
{: .e2e-cli data-e2e="t1-create"}

The command lists the SPL models it knows and asks which one to derive from. Press **Enter** to accept `sample_splent_spl`.

```
  Available SPL models:
    1. sample_splent_spl

  Select SPL [1]:
  No local model for 'sample_splent_spl', fetching it from UVLHub...
  Downloading UVL from https://www.uvlhub.io/doi/10.5281/zenodo.23076870/files/raw/sample_splent_spl.uvl/
  UVL cached at /workspace/.splent_cache/spls/sample_splent_spl@v4/sample_splent_spl.uvl
✅ Product 'my_first_app' created successfully in /workspace/my_first_app
```
{: .e2e-expect}

{% include splent.html %} generates a full project directory at `/workspace/my_first_app/` containing the following.

- `pyproject.toml`. Project metadata, feature declarations and the SPL the product derives from (its DOI on UVLHub)
- `src/`. The Flask application factory (`src/my_first_app/`)
- `scripts/`. Numbered startup scripts (install deps, migrate DB, run server)
- `docker/`. Dockerfiles and Compose files for dev and prod
- `entrypoints/`. Shell entrypoints for dev and prod containers

{: .warning }
> **`product:create` only scaffolds. It does not build or run anything.**
> At this point you have an empty project skeleton with **no features selected**, **no dependencies installed**, **no database**, and **no containers**. It is *not* a runnable product yet.
> The product only becomes a working application after you **select** it (Step 3), **configure** its features (Step 4), **resolve** them (Step 5) and finally **derive** it (Step 6). `product:derive` is the command that actually builds the images, sets up the database and launches the server.

---

## Step 3. Select the product

```bash
splent product:select my_first_app
```
{: .e2e-cli data-e2e="t1-select"}

The prompt changes to show the active product.

```
(my_first_app) /workspace$
```

From now on, every `splent` command targets this product.

---

## Step 4. Configure features

```bash
splent product:configure
```
{: .e2e-cli data-e2e="t1-configure"}

An interactive configurator walks the SPL feature tree. Mandatory features are selected for you and cannot be removed, namely `auth`, `public`, `theme` and `settings`. Then comes `session_type`, an **alternative** group, where you must pick exactly one session backend.

- **session_redis**. Server-side session storage with Redis (requires redis)
- **session_filesystem**. File-based session storage

Then it asks about the optional features one by one (answer `y` or `N`).

- **mail**. Email sending infrastructure
- **confirmemail**. Email verification (requires mail and auth)
- **profile**. User profile management
- **reset**. Password reset (requires mail and auth)
- **admin**. Admin panel (requires auth)
- **mailhog**. Local email testing server (requires mail)
- **phpmyadmin**. Database admin UI
- **nginx**. Reverse proxy

{: .important }
> For this tutorial, at the `session_type` prompt pick **session_redis** (option 1, the default). Picking it selects **redis** for you (its dependency), so `redis` is never asked about. Among the optional features enable only **profile** (answer `N` to the rest). Finally answer **`y`** to *Apply this configuration?*. Its default is `N`, so pressing Enter cancels.

```
  SPL Configurator — sample_splent_spl
  ───────────────────────────────────────────────────────

  Mandatory (auto-selected):
    ✓ auth
    ✓ public
    ✓ settings
    ✓ theme

    session_type  (pick exactly one)
      1) session_redis  (requires: redis)
      2) session_filesystem
      Select [1-2] [1]: 1
        ↳ redis  (auto-selected)
      → session_redis

    ✓ redis  (auto-selected by dependency)
    Optional features:

    Include mail? [y/N]: N
    Include confirmemail?  (requires: + mail) [y/N]: N
    Include profile? [y/N]: y
    Include reset?  (requires: + mail) [y/N]: N
    Include admin? [y/N]: N
    Include mailhog?  (requires: + mail) [y/N]: N
    Include phpmyadmin? [y/N]: N
    Include nginx? [y/N]: N

  ─── Configuration ───

    ✓ auth  (mandatory)
    ✓ public  (mandatory)
    ✓ redis
    · mail
    · confirmemail
    ✓ profile
    · reset
    · admin
    · mailhog
    · phpmyadmin
    · nginx
    ✓ theme  (mandatory)
    ✓ settings  (mandatory)
    ✓ session_type  (mandatory)
      ✓ session_redis
      · session_filesystem

  Validating configuration... satisfiable

  Apply this configuration? (attach features to product) [y/N]: y

    splent-io/splent_feature_auth@v1.19.1
    splent-io/splent_feature_profile@v1.5.7
    splent-io/splent_feature_public@v1.7.3
    splent-io/splent_feature_redis@v1.5.7
    splent-io/splent_feature_session_redis@v1.1.2
    splent-io/splent_feature_settings@v0.4.2
    splent-io/splent_feature_theme@v0.13.0

  Configuration applied.

  Next: download and link features with:
     splent product:resolve
```
{: .e2e-expect}

Watch what happens. When you pick `session_redis`, the configurator already knows it requires `redis` and selects it for you. Answering `y` to a feature that needs another one, such as `confirmemail`, likewise pulls in `mail` (the prompt announces it with `requires: + mail`). These constraints come from the UVL model of the SPL, and the configuration is checked against all of them before anything is written.

Each feature is pinned to the newest version already in your cache (`.splent_cache/features/`). Only when the cache has no copy of a feature does the configurator ask PyPI for its latest release. After you confirm, {% include splent.html %} writes the selection to `pyproject.toml`.

---

## Step 5. Resolve features

```bash
splent product:resolve
```
{: .e2e-cli data-e2e="t1-resolve"}

```
  product:resolve  my_first_app

  Editable features (0)
    (none)

  Pinned features (7)
⬇️ Cloning splent-io/splent_feature_auth@v1.19.1
✅ Feature 'splent-io/splent_feature_auth@v1.19.1' cloned successfully (ssh://git@git.splent.io:2223/splent-io/splent_feature_auth.git).
🔒 Cached (read-only) at: /workspace/.splent_cache/features/splent_io/splent_feature_auth@v1.19.1
    ✓  auth           v1.19.1  cloned
...
  Synced 7 features.
```
{: .e2e-expect}

This downloads each pinned feature into `.splent_cache/` and creates the `features/` directory inside the product, with one link per feature pointing at its location (the workspace root for an editable feature, `.splent_cache/` for a pinned one). After this step, the product has all its dependencies resolved and ready for the build.

{: .note }
> **Network step.** Pinned features are cloned from [git.splent.io](https://git.splent.io) into `.splent_cache/` the first time they are resolved, over SSH if your key is registered there and over HTTPS otherwise. The `cloned successfully (...)` line shows the URL that was used, `ssh://...` or `https://...`, and both are fine. It needs network access and can take a little while on the first run. Already-cached versions resolve instantly.

---

## Step 6. Derive and launch the product

```bash
splent product:derive --dev
```
{: .e2e-cli data-e2e="t1-derive" data-timeout="3600"}

{: .warning }
> **Heavy step. This can take several minutes.** `product:derive` builds the web image, pulls the images of the services the product runs next to it (MariaDB, Redis and a Selenium grid for browser tests), installs every feature, runs migrations and starts the server. On a first run (cold Docker cache, images to download) expect a long wait; later runs are much faster thanks to layer caching. If the terminal seems stuck mid-build, it is still working, so let it finish.

This is the main build command. It performs these steps.

1. **Pre-flight**. Validates the feature selection against the UVL model, checks feature contracts for conflicts and checks that the product's ports are free
2. **Resolve**. Makes sure every feature is downloaded and linked (Step 5)
3. **Environment**. Generates the product's `.env` files and merges in the variables each feature declares
4. **Containers**. Builds the web image and starts the feature stacks (Redis) and the product containers (web, database, Selenium)
5. **Application**. Inside the web container, installs the features, compiles their frontend assets, waits for the database, runs migrations in UVL order, **seeds the database** the first time, and starts Flask with auto-reload
6. **Port**. Prints where the product is listening

When it finishes you see this.

```
  Product:  my_first_app
  Env:      dev
  Port:     5591 -> 5000

  URL: http://localhost:5591

  my_first_app (dev) derived successfully.
```
{: .e2e-expect}

The port is derived from the product name, so `my_first_app` is always on `5591`.

{: .note }
> If a derive is interrupted (for example, the network drops while images are downloading), run the same command again. It picks up where it left off.

---

## Step 7. Open the browser

Open [http://localhost:5591](http://localhost:5591). You land on the public home page, provided by `splent_feature_public` inside the site shell of `splent_feature_theme`. Click **Log in** (or go to `/login`, provided by `splent_feature_auth`) and sign in with the test user the derive seeded.

- Email is `user1@example.com`
- Password is `1234`

The authentication system, public pages, session management, and profile editing (`/profile/edit`) are all working, composed from independent features.

{: .note }
> The seed runs automatically the first time the database is created. To wipe the data and seed again at any point, run `splent db:seed --reset -y`.

---

## Step 8. Stop the product

```bash
splent product:down --dev
```
{: .e2e-cli data-e2e="t1-down"}

This stops all Docker containers for the product. Your data stays in the database volume, so the next start picks up where you left it.

To bring the product back later, run `splent product:derive --dev` again. With the images already built and the features cached, it is much faster than the first run.

---

## What you learned

| Concept | Summary |
|---------|---------|
| **SPL** | A reusable feature model that defines features and their constraints |
| **Product** | A concrete application derived from an SPL with a specific feature selection |
| **Configure** | Interactive selection of features with automatic constraint propagation |
| **Derive** | End-to-end build (infrastructure, dependencies, database, server) |

---

## Next

Continue with Tutorial 2, [Exploring your product](/tutorials/exploring), to learn the inspection tools that show you exactly how your product is composed.
