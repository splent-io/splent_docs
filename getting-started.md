---
layout: default
title: Getting started
nav_order: 2
---

# Getting started
{: .no_toc }

Install the {% include splent.html %} development environment in under 5 minutes.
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
- SSH configured with the forge
- GNU Make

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

Before running `make setup`, create the file manually and configure your identity.

```
rm -rf ~/.gitconfig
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

```
mkdir splent_workspace
cd splent_workspace
```

---

## Clone repositories

```
git clone https://git.splent.io/splent-io/splent_framework.git
git clone https://git.splent.io/splent-io/splent_cli.git
```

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

Two repositories, plus your products. There is no catalog repository to
clone. A product records the DOI of the
[variability model](/foundations/sources-of-truth/uvl) it derives from in
its own `pyproject.toml`, and the CLI downloads it once from UVLHub into
`.splent_cache/spls/`.

---

## Start Docker

```
cd splent_cli
make setup
```

This builds Docker containers and drops you into the CLI shell.

```
(detached) /workspace$
```

{: .note }
> **This is the heavy step, so be patient.** The first `make setup` builds the CLI image from scratch (Python 3.13, Java/PlantUML, Node.js, the Docker CLI and all dependencies), so it downloads and compiles a lot. Expect several minutes on a first run depending on your machine and connection. Subsequent runs are cached and start almost instantly. If the terminal looks idle, the build is still working, so let it finish.

You are now inside the {% include splent.html %} environment. Every command from this point runs inside this container.

---

## Next steps

You're ready. Head to the [Tutorials](/tutorials) to create your first product.
