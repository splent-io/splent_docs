---
layout: default
title: Getting started
nav_order: 2
---

# Getting started
{: .no_toc }

This section describes how to set up the {% include splent.html %} development environment: create the workspace, clone the repositories, initialize Docker, and derive a first product.
After completing these steps, the environment is ready for development.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## System requirements

{% include splent.html %} runs natively on Linux and macOS.

If you are using Windows, you must work inside **WSL (Windows Subsystem for Linux)**.
All commands in this guide must be executed inside the Linux terminal provided by WSL, not in PowerShell.

Before continuing, ensure that the following tools are installed:

- Git
- Docker
- SSH configured with GitHub
- GNU Make

On Windows, also ensure that:

- WSL is installed
- Docker Desktop is integrated with WSL
- Git is configured

👉 See the detailed Windows setup guide: [Windows development environment (WSL + Docker + Git)]({% link windows-environment.md %})


---

## Workspace

{% include splent.html %} is not a single repository, but rather an ecosystem composed of two basic components: the {% include splent_framework.html %} and the {% include splent_cli.html %}. For everything to work coherently, it is necessary to have a single root directory where all repositories are placed and where the products and functions that are created are also stored.

That root directory is the `workspace`.

First, create it:

```
mkdir splent_workspace
cd splent_workspace
```

---

## Configure SSH access to GitHub (DiversoLab developers only)

> This step is only required for DiversoLab developers who have write access to the {% include splent.html %} repositories and need to modify the CLI,
> the framework, or other core components of the ecosystem.
> If you are only using {% include splent.html %} to develop products, you can skip this section.
{: .important}

To clone the {% include splent.html %} repositories using SSH, configure an SSH key.

Generate a key:

```
ssh-keygen -t ed25519 -C "your_email@example.com"
```

Start the SSH agent and add the key:

```
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

Copy the public key and add it to your GitHub account:

```
cat ~/.ssh/id_ed25519.pub
```

Then add the key in:

```
GitHub → Settings → SSH and GPG keys → New SSH key
```

Test the connection:

```
ssh -T git@github.com
```

If everything is configured correctly, GitHub will confirm the authentication.

---

## Clone repositories

{% include splent.html %} is divided into two separate repositories. Each one plays a different role within the ecosystem, and all of them must be present in the workspace for the {% include splent_cli.html %} and {% include splent_framework.html %} to function correctly.

Clone them into the workspace:

```
git clone https://github.com/diverso-lab/splent_framework.git
git clone https://github.com/diverso-lab/splent_cli.git
```

> If you are an authorized {% include splent.html %} developer and have SSH access to the repositories, clone them using SSH instead of HTTPS:
> ```
> git clone git@github.com:diverso-lab/splent_framework.git
> git clone git@github.com:diverso-lab/splent_cli.git
> ```
{: .important}

Once cloned, your workspace will have this minimal structure:

```
splent_workspace/
  splent_framework/
  splent_cli/
```

---

## Setting up the Docker environment

The {% include splent.html %} ecosystem uses its own Docker environment to run the {% include splent_cli.html %} and products in an isolated and consistent manner.
To activate it for the first time, enter the `splent_cli` repository and run:

```
cd splent_cli
make setup
```

These actions set up the entire {% include splent.html %} ecosystem in Docker and take us to the {% include splent_cli.html %}. Once inside, you will see a prompt similar to:

```
(detached) /workspace$
```

At that point, you are already working within the official {% include splent.html %} environment, with Python, Docker, and all paths configured correctly. From there, you can create products, features, and run any {% include splent.html %} command.

---

## Create a product

When you first enter the {% include splent_cli.html %}, you will see that it appears in `detached` mode.
This simply means that the {% include splent_cli.html %} is not yet associated with any product within the workspace.

To create a product called `sample_splent_app`, run:

```
splent product:create sample_splent_app
```

> This command generates the full scaffolding for the product within the workspace:
>
> - Standard folder structure (`src/`, `scripts/`, `docker/`, `entrypoints/`)
> - Product `pyproject.toml` (empty feature registry, with `spl` reference)
> - Docker Compose files and startup scripts
> - Minimum configuration for the product to run
{: .important}

Once created, select it as the active product:

```
splent product:select sample_splent_app
```

From that moment on, the prompt reflects the active product:

```
(sample_splent_app) /workspace$
```

---

## Add features

A freshly created product has an empty feature list. You add features using `feature:attach` (for a versioned release from the cache) or `feature:add` (for an editable local feature).

Attach all seven features that make up `sample_splent_app`:

```
splent feature:attach splent-io/splent_feature_redis v1.2.7
splent feature:attach splent-io/splent_feature_public v1.2.7
splent feature:attach splent-io/splent_feature_mail v1.2.7
splent feature:attach splent-io/splent_feature_confirmemail v1.2.7
splent feature:attach splent-io/splent_feature_auth v1.2.7
splent feature:attach splent-io/splent_feature_profile v1.2.7
splent feature:attach splent-io/splent_feature_reset v1.2.7
```

Each command:
- Registers the feature in `pyproject.toml`
- Creates a symlink in `features/<namespace>/`
- Records the feature in `splent.manifest.json` with state `declared`

To verify the lifecycle state of all features at any time:

```
splent feature:status
```

---

## Set up the UVL

The UVL declares which features exist and their dependency constraints. Versions are managed separately in `pyproject.toml` via `feature:attach` — the UVL only captures structure and constraints.

The UVL does **not** live inside the product. It lives in the **SPL catalog** — a shared repository at workspace root (`splent_catalog/`) that contains SPL definitions. Each SPL has a `metadata.toml` and a `.uvl` file:

```
splent_catalog/
└── sample_splent_app/
    ├── metadata.toml              # DOI, mirror, description
    └── sample_splent_app.uvl      # The feature model
