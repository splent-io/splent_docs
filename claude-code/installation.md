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

## Requirements

- [Claude Code](https://claude.com/claude-code) installed and signed in.
- A SPLENT workspace, a folder containing `splent_cli`, `splent_framework`
  and your products (see [Getting started](../getting-started)). SPL models
  are working copies `splent_spl_<name>/` or cached under
  `.splent_cache/spls/`; no catalog repository is needed.
- The SPLENT CLI container running (`make cli` / `make setup` from `splent_cli`).
  The skills call `splent` through `docker exec splent_cli_container splent …`.

## Install

From inside Claude Code, add the marketplace and install the plugin.

```text
/plugin marketplace add https://git.splent.io/splent-io/splent_claude.git
/plugin install splent@diverso-lab
```

The plugin lives on SPLENT's own forge, `git.splent.io`, so the marketplace
is added by its full git URL. The `owner/repo` shorthand only resolves
against GitHub, where the plugin is not published.

That's it. No per-project configuration is needed, and the plugin works in any
SPLENT workspace.

{: .note }
> Newly installed plugins activate in the **next** Claude Code session. Restart
> Claude Code (or start a new session) for the skills to become available.

## Verify

```text
/plugin                       # opens the plugin manager UI
```

Or run the check from a terminal.

```bash
claude plugin details splent
```

You should see four skills (`feature`, `product`, `doctor`, `conventions`)
under the `splent@diverso-lab` plugin.

## Update

```text
/plugin marketplace update diverso-lab
/plugin install splent@diverso-lab
```

## Uninstall

```text
/plugin uninstall splent@diverso-lab
```

## How it works under the hood

- The plugin ships **skills** (`skills/<name>/SKILL.md`), not new binaries. They
  guide Claude through SPLENT workflows and drive the existing `splent` CLI.
- Because a plugin cannot inject a global `CLAUDE.md`, the framework conventions
  are shipped as the model-invocable **conventions** skill, which Claude consults
  automatically whenever you work in a SPLENT codebase.
- Token cost is tiny. Only the skill descriptions are always-on (~900 tokens);
  each skill's full instructions load only when it fires.
