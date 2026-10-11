---
layout: default
title: Claude Code
nav_order: 9
has_children: true
permalink: /claude-code
---

# Claude Code for SPLENT
{: .no_toc }

The `splent` plugin teaches [Claude Code](https://claude.com/claude-code) how SPLENT is built (features, products, the SPL and its UVL model, per-feature migrations, the feature contract) and gives it skills that drive the `splent` CLI for you.
{: .fs-5 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## The idea

The CLI does the mechanics, such as scaffolding, env merge, links, migrations, derivation and releases. Claude Code adds the judgment. It writes idiomatic feature code and tests, runs the commands in the right order and recovers when something breaks.

## What you get

Four skills, installed as one plugin.

| Skill | Invoke | What it does |
|:------|:-------|:-------------|
| **feature** | `/splent:feature <description>` | Authors a feature end to end. Scaffolds it, writes models, services, routes, templates, hooks and tests, adds it to the SPL, installs it into the product, migrates and verifies. |
| **product** | `/splent:product <what you want>` | Creates, configures, derives, seeds and runs a product, or onboards an existing one. Picks the path from the current state. |
| **doctor** | `/splent:doctor [symptom]` | Diagnoses and fixes a failing derive, an unsatisfiable UVL, broken migrations, missing features, and link, cache, env, Docker or session problems. |
| **conventions** | _(automatic)_ | SPLENT knowledge Claude consults whenever you work in a SPLENT codebase, so the code it writes follows the real patterns. |

You do not have to type the slash commands. Describe what you want ("add a notes feature with title and body owned by the user") and Claude picks the skill.

## Quick install

```text
/plugin marketplace add https://git.splent.io/splent-io/splent_claude.git
/plugin install splent@diverso-lab
```

There is no per-project configuration. See [Installation](/claude-code/installation) and the [Skills reference](/claude-code/skills).

## How it runs the CLI

`splent` runs inside the `splent_cli_container` Docker container, with the workspace bind-mounted at `/workspace`. From the host the skills call `docker exec splent_cli_container splent …`, and inside the container they call `splent …` directly. Claude edits files on the host, which are the same files the container sees.

## Design principles

- **The CLI is the source of truth.** Skills run `splent` commands and never hand-edit the feature lists in `pyproject.toml`, the UVL model or the migration version tables.
- **Confirm before trusting.** Skills check exact flags with `--help` at runtime, so they keep working across CLI releases.
- **Simplicity first.** Sensible defaults and few questions.

## Source

The plugin lives at [git.splent.io/splent-io/splent_claude](https://git.splent.io/splent-io/splent_claude) under CC BY 4.0. To contribute a skill, add `skills/<name>/SKILL.md` and bump the version in `.claude-plugin/plugin.json`.
