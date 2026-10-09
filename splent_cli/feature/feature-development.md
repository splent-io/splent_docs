---
layout: default
title: Feature Development
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/development
nav_order: 4
---

# Feature Development

Day-to-day commands for working on features. These cover source control operations, renaming, compiling frontend assets, running tests, managing environment variables, and keeping scaffold files in sync with the latest templates.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`feature:pull`](/cli/feature/pull) | `git pull` on one or all editable features |
| [`feature:git`](/cli/feature/git) | Run any git command inside a feature's directory |
| [`feature:rename`](/cli/feature/rename) | Rename a feature in the cache and update product references |
| [`feature:compile`](/cli/feature/compile) | Compile frontend assets (JS/CSS) |
| [`feature:test`](/cli/feature/test) | Run the test suite for one or all features |
| [`feature:env`](/cli/feature/env) | Manage `.env` files for a feature |
| [`feature:pip-install`](/cli/feature/pip-install) | Install the declared features from PyPI, or from their git tag (production images) |
| [`feature:drift`](/cli/feature/drift) | Show which SPLENT-owned scaffold files have drifted from the current templates |
| [`feature:translate`](/cli/feature/translate) | Extract, init, or compile translations (i18n) for features |
| [`feature:sync-template`](/cli/feature/sync-template) | Apply template updates to SPLENT-owned feature scaffold files |

{: .note }
> Use `feature:status --integrity` to verify that symlinks, pip packages and migrations are in sync with the manifest. The pip check reads the product's running web container. Add `--fix` to auto-correct detected issues.
