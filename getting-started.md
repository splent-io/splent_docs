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

## Create the workspace

{% include splent.html %} is not a single repository — it is an ecosystem. All components live in a single root directory called the **workspace**:

```
mkdir splent_workspace
cd splent_workspace
```

---

## Clone repositories

```
git clone https://github.com/diverso-lab/splent_framework.git
git clone https://github.com/diverso-lab/splent_cli.git
git clone https://github.com/splent-io/splent_catalog.git
```

> If you have SSH access, clone via SSH instead:
> ```
> git clone git@github.com:diverso-lab/splent_framework.git
> git clone git@github.com:diverso-lab/splent_cli.git
> git clone git@github.com:splent-io/splent_catalog.git
> ```
{: .important}

Your workspace now looks like:

```
splent_workspace/
  splent_framework/       # Runtime core
  splent_cli/             # Command-line interface
  splent_catalog/         # SPL definitions (UVL feature models)
```

---

## Start Docker

```
cd splent_cli
make setup
```

This builds Docker containers and drops you into the CLI shell:

```
(detached) /workspace$
```

{: .note }
> **This is the heavy step — be patient.** The first `make setup` builds the CLI image from scratch (Python 3.13, Java/PlantUML, Node.js, the Docker CLI and all dependencies), so it downloads and compiles a lot. Expect several minutes on a first run depending on your machine and connection. Subsequent runs are cached and start almost instantly. If the terminal looks idle, the build is still working — let it finish.

You are now inside the {% include splent.html %} environment. Every command from this point runs inside this container.

---

## Next steps

You're ready. Head to the [Tutorials](/tutorials) to create your first product.