```

Products reference an SPL by name in `pyproject.toml`:

```toml
[tool.splent]
spl = "sample_splent_app"
```

Multiple products can derive from the same SPL — the variability model is shared, not duplicated per product.

There are two paths depending on whether the SPL's UVL is already published on UVLHub or not.

---

### Option A — The UVL is already published on UVLHub

If the SPL already has a DOI in its `metadata.toml` (as is the case for `sample_splent_app`), simply fetch the canonical UVL from UVLHub:

```
splent uvl:fetch
```

This downloads the UVL file into `splent_catalog/sample_splent_app/` and it is ready to use immediately. No manual editing needed.

---

### Option B — You are creating the UVL from scratch

If the SPL is brand new and no UVL has been published yet, create it using the `spl:create` command (available in detached mode):

```
splent spl:create sample_splent_app
```

This scaffolds the catalog entry. Then edit `splent_catalog/sample_splent_app/sample_splent_app.uvl` and declare all features and their dependency constraints:

```uvl
features
    sample_splent_app
        mandatory
            auth {org 'splent-io', package 'splent_feature_auth'}
        mandatory
            public {org 'splent-io', package 'splent_feature_public'}
        optional
            redis {org 'splent-io', package 'splent_feature_redis'}
        optional
            mail {org 'splent-io', package 'splent_feature_mail'}
        optional
            confirmemail {org 'splent-io', package 'splent_feature_confirmemail'}
        optional
            profile {org 'splent-io', package 'splent_feature_profile'}
        optional
            reset {org 'splent-io', package 'splent_feature_reset'}

constraints
	profile => auth
	confirmemail => mail
	reset => mail
	confirmemail => auth
	reset => auth
```

These constraints mean: `profile` requires `auth`, and both `confirmemail` and `reset` require `mail`. The SPLENT runtime will enforce this order automatically.

Once the UVL is ready, publish it to [UVLHub](https://uvlhub.io) and add the assigned DOI to the catalog's `metadata.toml`:

```toml
mirror = "uvlhub.io"
doi    = "10.5281/zenodo.19219696"
```

Then run `splent uvl:fetch` to keep the local copy in sync with the published version.

{: .note }
**Legacy support**: Products that still use `[tool.splent.uvl]` in their `pyproject.toml` (with the UVL file in `product/uvl/`) continue to work. All UVL commands resolve from the catalog first, then fall back to the legacy per-product location.

---

## Validate the product configuration

Before deriving a product, SPLENT requires that the configuration is **provably valid**. Two checks must pass:

### 1. Validate the UVL feature selection

```
splent uvl:check
```

This compares the features declared in `pyproject.toml` against the UVL constraints using [Flamapy](https://www.flamapy.org). It catches problems such as mandatory features missing, mutually exclusive features selected together, or unsatisfied cross-tree constraints.

```
OK: configuration is satisfiable.
```

Run `splent uvl:check` every time you add or remove a feature to make sure the product configuration stays valid.

### 2. Check for conflicts between feature contracts

```
splent feature:diff --all
```

This compares the contracts of all declared features and reports potential conflicts:

| Severity | Meaning |
|----------|---------|
| 🚨 ERROR | Route or blueprint name collision — Flask will fail to start. |
| ⚠️ WARNING | Model/service name collision or a declared dependency is missing from the product. |
| ℹ️ INFO | Shared hook slots or env vars — additive, worth reviewing. |

```
  ✅ No conflicts detected.
