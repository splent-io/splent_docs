---
layout: default
title: Windows development environment
nav_order: 20
---

# Windows development environment
{: .no_toc }

This guide explains how to prepare a Windows machine to run {% include splent.html %}.  
The development environment relies on **WSL**, **Docker Desktop**, and **GitHub SSH access**.
{: .fs-4 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Install WSL

First install **Windows Subsystem for Linux (WSL)** and a Linux distribution such as Ubuntu.

Open **PowerShell** and run:

```
wsl --install
```

After installation, reboot your computer if required.

Once installed, you can open your Linux environment in several ways:

- Search **Ubuntu** in the Start Menu
- Run from PowerShell:

```
wsl
```

This opens the Linux shell where all {% include splent.html %} commands must be executed.

> All SPLENT commands must run **inside WSL**, not in PowerShell.
{: .important}

---

## Install Docker Desktop

Download and install **Docker Desktop for Windows**.

```
https://www.docker.com/products/docker-desktop/
```

After installation, enable integration with WSL.

Open Docker Desktop and go to:

```
Settings → Resources → WSL Integration
```

Enable integration with your Linux distribution (for example **Ubuntu**).

Verify Docker works inside WSL:

```
docker --version
docker ps
```

---

## Configure SSH access to GitHub

To clone the {% include splent.html %} repositories using SSH, configure an SSH key inside WSL.

Test the connection:

```
ssh -T git@github.com
```

If everything is configured correctly, GitHub will confirm the authentication.

You can now continue with the {% include splent.html %} installation guide.