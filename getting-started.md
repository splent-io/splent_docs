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

See the detailed Windows setup guide: [Windows development environment (WSL + Docker + Git)]({% link windows-environment.md %})

---

## Workspace

{% include splent.html %} is not a single repository — it is an ecosystem. All components live in a single root directory called the **workspace**:

```
mkdir splent_workspace
cd splent_workspace
```

---

## Clone repositories

Clone the two core repositories:

```
git clone https://github.com/diverso-lab/splent_framework.git
git clone https://github.com/diverso-lab/splent_cli.git
```

> If you have SSH access to the repositories, clone via SSH instead:
> ```
> git clone git@github.com:diverso-lab/splent_framework.git
> git clone git@github.com:diverso-lab/splent_cli.git
> ```
{: .important}

Your workspace now looks like:

```
splent_workspace/
  splent_framework/
  splent_cli/
```

---

## Set up Docker

Enter the {% include splent_cli.html %} and run the setup:

```
cd splent_cli
make setup
```

This builds Docker containers and drops you into the CLI shell:

```
(detached) /workspace$
```

You are now inside the {% include splent.html %} environment. Every command from this point runs inside this container.

---

## Create an SPL

Before creating a product, you need a **Software Product Line** (SPL). The SPL defines which features exist and how they can be combined. It lives in the **SPL catalog** (`splent_catalog/`):

```
splent spl:create sample_splent_spl
```

This creates `splent_catalog/sample_splent_spl/` with a blank UVL template and a `metadata.toml`.

If the SPL is already published on [UVLHub](https://uvlhub.io), download it instead:

```
splent spl:fetch sample_splent_spl
```

Otherwise, edit the UVL manually at `splent_catalog/sample_splent_spl/sample_splent_spl.uvl`:

```uvl
features
    sample_splent_spl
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

These constraints mean: `profile` requires `auth`, and both `confirmemail` and `reset` require `mail` and `auth`.

You can list available SPLs at any time:

```
splent spl:list
```

---

## Create a product

A product is a **configuration** of an SPL — a selection of features.

```
splent product:create sample_splent_app
```

The CLI asks which SPL to use:

```
  Available SPLs:
    1. sample_splent_spl
    0. No SPL (empty product)

  Select SPL [0]: 1
```

Or pass it directly: `splent product:create sample_splent_app --spl sample_splent_spl`

Select the product:

```
splent product:select sample_splent_app
```

The prompt changes:

```
(sample_splent_app) /workspace$
```

---

## Configure features

Use the **interactive configurator** to select features with constraint propagation:

```
splent product:configure
```

```
  🧬 SPL Configurator — sample_splent_spl

  Mandatory (auto-selected):
    ✅ auth
    ✅ public

  Optional features:

    Include redis? [y/N]: y
    Include mail? [y/N]: y
    Include confirmemail?  (requires: mail ✅, auth ✅) [y/N]: y
    Include profile?  (requires: auth ✅) [y/N]: y
    Include reset?  (requires: mail ✅, auth ✅) [y/N]: y

  Configuration:
    ✅ auth (mandatory)
    ✅ public (mandatory)
    ✅ redis
    ✅ mail
    ✅ confirmemail
    ✅ profile
    ✅ reset

  Validating... ✅ satisfiable
  Apply? [y/N]: y

  ✅ Configuration applied.
```

The configurator:
- Auto-selects mandatory features
- Shows dependency requirements for each optional feature
- Propagates constraints in real time (selecting `reset` auto-selects `mail` if not yet selected)
- Validates the full configuration with [Flamapy](https://www.flamapy.org) before applying
- Attaches all selected features to the product

Alternatively, attach features manually:

```
splent feature:attach splent-io/splent_feature_auth v1.2.9
splent feature:attach splent-io/splent_feature_profile v1.2.9
```

---

## Validate

Before deriving, verify that the configuration is valid:

```
splent uvl:check
```

```
OK: configuration is satisfiable.
```

Check for conflicts between feature contracts:

```
splent feature:diff --all
```

```
✅ No conflicts detected.
```

Inspect the load order:

```
splent feature:order --short
```

```
  #    Feature                     Requires
  1    splent_feature_auth         —
  2    splent_feature_public       —
  3    splent_feature_mail         —
  4    splent_feature_confirmemail splent_feature_mail, splent_feature_auth
  5    splent_feature_redis        —
  6    splent_feature_profile      splent_feature_auth
  7    splent_feature_reset        splent_feature_mail, splent_feature_auth
```

---

## Derive the product

Launch with a single command:

```
splent product:derive --dev
```

This runs pre-flight checks automatically, then:

| Step | What it does |
|------|-------------|
| `product:sync` | Downloads all declared features |
| `product:env --generate --all --dev` | Generates `.env` files |
| `product:env --merge --dev` | Merges feature env vars |
| `product:up --dev` | Starts Docker containers |
| `product:run --dev` | Runs migrations, activates features |
| `product:port` | Prints the URL |

```
✅ Product derived successfully.
```

Open the printed URL in your browser.

---

## Deploy to production

```
splent product:derive --prod
```

| Step | What it does |
|------|-------------|
| `product:build` | Merges env + compose, builds multi-stage Docker image |
| `product:deploy` | Prompts for credentials, starts production containers with health checks |

Production uses separate files (`.env.deploy`, `docker-compose.deploy.yml`) and container names (`_deploy` suffix) to avoid collisions with development.

```
splent product:down --prod    # stop production
splent product:deploy --ci    # non-interactive for CI/CD
```

---

## SPL derivation in a nutshell

```
spl:create            → define the SPL (features + constraints)
product:create --spl  → scaffold a product from the SPL
product:configure     → interactive feature selection with constraint propagation
uvl:check             → prove the configuration is satisfiable        ┐
feature:diff --all    → prove there are no inter-feature conflicts     ┤ pre-flight
feature:order         → inspect the derived load order                 ┘
product:derive --dev  → install, build, and launch (development)
product:derive --prod → build image and deploy (production)
```
