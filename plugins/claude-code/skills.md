---
layout: default
title: Skills reference
parent: Claude Code
grand_parent: Plugins
nav_order: 2
permalink: /claude-code/skills
---

# Skills reference
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A skill runs when you type `/splent:<name>` or when your request matches what it does. This request runs the **feature** skill.

```text
add a notes feature with title and body owned by the user
```

## feature

`/splent:feature <description>` turns a request into a working, tested feature of your product.

1. Infers the name, the archetype, the model, the line and the product, and asks only for what it cannot infer.
2. Scaffolds with `feature:create`.
3. Writes models, repositories, services, routes, forms, templates, hooks and seeders.
4. Writes unit, integration and functional tests.
5. Adds the feature and its `=>` constraints to the line with `spl:add-feature`, after `product:deselect`.
6. Installs it with `feature:add`, infers its contract, migrates, and checks with `feature:test`, `feature:xray --validate` and `product:validate`.

The request above produces `splent_feature_notes`, a `full` feature with a `Notes` model owned by a user, a login-protected `/notes` route, a sidebar hook, a seeder and passing tests.

## product

`/splent:product <what you want>` reads the current state of the product and picks the path.

| Situation | Path |
|-----------|------|
| New product | `spl:list`, `product:create <name> --spl <spl>`, `product:select`, `product:configure`, `product:resolve`, `product:derive --dev`, `db:seed -y` |
| Onboard or fresh clone | Select, resolve, derive, seed |
| Run or restart | `product:up --dev` or `product:restart` |

## doctor

`/splent:doctor [symptom]` reproduces the problem, applies the smallest fix and checks again. It starts with `splent doctor` and narrows down.

| Symptom | What it runs |
|---------|--------------|
| Docker or infrastructure | `check:docker`, `check:infra` |
| `feature:clone` git failures | Checks first whether `.gitconfig` is a directory, then `check:forge` and `env:tokens` |
| SPL model not found | `spl:info`, `spl:fetch --force` or `spl:pin` |
| Missing features | `product:missing`, then again with `--add` |
| UVL unsatisfiable | `product:validate`, `spl:deps`, `spl:configurations`, after `product:deselect` |
| Migrations | `db:status`, `db:migrate`, `db:rollback`, `db:reset` |
| Env or config | `env:list`, `product:env --generate --merge` |
| `SESSION_TYPE: null` | Adds a session feature of the line |

## conventions

It has no slash command. Claude consults it when you read, write or review SPLENT code. It covers the workspace, the feature anatomy, the base classes, the service locator, hooks, tests, the contract and the usual command sequences.

## Limits
{: #tips }

- The skills never hand-edit the feature lists, the `.uvl` model or the migration tables, and neither should you.
- They always ask before a destructive command (`product:clean`, `db:reset`, `cache:clear`).
