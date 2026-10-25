---
layout: default
title: Skills reference
parent: Claude Code
nav_order: 2
permalink: /claude-code/skills
---

# Skills reference
{: .no_toc }

Each skill runs when you invoke it (`/splent:<name>`) or when your request matches its purpose, so you can always just describe what you want.
{: .fs-5 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## feature

`/splent:feature <description>`

Turns a plain-language request into a working, tested and wired feature.

1. Infers the name, the archetype (`full`, `light`, `service` or `config`), the domain model and the target SPL and product, and asks only what it cannot infer.
2. Scaffolds with `feature:create` and reads the generated stubs.
3. Writes models, repositories (`BaseRepository`), services (`BaseService`), routes resolved through `service_proxy`, forms, namespaced templates, layout hooks and seeders.
4. Writes unit, integration and functional tests with the framework fixtures.
5. Adds the feature to the SPL with `spl:add-feature`. The CLI accepts it only with no product selected, so the skill runs `product:deselect` first. It detects `=>` dependency constraints and edits the working copy `splent_spl_<name>/`, creating it from the cached model when there is none.
6. Installs the feature into the product (`feature:add`), infers its contract (`feature:contract`), runs `db:migrate` and `db:upgrade`, and verifies with `feature:test`, `feature:xray --validate` and `product:validate`.

**Example.** "add a notes feature with title and body owned by the user" produces `splent_feature_notes`, a `full` feature with a `Notes` model (a `user_id` foreign key to the `user` table of the feature that owns the accounts), a CRUD service scoped to the current user, a login-protected `/notes` route, a sidebar hook, a seeder and passing tests. It is added to the SPL with a constraint on that feature and migrated into the product.

## product

`/splent:product <what you want>`

Takes a product from nothing to running, or onboards an existing one. It reads the current state first (`product:list`, `check:docker`, `product:containers`) and picks the path.

| Situation | Path |
|-----------|------|
| New product | `spl:list`, `product:create <name> --spl <spl>` (fetches the model once and pins its DOI), `product:select`, `product:configure`, `product:resolve`, `product:derive --dev`, `db:seed -y`, then the URL |
| Onboard or fresh clone | Select, resolve, derive, seed |
| Run or restart | `product:up --dev` or `product:restart` |

It then verifies with `product:validate`, `product:routes` and `product:containers`, and sends failures to the right diagnostic.

## doctor

`/splent:doctor [symptom]`

Reproduces the problem, runs the right diagnostic, applies the smallest fix and verifies again. It starts with `doctor` (every `check:*`) and narrows to the failing area.

| Symptom | What it runs |
|---------|--------------|
| Docker or infrastructure | `check:docker`, `check:infra` |
| `feature:clone` git failures | The `.gitconfig`-is-a-directory trap first, then the forge. Features live on `git.splent.io` (SSH on port 2223) with the credentials `SPLENT_FORGE_USER` and `SPLENT_FORGE_TOKEN` (`check:forge`, `tokens:setup`) |
| SPL model not found | `spl:info`, `spl:fetch --force` or `spl:pin` |
| Missing features | `product:missing`, then `product:auto-require` |
| UVL unsatisfiable | `product:validate`, `spl:deps <feature> <spl>`, `spl:configurations <spl>`. The CLI refuses the `spl:*` commands except `spl:pin` while a product is selected, so the skill runs `product:deselect` first |
| Migrations | `db:status`, `db:migrate`, `db:rollback`, `db:reset` |
| Env or config | `env:list`, `product:env --generate --merge` |
| `SESSION_TYPE: null` | Adds a session feature of the line, one that keeps the sessions on disk or one that keeps them in Redis |

## conventions

_(automatic, no slash command)_

Background knowledge Claude consults whenever you read, write or review SPLENT code. It carries the workspace model, the feature anatomy, the base classes, the service locator and template hooks, the test conventions, the feature contract and the usual command sequences, so the code it writes is idiomatic SPLENT, not generic Flask.

## Tips

- Describe intent rather than typing commands. The right skill triggers on its own.
- The skills never hand-edit the feature lists in `pyproject.toml`, the `.uvl` model or the Alembic version tables. They use the CLI, and so should your own edits.
- Destructive commands (`product:clean`, `db:reset`, `cache:clear`) are always confirmed before they run.
