---
layout: default
title: Feature Development
parent: SPLENT CLI
has_children: true
permalink: /cli/feature/development
nav_order: 4
---

# Feature Development

Day-to-day commands for working on features. They cover git, renaming, compiling frontend assets, tests, environment files, translations and keeping the scaffold files in step with the CLI's templates.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`feature:pull`](/cli/feature/pull) | `git pull` on one or all editable features |
| [`feature:git`](/cli/feature/git) | Run any git command inside a feature's directory |
| [`feature:rename`](/cli/feature/rename) | Rename a feature in the cache and update product references |
| [`feature:compile`](/cli/feature/compile) | Compile frontend assets (JS and CSS) |
| [`feature:test`](/cli/feature/test) | Run the test suite for one or all features |
| [`feature:env`](/cli/feature/env) | Show or create a feature's `docker/.env` |
| [`feature:pip-install`](/cli/feature/pip-install) | Install the declared features from PyPI, or from their git tag (production images) |
| [`feature:drift`](/cli/feature/drift) | Show which SPLENT-owned scaffold files differ from the current templates |
| [`feature:translate`](/cli/feature/translate) | Extract, init or compile translations (i18n) for features |
| [`feature:sync-template`](/cli/feature/sync-template) | Apply template updates to SPLENT-owned feature scaffold files |

{: .note }
> `feature:status --integrity` checks that symlinks, pip packages and migrations match the manifest, reading the pip packages from the product's running web container. Add `--fix` to correct what it finds.
