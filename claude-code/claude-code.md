---
layout: default
title: Claude Code
nav_order: 9
has_children: true
permalink: /claude-code
---

# Claude Code for SPLENT
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## Introduction

The `splent` plugin teaches [Claude Code](https://claude.com/claude-code) how SPLENT is built, and gives it skills that drive the `splent` CLI for you. The CLI does the mechanics. Claude adds the judgment, writing idiomatic feature code and tests, running commands in the right order and recovering when something breaks.

```text
/plugin marketplace add https://git.splent.io/splent-io/splent_claude.git
/plugin install splent@diverso-lab
```

There is no per-project configuration. See [Installation](/claude-code/installation).

## What you get

| Skill | Invoke | What it does |
|:------|:-------|:-------------|
| **feature** | `/splent:feature <description>` | Authors a feature end to end, from scaffold and code to tests, the SPL, the product and its migrations |
| **product** | `/splent:product <what you want>` | Creates, configures, derives, seeds and runs a product, or onboards an existing one |
| **doctor** | `/splent:doctor [symptom]` | Diagnoses and fixes a failing derive, an unsatisfiable model, broken migrations and more |
| **conventions** | Automatic | SPLENT knowledge Claude consults whenever you work in a SPLENT codebase |

You do not have to type the slash commands. Describe what you want, such as "add a notes feature with title and body owned by the user", and Claude picks the skill. See the [Skills reference](/claude-code/skills).

## How it runs the CLI

`splent` runs in the `splent_cli_container` container, with the workspace mounted at `/workspace`. From the host the skills call `docker exec splent_cli_container splent …`, and inside the container `splent …` directly. Claude edits the files on the host, which the container sees.

## Design principles

- **The CLI is the source of truth.** Skills run `splent` commands and never hand-edit the feature lists, the UVL model or the migration tables.
- **Confirm before trusting.** Skills check flags with `--help` at runtime, so they keep working across CLI releases.
- **Simplicity first.** Sensible defaults and few questions.

## Source

The plugin lives at [git.splent.io/splent-io/splent_claude](https://git.splent.io/splent-io/splent_claude) under CC BY 4.0. To contribute a skill, add `skills/<name>/SKILL.md` and bump the version in `.claude-plugin/plugin.json`.
