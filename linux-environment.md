---
layout: default
title: Linux environment setup
nav_order: 3
---

# Linux environment setup
{: .no_toc }

{% include splent.html %} requires a real Linux environment.  
If you are not using native Linux, you must run a virtual machine inside your workspace to ensure predictable Docker behavior and filesystem synchronization.

{: .note }
This setup guarantees that {% include splent.html %} behaves identically across Windows, macOS, and Linux.

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Platform compatibility

### Native Linux

If you are using Linux (Ubuntu, Debian, Arch, etc.), no virtual machine is required.  
You can continue directly with the Getting Started guide.

{: .important }
Docker must be installed and running on your system.

---

### Windows

Windows requires a virtual machine.

You must install:

- Vagrant  
- VirtualBox  

{: .warning }
WSL2 is **not officially supported** for {% include splent.html %}.  
Filesystem inconsistencies may cause unpredictable behavior.

---

### macOS (Intel x86_64)

If you use a Mac with an Intel processor:

Install:

- Vagrant  
- VirtualBox  

{: .note }
VirtualBox provides stable shared folder synchronization with `/workspace`.

---

### macOS (Apple Silicon – ARM64)

If you use a Mac with Apple Silicon (M1, M2, M3…):

Install:

- Vagrant  
- VMware Fusion (ARM-compatible)

{: .important }
VirtualBox is not supported on Apple Silicon for this setup.

---

## Download the official Vagrantfile

Inside your `splent_workspace`, download:


```
curl -fsSL https://docs.splent.io/assets/Vagrantfile -o Vagrantfile
```

Then start the machine:

```
vagrant up
vagrant ssh
```

{: .note }
The virtual machine automatically includes:

- Ubuntu 22.04 LTS  
- Docker + Docker Compose plugin  
- `/workspace` synchronized with your host  
- Environment ready to run {% include splent.html %}

---

Once inside the VM, return to the Getting Started guide and continue with repository cloning.

---

## What does the Vagrantfile actually do?

{: .note }
You do **not** need to understand or modify the Vagrantfile to use {% include splent.html %}.  
This section only explains its role at a high level.

The official Vagrantfile is designed to automatically adapt to your host platform and create a predictable Linux development environment.

In broad terms, it performs the following tasks:

### 1. Detects your host system

It determines:

- Whether you are on Windows or macOS  
- Whether your CPU architecture is AMD64 (Intel/AMD) or ARM64 (Apple Silicon)

Based on that detection, it selects:

- The correct Ubuntu base image  
- The appropriate virtualization provider (VirtualBox or VMware)

---

### 2. Chooses the correct VM provider

- **AMD64 hosts** → `ubuntu/jammy64` + VirtualBox  
- **ARM64 hosts** → ARM Ubuntu box  
  - On macOS ARM → VMware Desktop  
  - On other ARM hosts → compatible provider  

{: .important }
This ensures that the VM architecture matches your machine, avoiding cross-architecture instability.

---

### 3. Creates a fixed development network

The VM is assigned a static private IP:

```
10.10.10.10
```

This guarantees predictable access to services running inside Docker containers.

---

### 4. Synchronizes your workspace

The host folder (where your `splent_workspace` lives) is mounted inside the VM as:

```
/workspace
```

Depending on your platform, it uses:

- SMB (Windows)
- VirtualBox shared folders (macOS Intel / Linux)
- rsync (macOS ARM with VMware)

This avoids filesystem inconsistencies and symlink issues.

---

### 5. Copies your SSH and Git configuration

If present, the file automatically copies:

- `~/.ssh/id_rsa`
- `~/.ssh/id_rsa.pub`
- `~/.gitconfig`

This allows seamless cloning of private repositories from inside the VM.

---

### 6. Installs Docker inside the VM

The provisioning script:

- Installs Docker Engine
- Installs Docker Compose plugin
- Adds the `vagrant` user to the Docker group
- Configures SSH access for GitHub
- Automatically switches to `/workspace` on login

When provisioning finishes, the VM is fully ready to run {% include splent.html %} without manual configuration.

---

{: .note }
The goal of this Vagrantfile is not virtualization for its own sake.  
It exists to guarantee that every developer runs {% include splent.html %} inside an identical, reproducible Linux environment.