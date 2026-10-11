---
layout: default
title: Installation
parent: Claude Code
nav_order: 1
permalink: /claude-code/installation
---

# Installation
{: .no_toc }

Install the `splent` plugin into Claude Code once, and it works in any SPLENT workspace.
{: .fs-5 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## Requirements

- [Claude Code](https://claude.com/claude-code) installed and signed in.
- A SPLENT workspace, the folder that holds `splent_cli`, `splent_framework` and your products (see [Getting started](../getting-started)). SPL models are working copies `splent_spl_<name>/` or cached under `.splent_cache/spls/`, so nothing else needs cloning.
- The CLI container running (`make setup` or `make cli` from `splent_cli`). The skills call `splent` through `docker exec splent_cli_container splent …`.

## Install

From inside Claude Code, add the marketplace and install the plugin.

```text
/plugin marketplace add https://git.splent.io/splent-io/splent_claude.git
/plugin install splent@diverso-lab
```

The plugin lives on SPLENT's forge, so the marketplace is added by its full git URL. The `owner/repo` shorthand resolves only against GitHub.

{: .note }
> A plugin activates in the **next** Claude Code session. Restart Claude Code, or start a new session, to get the skills.

## Verify

```text
/plugin                       # opens the plugin manager UI
```

Or from a terminal.

```bash
claude plugin details splent
```

You should see four skills (`feature`, `product`, `doctor`, `conventions`) under the `splent@diverso-lab` plugin.

## Update

```text
/plugin marketplace update diverso-lab
/plugin install splent@diverso-lab
```

## Uninstall

```text
/plugin uninstall splent@diverso-lab
```

## Under the hood

- The plugin ships **skills** (`skills/<name>/SKILL.md`), not binaries. They guide Claude through SPLENT workflows and drive the `splent` CLI.
- A plugin cannot add a global `CLAUDE.md`, so the framework conventions ship as the **conventions** skill, which Claude consults on its own in a SPLENT codebase.
- Only the skill descriptions are always loaded (about 900 tokens). A skill's full instructions load when it fires.