```

Only ERROR-level findings block derivation. Resolve any errors before proceeding.

### 3. Verify the load order

```
splent feature:order
```

Expected output:

```
  Feature load order — sample_splent_app
  ──────────────────────────────────────────────────────────────────
  #    Feature                                      Requires
  ──────────────────────────────────────────────────────────────────
  1    splent-io/splent_feature_redis@v1.2.7        —
  2    splent-io/splent_feature_public@v1.2.7       —
  3    splent-io/splent_feature_mail@v1.2.7         —
  4    splent-io/splent_feature_confirmemail@v1.2.7 splent_feature_mail
  5    splent-io/splent_feature_auth@v1.2.7         —
  6    splent-io/splent_feature_profile@v1.2.7      splent_feature_auth
  7    splent-io/splent_feature_reset@v1.2.7        splent_feature_mail

  UVL: sample_splent_app.uvl
```

For a more compact view, use `--short` (hides namespace and version) or combine `--no-namespace` / `--no-version` individually:

```
splent feature:order --short
```

```
  Feature load order — sample_splent_app
  ──────────────────────────────────────────────────────
  #    Feature                            Requires
  ──────────────────────────────────────────────────────
  1    splent_feature_redis               —
  2    splent_feature_public              —
  3    splent_feature_mail                —
  4    splent_feature_confirmemail        splent_feature_mail
  5    splent_feature_auth                —
  6    splent_feature_profile             splent_feature_auth
  7    splent_feature_reset               splent_feature_mail

  UVL: sample_splent_app.uvl
```

Dependencies always appear before the features that require them. This is the order used at runtime and when seeding the database.

---

## Derive the product

Once the product configuration is valid, derive and launch it with a single command:

```
splent product:derive --dev
```

`product:derive` is the super-command for SPL product derivation. It first re-runs the two pre-flight checks automatically — if either fails the pipeline is aborted before anything is installed or started. If both pass, it executes the full derivation pipeline:

| Step | What it does |
|------|-------------|
| 1. `product:sync` | Downloads and installs all declared features from the cache. |
| 2. `product:env --generate --all --dev` | Generates `.env` files for the product and each feature. |
| 3. `product:env --merge --dev` | Merges all feature env vars into the product `.env`. |
| 4. `product:up --dev` | Starts all Docker Compose stacks (Redis, Mailhog, etc.). |
| 5. `product:run --dev` | Starts the product container, runs migrations, activates features. |
| 6. `product:port` | Prints the URL and port the product is running on. |

Successful output ends with:

```
✅ Product derived successfully.
```

Open the browser and navigate to the printed URL.

{: .note }
The startup scripts inside the container automatically apply migrations and advance feature states to `migrated` and then `active`. You can check the state of each feature at any time with `splent feature:status`.

---

## Deploy to production

Once the product works in development, deploy it to production from the same workspace:

```
splent product:derive --prod
```

This runs the same pre-flight checks and then:

| Step | What it does |
|------|-------------|
| 1. `product:build` | Merges all feature `.env` and `docker-compose` files into single deploy-ready artifacts. Builds a multi-stage Docker image (Node.js for asset compilation at build time, slim Python runtime). |
| 2. `product:deploy` | Prompts for credentials marked as `<SET>`, starts production containers with health checks. |

The production environment uses separate files (`.env.deploy`, `docker-compose.deploy.yml`) and container names (`_deploy` suffix) to avoid collisions with development.

To stop production:

```
splent product:down --prod
```

For CI/CD pipelines, use `--ci` to read credentials from environment variables instead of interactive prompts:

```
splent product:deploy --ci
```

---

## SPL derivation in a nutshell

The full flow from empty workspace to running product follows the Software Product Line lifecycle:

```
product:create        → scaffold the product
feature:attach        → select features (declare the configuration)
UVL                   → formalise variability constraints
uvl:fetch             → download the canonical model
uvl:check             → prove the configuration is satisfiable        ┐
feature:diff --all    → prove there are no inter-feature conflicts     ┤ pre-flight
feature:order         → inspect the derived load order                 ┘
product:derive --dev  → install, build, and launch (development)
product:derive --prod → build image and deploy (production)
```

`product:derive` owns the last phase. The commands before it own the configuration phase. Keep both phases clean and the product is always derivable.
