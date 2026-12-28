---
layout: default
title: "8. Build a feature with Claude Code"
parent: Tutorials
nav_order: 8
permalink: /tutorials/feature-with-claude-code
---

# Build a feature with Claude Code
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

Build a list of bookmarks by **describing it**. The [Claude Code plugin](/claude-code) does the work of [Tutorial 3](/tutorials/create-feature) for you.
{: .fs-5 .fw-300 }

## Prerequisites

- The Claude Code plugin installed. See [Installation](/claude-code/installation).
- `my_first_app` as [Tutorial 3](/tutorials/create-feature) or [Tutorial 7](/tutorials/frontend-refinement) leaves it, with `splent_feature_notes` installed.
- The CLI container running. The plugin runs `splent` in it.

## Step 1. Describe what you want

Start Claude Code on your machine, not in the container, from your `splent_workspace` folder.

```bash
cd splent_workspace
claude
```

Then say what the feature is.

```text
add a bookmarks feature with a title and a URL, owned by the user
```
{: .e2e-claude data-e2e="t8-describe" data-timeout="3600"}

Claude runs the **feature** skill and first tells you its plan. The feature is `splent_feature_bookmarks`, of type `full` because it has a model, and it depends on `auth` because each bookmark has an owner.

## Step 2. What Claude does

Claude runs these commands and writes the code. You do not type them.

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

Review the code it writes, as you would any change. Claude does not edit the feature lists in `pyproject.toml`, the `.uvl` model or the migration tables by hand. The CLI does.

## Step 3. Verify

Run this in the CLI container's shell.

```bash
splent feature:test splent_feature_bookmarks   # unit, integration, functional
splent feature:xray --validate                 # hooks/extension wiring OK
splent product:validate                        # UVL satisfiable, contracts compatible, imports OK
splent product:routes | grep bookmarks
```
{: .e2e-cli data-e2e="t8-verify"}

`product:routes` prints one line per route and method. Claude writes the code afresh each time, so your paths may differ a little from these.

```
  /bookmarks/                                GET     splent_feature_bookmarks   bookmarks.index
  /bookmarks/<int:bookmark_id>/delete        POST    splent_feature_bookmarks   bookmarks.delete
  /bookmarks/<subfolder>/<filename>          GET     splent_feature_bookmarks   bookmarks.assets
  /bookmarks/create                          GET     splent_feature_bookmarks   bookmarks.create
  /bookmarks/create                          POST    splent_feature_bookmarks   bookmarks.create
```

Open [http://localhost:5591/login](http://localhost:5591/login), log in and go to the new page (`/bookmarks/`, or the route Claude reported). The sidebar has a **Bookmarks** link next to **Notes**, and on the page you can add and delete your own bookmarks.

## When the app won't boot

If `product:derive` or the app fails, paste the error to Claude.

```text
/splent:doctor product:derive fails with <the error>
```

The **doctor** skill finds the cause, fixes it and derives again.

## Next

See the [Skills reference](/claude-code/skills) for what else you can ask Claude.
