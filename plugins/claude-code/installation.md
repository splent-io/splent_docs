---
layout: default
title: Installation
parent: Claude Code
grand_parent: Plugins
nav_order: 1
permalink: /claude-code/installation
---

# Installation
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Install the `splent` plugin once and it works in any SPLENT workspace. Type this inside Claude Code, then restart it or start a new session.

```text
/plugin marketplace add https://git.splent.io/splent-io/splent_claude.git
/plugin install splent@diverso-lab
```

## Requirements

- [Claude Code](https://claude.com/claude-code), installed and signed in.
- A SPLENT workspace, the folder that holds `splent_cli`, `splent_framework` and your products. See [Getting started](../getting-started).
- The CLI container running, with `make setup` or `make cli` from `splent_cli`.

## Checking the install
{: #verify }

```bash
claude plugin details splent
```

You should see four skills, `feature`, `product`, `doctor` and `conventions`, under `splent@diverso-lab`. In Claude Code, `/plugin` opens the plugin manager.

The skill descriptions are always loaded. The full instructions of a skill load when it runs.

## Updating and uninstalling
{: #update }

```text
/plugin marketplace update diverso-lab
/plugin install splent@diverso-lab
```

```text
/plugin uninstall splent@diverso-lab
```
