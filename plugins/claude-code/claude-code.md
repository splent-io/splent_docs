---
layout: default
title: Claude Code
parent: Plugins
nav_order: 1
has_children: true
permalink: /claude-code
---

# Claude Code for SPLENT
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

The `splent` plugin teaches [Claude Code](https://claude.com/claude-code) how SPLENT is built and gives it skills that run the `splent` CLI and write feature code and tests.

```text
/plugin marketplace add https://git.splent.io/splent-io/splent_claude.git
/plugin install splent@diverso-lab
```

It needs no per-project configuration. See [Installation](/claude-code/installation).

## Skills
{: #what-you-get }

| Skill | Invoke | What it does |
|:------|:-------|:-------------|
| **feature** | `/splent:feature <description>` | Writes a feature with its tests and adds it to the SPL and the product |
| **product** | `/splent:product <what you want>` | Creates, configures, derives, seeds and runs a product, or onboards an existing one |
| **doctor** | `/splent:doctor [symptom]` | Diagnoses and fixes a failing derive, an unsatisfiable model, broken migrations and more |
| **conventions** | Automatic | SPLENT knowledge Claude consults when you work in a SPLENT codebase |

You can also describe what you want, such as "add a notes feature with title and body owned by the user", and Claude picks the skill. See the [Skills reference](/claude-code/skills).

## How it works
{: #how-it-runs-the-cli }

- Claude edits the files on the host. From there the skills run the CLI with `docker exec splent_cli_container splent …`, so the container must be running. Inside the container they call `splent …` directly.
- Skills change the feature lists, the UVL model and the migration tables only through `splent` commands.
- Skills check flags with `--help` at runtime, so they keep working across CLI releases.

## Source

The plugin lives at [git.splent.io/splent-io/splent_claude](https://git.splent.io/splent-io/splent_claude) under CC BY 4.0. To contribute a skill, add `skills/<name>/SKILL.md` and bump the version in `.claude-plugin/plugin.json`.
