---
layout: default
title: Skills reference
parent: Claude Code
nav_order: 2
permalink: /claude-code/skills
---

# Skills reference
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## Introduction

Each skill runs when you invoke it with `/splent:<name>`, or when your request matches its purpose, so you can always just describe what you want.

```text
add a notes feature with title and body owned by the user
```

That request runs the **feature** skill.

## feature

`/splent:feature <description>` turns a plain-language request into a working, tested and wired feature.

1. Infers the name, the archetype, the domain model and the target line and product, and asks only what it cannot infer.
2. Scaffolds with `feature:create` and reads the stubs.
3. Writes models, repositories, services, routes, forms, templates, hooks and seeders.
4. Writes unit, integration and functional tests with the framework's fixtures.
5. Adds the feature to the line with `spl:add-feature`, after `product:deselect`, with its `=>` constraints.
6. Installs it with `feature:add`, infers its contract, migrates, and checks with `feature:test`, `feature:xray --validate` and `product:validate`.

The request above produces `splent_feature_notes`, a `full` feature with a `Notes` model owned by a user, a login-protected `/notes` route, a sidebar hook, a seeder and passing tests.

## product

`/splent:product <what you want>` takes a product from nothing to running, or onboards an existing one. It reads the current state first and picks the path.

| Situation | Path |
|-----------|------|
| New product | `spl:list`, `product:create <name> --spl <spl>`, `product:select`, `product:configure`, `product:resolve`, `product:derive --dev`, `db:seed -y` |
| Onboard or fresh clone | Select, resolve, derive, seed |
| Run or restart | `product:up --dev` or `product:restart` |

## doctor

`/splent:doctor [symptom]` reproduces the problem, runs the right diagnostic, applies the smallest fix and checks again. It starts with `doctor` and narrows down.

| Symptom | What it runs |
|---------|--------------|
| Docker or infrastructure | `check:docker`, `check:infra` |
| `feature:clone` git failures | The `.gitconfig`-is-a-directory trap first, then `check:forge` and `tokens:setup` |
| SPL model not found | `spl:info`, `spl:fetch --force` or `spl:pin` |
| Missing features | `product:missing`, then `product:auto-require` |
| UVL unsatisfiable | `product:validate`, `spl:deps`, `spl:configurations`, after `product:deselect` |
| Migrations | `db:status`, `db:migrate`, `db:rollback`, `db:reset` |
| Env or config | `env:list`, `product:env --generate --merge` |
| `SESSION_TYPE: null` | Adds a session feature of the line |

## conventions

Automatic, with no slash command. Claude consults it whenever you read, write or review SPLENT code. It carries the workspace model, the feature anatomy, the base classes, the service locator, hooks, tests, the contract and the usual command sequences.

## Tips

- Describe intent rather than typing commands.
- The skills never hand-edit the feature lists, the `.uvl` model or the migration tables, and neither should you.
- Destructive commands (`product:clean`, `db:reset`, `cache:clear`) are always confirmed first.
