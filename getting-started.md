---
layout: default
title: Getting started
nav_order: 2
---

# Getting started
{: .no_toc }

Install the {% include splent.html %} development environment.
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

Before continuing, ensure that the following tools are installed.

- Git
- Docker
- GNU Make

Docker needs room to work. A running product is several containers at once (the CLI, the web app, MariaDB, Redis and a Selenium grid), and the first image builds are heavy. Give Docker at least **4 CPUs and 8 GB of memory**, and keep about **20 GB of free disk** for images and volumes. These are recommendations, not hard limits, but a smaller Docker VM tends to make `product:derive` stop halfway.

- **Docker Desktop** (macOS, Windows). Open Settings and then Resources.
- **colima** (macOS). `colima start --cpu 4 --memory 8`, after `colima stop` if it is already running.
- **WSL** (Windows). The `memory` and `processors` keys of `.wslconfig` in your Windows user folder.
- **Docker Engine** (Linux). It uses the machine's own resources, so there is nothing to set.

An SSH key registered on [git.splent.io](https://git.splent.io) is optional. Every
{% include splent.html %} repository is public, so cloning works over HTTPS without
any account. You only need SSH (or a token) later, to push and release your own
features.

On Windows, also ensure the following.

- WSL is installed
- Docker Desktop is integrated with WSL
- Git is configured

Detailed per-platform setup guides are available.

- [Linux development environment (Docker Engine + Make + Git)]({% link linux-environment.md %})
- [Windows development environment (WSL + Docker + Git)]({% link windows-environment.md %})

---

## Configure Git (all platforms)

{% include splent.html %} runs inside a container that bind-mounts your
`~/.gitconfig` and `~/.ssh` from the host. If `~/.gitconfig` does **not** exist,
Docker creates it as an empty **directory**, which breaks Git inside the
container. This is the most common cause of `feature:clone` / `feature:install`
failures.

Before running `make setup`, make sure the file exists and configure your identity.
The first line only removes `~/.gitconfig` when it is a directory, so an existing
configuration is kept.

```
[ -d ~/.gitconfig ] && rm -rf ~/.gitconfig
touch ~/.gitconfig
git config --global user.name "Your Name"
git config --global user.email "your_email@example.com"
```

Verify that `~/.gitconfig` is a file.

```
ls -l ~/.gitconfig
```

It should appear as a regular file, not a directory.

> The host pre-flight (`make preflight`, and automatically before `make setup` /
> `make cli`) checks this for you and warns if `~/.gitconfig` or `~/.ssh` are in
> a state that would break feature cloning.
{: .note}

---

## Create the workspace

{% include splent.html %} is not a single repository. It is an ecosystem, and all components live in a single root directory called the **workspace**.

The workspace is where products are developed. A server that only runs a finished product needs none of this, just Docker and a clone of the product, whose `deploy/` directory it starts with `docker compose up -d` (see [Deploying from a clone](/foundations/build-deploy-release#deploying-from-a-clone)).

```
mkdir splent_workspace
cd splent_workspace
```
{: .e2e-host data-e2e="gs-workspace"}

---

## Clone repositories

```
git clone https://git.splent.io/splent-io/splent_framework.git
git clone https://git.splent.io/splent-io/splent_cli.git
```
{: .e2e-host data-e2e="gs-clone"}

> If you have SSH access, clone via SSH instead.
> ```
> git clone ssh://git@git.splent.io:2223/splent-io/splent_framework.git
> git clone ssh://git@git.splent.io:2223/splent-io/splent_cli.git
> ```
{: .important}

Your workspace now looks like this.

```
splent_workspace/
  splent_framework/       # Runtime core
  splent_cli/             # Command-line interface
```

Two repositories, plus your products. A product records the DOI of the
[variability model](/foundations/sources-of-truth/uvl) it derives from in
its own `pyproject.toml`, and the CLI downloads it once from UVLHub into
`.splent_cache/spls/`. The CLI already knows the sample product line the
tutorials use, `sample_splent_spl`, so a new workspace can list and use it
straight away.

Features are cloned from [git.splent.io](https://git.splent.io) by default,
over SSH when your key is registered there and over HTTPS otherwise. You do
not need to configure anything for that.

---

## Start Docker

```
cd splent_cli
make setup
```
{: .e2e-host data-e2e="gs-setup" data-timeout="2400"}

This builds Docker containers and drops you into the CLI shell.

```
(detached) /workspace$
```

{: .note }
> **This is the heavy step, so be patient.** The first `make setup` builds the CLI image from scratch (Python 3.13, Java/PlantUML, Node.js, the Docker CLI and all dependencies), so it downloads and compiles a lot. Expect several minutes on a first run depending on your machine and connection. Subsequent runs are cached and start almost instantly. If the terminal looks idle, the build is still working, so let it finish.

You are now inside the {% include splent.html %} environment. Every command from this point runs inside this container.

---

## Check the installation

```
splent version
```
{: .e2e-cli data-e2e="gs-version"}

```
SPLENT workspace snapshot
────────────────────────────────────────────────────────
  CLI            1.33.1
  Framework      1.18.1      ✔ compatible
  Python         3.13.16
  Product        (not selected)
────────────────────────────────────────────────────────
  Fingerprint  <hash>
```
{: .e2e-expect}

```
splent spl:list
```
{: .e2e-cli data-e2e="gs-spl-list"}

```
  SPL models (1)

  sample_splent_spl  not fetched  v4
                     Sample SPLENT app, the product line the tutorials use
```
{: .e2e-expect}

`not fetched` is expected. The model is downloaded from UVLHub the first time a
product uses it, in Tutorial 1.

To leave the container, type `exit`. To come back later, run `make cli` from
`splent_cli`.

---

## Next steps

You're ready. Head to the [Tutorials](/tutorials) to create your first product.
