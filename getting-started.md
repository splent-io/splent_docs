---
layout: default
title: Getting started
nav_order: 2
---

# Getting started
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Install the {% include splent.html %} development environment. You clone the framework and the CLI, start the CLI's container and check that it answers.
{: .fs-4 .fw-300 }

---

## Requirements
{: #system-requirements }

You need Git, GNU Make and Docker with Compose v2, on Linux, macOS or Windows with WSL. Give Docker at least **4 CPUs and 8 GB of memory**, and keep about **20 GB of free disk**. With less, `product:derive` tends to stop halfway.

You need no account. Every {% include splent.html %} repository is public. To push and release your own features, see [The forge token](/cli/env/tokens#the-forge-token).

### Windows

Install **WSL** from PowerShell, and reboot if Windows asks.

```
wsl --install
```

Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) and enable your distribution in **Settings → Resources → WSL Integration**. Then open **Ubuntu** from the Start Menu and install the rest.

```
sudo apt update && sudo apt install -y make git
```

> From here on, run every command **inside WSL**, not in PowerShell.
{: .important}

To give Docker more resources, set `memory` and `processors` in the `.wslconfig` file of your Windows user folder.

### Linux

Install Docker Engine and the Compose v2 plugin with the [official guide for your distribution](https://docs.docker.com/engine/install/). Then start it and let your user run it without `sudo`.

```
sudo systemctl enable --now docker
sudo usermod -aG docker $USER
newgrp docker        # or log out and back in
```

Install Make and Git.

```
sudo apt update && sudo apt install -y make git    # Debian, Ubuntu
sudo dnf install -y make git                       # Fedora
sudo pacman -S --needed make git                   # Arch
```

### macOS

Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) and set its memory in **Settings → Resources**, or use colima with `colima start --cpu 4 --memory 8`.

### Check it

```
docker ps
docker compose version
make --version
git --version
```

---

## Configure Git

The CLI container mounts your `~/.gitconfig` and `~/.ssh`. If `~/.gitconfig` does not exist, Docker creates it as an empty **directory**, and Git breaks inside the container. Create the file and set your identity before `make setup`. The first line removes `~/.gitconfig` only when it is a directory.

```
[ -d ~/.gitconfig ] && rmdir ~/.gitconfig
touch ~/.gitconfig
git config --global user.name "Your Name"
git config --global user.email "your_email@example.com"
```

Check that it is a regular file, not a directory.

```
ls -l ~/.gitconfig
```

> `make preflight`, in `splent_cli`, checks Docker, Compose, `~/.gitconfig` and `~/.ssh`. `make setup` and `make cli` run it first.
{: .note}

---

## Create the workspace

The **workspace** is the directory that holds the framework, the CLI and your products. A server that only runs a product does not need it (see [Deploying from a clone](/foundations/build-deploy-release#deploying-from-a-clone)).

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
> git clone ssh://git@git.splent.io:443/splent-io/splent_framework.git
> git clone ssh://git@git.splent.io:443/splent-io/splent_cli.git
> ```
{: .important}

Your workspace now looks like this.

```
splent_workspace/
  splent_framework/       # Runtime core
  splent_cli/             # Command-line interface
```

Your products will sit next to them.

---

## Start Docker

```
cd splent_cli
make setup
```
{: .e2e-host data-e2e="gs-setup" data-timeout="2400"}

This builds the CLI container and drops you into its shell.

```
(detached) /workspace$
```

{: .note }
> **The first run takes several minutes**, because it builds the CLI image. If the terminal looks idle, the build is still working.

Run every command from here on inside this container.

`/workspace` is your `splent_workspace` folder. Edit the code with the editor on your machine and run `splent` in the container. Changes on either side show up on the other at once.

`(detached)` means no product is selected. When you select one, its name appears there and most commands act on it.

---

## Check the installation

```
splent version
```
{: .e2e-cli data-e2e="gs-version"}

```
SPLENT workspace snapshot
────────────────────────────────────────────────────────
  CLI            1.80.0
  Framework      1.41.0      ✔ compatible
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

`not fetched` is expected. The model is downloaded in Tutorial 1.

Type `exit` to leave the container, and run `make cli` from `splent_cli` to come back.

---

## Next steps

Go to the [Tutorials](/tutorials) and create your first product.
