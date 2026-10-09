---
layout: default
title: "8. Build a feature with Claude Code"
parent: Tutorials
nav_order: 8
permalink: /tutorials/feature-with-claude-code
---

# Build a feature with Claude Code
{: .no_toc }

In [Tutorial 3](./create-feature) you built a feature by hand. Here you'll build
the same kind of feature, a list of bookmarks owned by the user, by **describing it**. The
[Claude Code plugin](../claude-code) does the scaffolding, writes the code and
tests, wires it into the SPL and product, migrates, and verifies.
{: .fs-5 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

## Prerequisites

- The Claude Code plugin installed. See
  [Claude Code → Installation](../claude-code/installation).
- A product to build into. Use `my_first_app` as [Tutorial 3](./create-feature)
  leaves it, or as [Tutorial 7](./frontend-refinement) leaves it if you went on,
  with the SPLENT CLI container running. Tutorial 1 alone is not enough, since
  the product needs `splent_feature_notes` installed.
- A feature name that is still free. `my_first_app` already has
  `splent_feature_notes` from Tutorial 3, which is why this tutorial builds
  bookmarks instead of notes.

## Step 1. Describe what you want

You don't type CLI commands. In Claude Code, just say what the feature is.

```text
add a bookmarks feature with a title and a URL, owned by the user
```
{: .e2e-claude data-e2e="t8-describe" data-timeout="3600"}

Claude recognises this as SPLENT feature work and runs the **feature** skill. It
infers a name (`splent_feature_bookmarks`), an archetype (`full`, because it has a
model), and that "owned by the user" means a foreign key to the auth `user`
table, so it depends on `auth`. It states that plan in a couple of lines before
it starts.

## Step 2. What Claude does

The skill drives the CLI end-to-end, writing real code at each step.

```bash
# scaffold the package at the workspace root (spl:* below needs the product deselected)
splent product:deselect
splent feature:create splent-io/splent_feature_bookmarks --type full

# write idiomatic code (Claude does this, following the conventions):
#   models.py        Bookmarks(id, title, url, user_id → user.id, created_at)
#   repositories.py  custom queries on BaseRepository
#   services.py      business logic on BaseService
#   routes.py        @login_required /bookmarks/ (resolved via service_proxy)
#   forms.py, templates/bookmarks/index.html, hooks.py (sidebar), seeders.py
#   tests/unit, tests/integration, tests/functional

# add to the SPL (spl:* runs detached; dependencies are auto-detected)
splent spl:add-feature sample_splent_spl splent_feature_bookmarks   # → bookmarks => auth

# install into the product
splent product:select my_first_app
splent feature:add splent-io/splent_feature_bookmarks

# infer and write the contract (needs a selected product)
splent feature:contract splent_feature_bookmarks --write

# migrate
splent db:migrate splent_feature_bookmarks
splent db:upgrade
```

This is the same flow you followed in Tutorial 3, with two things made explicit. `--type full` names the archetype that Tutorial 3 got by default, and the contract is written with `feature:contract --write` before migrating, where Tutorial 3 refreshed it later through the `feature:xray` prompt.

{: .note }
> Claude follows two rules throughout. The **CLI owns the mechanics** (it never
> hand-edits pyproject feature lists, the `.uvl` model, or migration tables), and
> **you own the logic** (models, services, routes, templates, tests).

## Step 3. Verify

```bash
splent feature:test splent_feature_bookmarks   # unit, integration, functional
splent feature:xray --validate                 # hooks/extension wiring OK
splent product:validate                        # UVL satisfiable, contracts compatible, imports OK
splent product:routes | grep bookmarks
```
{: .e2e-cli data-e2e="t8-verify"}

`product:routes` prints one line per route and method, in the same shape as
the notes routes you built by hand.

```
  /notes/                              GET     splent_feature_notes       notes.index
  /notes/<int:note_id>/delete          POST    splent_feature_notes       notes.delete
  /notes/<subfolder>/<filename>        GET     splent_feature_notes       notes.assets
  /notes/create                        GET     splent_feature_notes       notes.create
  /notes/create                        POST    splent_feature_notes       notes.create
```

The `assets` route is not one you wrote. A feature with an `assets/` folder,
which the scaffold creates, serves its JavaScript and CSS from it under its prefix.

Open [http://localhost:5591/login](http://localhost:5591/login), log in, and go
to the new page (`/bookmarks/`, or whatever route Claude reported). Its sidebar
has a **Bookmarks** link next to **Notes**, and the page lists the current
user's bookmarks and lets them add and delete their own. Claude writes the code
afresh each time, so names and details can differ from this description; the
summary it prints at the end says what it built.

## When the app won't boot

If `product:derive` fails with `ValueError: Unrecognized value for
SESSION_TYPE: null`, the product has no session backend selected. Ask Claude for help.

```text
/splent:doctor the app won't start, SESSION_TYPE is null
```

The **doctor** skill diagnoses it and adds a session feature
(`splent_feature_session_filesystem` or `_redis`) to the SPL and product, then
re-derives.

## What you end up with

A complete, tested feature, `splent_feature_bookmarks`, added to the SPL with a
`bookmarks => auth` constraint, installed and migrated into your product, and
serving a login-protected page. The same kind of result as
[Tutorial 3](./create-feature), reached by describing the feature instead of
writing every file.

## Tips

- Prefer describing intent; the right skill (`feature`, `product`, `doctor`)
  triggers automatically. See the [Skills reference](../claude-code/skills).
- Review the diff like any change. Claude writes idiomatic SPLENT code, but it's
  your feature.
