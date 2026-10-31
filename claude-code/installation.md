---
layout: default
title: Installation
parent: Claude Code
nav_order: 1
permalink: /claude-code/installation
---

# Installation
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## Introduction

Install the `splent` plugin into Claude Code once, and it works in any SPLENT workspace. From inside Claude Code, add the marketplace and install the plugin.

```text
/plugin marketplace add https://git.splent.io/splent-io/splent_claude.git
/plugin install splent@diverso-lab
```

The plugin lives on SPLENT's forge, so you add the marketplace by its full git URL.

{: .note }
> A plugin activates in the next Claude Code session. Restart Claude Code, or start a new session.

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

## Updating and uninstalling
{: #update }

```text
/plugin marketplace update diverso-lab
/plugin install splent@diverso-lab
```

```text
/plugin uninstall splent@diverso-lab
```

## Under the hood

The plugin ships skills (`skills/<name>/SKILL.md`), not binaries. The framework conventions ship as the **conventions** skill, which Claude consults on its own. Only the skill descriptions are always loaded, about 900 tokens, and a skill's full instructions load when it fires.
