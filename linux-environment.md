---
layout: default
title: Linux development environment
nav_order: 21
---

# Linux development environment
{: .no_toc }

This guide explains how to prepare a native Linux machine to run {% include splent.html %}.
The development environment relies on **Docker Engine**, **GNU Make**, and **access to the git forge (SSH or token)**.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Install Docker Engine

Install **Docker Engine** and the **Compose v2 plugin** following the official guide for your distribution.

```
https://docs.docker.com/engine/install/
```

After installing, make sure the daemon is running and that Compose v2 is available.

```
sudo systemctl enable --now docker
docker --version
docker compose version
```

> SPLENT requires **Compose v2** (the `docker compose` subcommand), not the legacy
> `docker-compose` binary.
{: .important}

### Run Docker without sudo

So that the CLI can talk to the Docker daemon, add your user to the `docker` group and re-log.

```
sudo usermod -aG docker $USER
newgrp docker        # or log out and back in
docker ps            # should work without sudo
```

---

## Install GNU Make

Most distributions ship Make in their base build tools.

```
# Debian / Ubuntu
sudo apt update && sudo apt install -y make git

# Fedora
sudo dnf install -y make git

# Arch
sudo pacman -S --needed make git
```

---

## Configure Git

Before running {% include splent.html %}, ensure that your Git configuration file
**exists as a file** in your home directory.

The CLI container bind-mounts `~/.gitconfig` (and `~/.ssh`) from the host. If
`~/.gitconfig` does **not** exist, Docker silently creates it as an empty
**directory**, which makes Git fail inside the container. This is the usual cause of
`feature:clone` / `feature:install` errors.

To avoid this, create the file and configure your identity.

```
touch ~/.gitconfig
git config --global user.name "Your Name"
git config --global user.email "your_email@example.com"
```

Verify that `~/.gitconfig` is a regular **file**, not a directory.

```
ls -l ~/.gitconfig
```

> If `ls` shows it as a directory (it starts with `d`), remove it first.
> ```
> rm -rf ~/.gitconfig
> touch ~/.gitconfig
> git config --global user.name "Your Name"
> git config --global user.email "your_email@example.com"
> ```
{: .important}

---

## Configure forge access

Features are cloned from whichever forge the workspace points at, `git.splent.io`
for splent and `github.com` by default. The CLI tries **SSH first** and falls back
to **HTTPS with a token**. Set up at least one of the two.

### Option A. SSH (recommended)

Make sure `~/.ssh` exists and contains a key registered with your forge.

```
ls -ld ~/.ssh                 # must exist as a directory
ssh-keygen -t ed25519 -C "your_email@example.com"   # if you have no key
cat ~/.ssh/id_ed25519.pub     # add this to your forge → Settings → SSH keys
ssh -T -p 2223 git@git.splent.io   # or: ssh -T git@github.com
```

> If `~/.ssh` does not exist on the host, Docker mounts an empty directory and
> SSH clones will not work. The CLI will then fall back to HTTPS.
{: .note}

### Option B. HTTPS token

Set `GITHUB_USER` and `SPLENT_FORGE_TOKEN` in your workspace `.env`. Run
`splent tokens:setup` for step-by-step instructions, then verify with
`splent check:github`.

---

## Verify your environment

From `splent_cli`, you can run the host pre-flight at any time.

```
make preflight
```

It checks that Docker is installed and running, that Compose v2 is available,
and that `~/.gitconfig` / `~/.ssh` are in a sane state for the container.

Once everything passes, continue with the {% include splent.html %} [installation guide]({% link getting-started.md %}).
