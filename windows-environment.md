---
layout: default
title: Windows development environment
nav_order: 20
---

# Windows development environment
{: .no_toc }

This guide explains how to prepare a Windows machine to run {% include splent.html %}.  
The development environment relies on **WSL** and **Docker Desktop**. SSH access to the git forge ([git.splent.io](https://git.splent.io), port 2223) is optional: every repository is public and the CLI clones over HTTPS when SSH is not set up. You need it only to push and release your own features.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Install WSL

First install **Windows Subsystem for Linux (WSL)** and a Linux distribution such as Ubuntu.

Open **PowerShell** and run the following command.

```
wsl --install
```

After installation, reboot your computer if required.

Once installed, you can open your Linux environment in several ways.

- Search **Ubuntu** in the Start Menu
- Run the `wsl` command from PowerShell

```
wsl
```

This opens the Linux shell where all {% include splent.html %} commands must be executed.

> All SPLENT commands must run **inside WSL**, not in PowerShell.
{: .important}

---

## Install GNU Make and Git

A fresh WSL distribution (for example Ubuntu) does **not** ship GNU Make by
default, and {% include splent.html %} is driven through `make`. Install the
build tools and Git inside WSL.

```
sudo apt update
sudo apt install -y make git
```

Verify they are available.

```
make --version
git --version
```

> Run these commands **inside WSL**, not in PowerShell.
{: .important}

---

## Install Docker Desktop

Download and install **Docker Desktop for Windows**.

```
https://www.docker.com/products/docker-desktop/
```

After installation, enable integration with WSL.

Open Docker Desktop and navigate to the WSL integration settings.

```
Settings → Resources → WSL Integration
```

Enable integration with your Linux distribution (for example **Ubuntu**).

Verify Docker works inside WSL.

```
docker --version
docker ps
```

---

## Configure Git

Before running {% include splent.html %}, ensure that your Git configuration file exists inside WSL.

In some Windows/WSL setups, Docker may mount `.gitconfig` as a directory instead of a file, which causes Git to fail inside containers.

To avoid this issue, create the file manually and configure your identity.

Run these commands inside WSL.

```
[ -d ~/.gitconfig ] && rm -rf ~/.gitconfig
touch ~/.gitconfig
git config --global user.name "Your Name"
git config --global user.email "your_email@example.com"
```

Verify that `.gitconfig` is a file.

```
ls -l ~/.gitconfig
```

It should appear as a regular file, not a directory.

Once this is done, you can continue with the {% include splent.html %} [installation guide]({% link getting-started.md %})
