---
layout: default
title: product:sync-template
parent: Product Inspection
grand_parent: SPLENT CLI
permalink: /cli/product/sync-template
nav_order: 9
---

# product:sync-template
{: .no_toc }

Brings the SPLENT-owned files of a product (scripts, entrypoints, Dockerfiles, env templates and CI workflows) up to the current templates, without touching your code. [`product:drift`](/cli/product/drift) shows what would change.

---

## Example

```bash
splent product:sync-template myapp --dry-run
splent product:sync-template myapp
```

```
  Files to update (3):

    scripts/00_install_features.sh  (4 line(s) changed)
    scripts/04_handle_migrations.sh  (1 line(s) changed)
    docker/Dockerfile.myapp.dev  (2 line(s) changed)

  Proceed with update? [y/N]: y

  ✔  scripts/00_install_features.sh
  ✔  scripts/04_handle_migrations.sh
  ✔  docker/Dockerfile.myapp.dev

  Done.
```

## Options

| Option | Description |
|--------|-------------|
| `<product_name>` | The product to update. Default, the active product (`SPLENT_APP`). |
| `--scripts` | Only `scripts/`. |
| `--entrypoints` | Only `entrypoints/`. |
| `--docker` | Only the files of `docker/`. |
| `--ci` | Only the workflows in `.forgejo/workflows/`. |
| `--dry-run` | Show what would change and write nothing. |
| `--yes` | Do not ask for confirmation. |

Without a group flag it updates every group.

---

## What it does

It renders the current templates, lists the files that differ, asks, and writes only those, atomically, so an interrupted sync never leaves a half-written file. A SPLENT-owned file the product lacks is created and listed as `(new file)`.

A full sync, with no group flag, also sets `[tool.splent].cli_version` to the running CLI, the version [`product:drift`](/cli/product/drift) reports the product as generated with. A partial sync leaves it, because the other groups may still be older.

| Group | Files | Flag |
|-------|-------|------|
| `scripts/` | The 10 numbered setup and startup scripts | `--scripts` |
| `entrypoints/` | `entrypoint.dev.sh`, `entrypoint.prod.sh` | `--entrypoints` |
| `docker/` | `Dockerfile.{name}.dev`, `Dockerfile.{name}.prod`, their `.dockerignore` files, `.env.*.example` | `--docker` |
| `.forgejo/workflows/` | `splent-validate.yml`, `splent-upgrade.yml` | `--ci` |

It never touches `src/{name}/config.py`, `errors.py`, `logging.py`, `src/{name}/templates/`, `src/{name}/static/`, `pyproject.toml` or `docker-compose.*.yml`.

After syncing `--scripts` or `--docker`, rebuild the containers with `product:derive --dev`, and sync `--docker` before the next `product:build` or `product:release`, since the production image is built from these files. [`product:release`](/cli/product/release#deployable-guard) refuses a production Dockerfile that cannot build from the repository.

## Continuous integration
{: #continuous-integration }

`--ci` writes the two Forgejo Actions workflows of [`product:create`](/cli/product/create#continuous-integration). A product without them gets both as `(new file)`. Commit and push them with the product.

```bash
splent product:sync-template myapp --ci
```

They are rendered from `upgrade_schedule`, `tests` and `services` under `[tool.splent.ci]` (`0 6 * * 1`, Mondays at 06:00 UTC, and the tests job, when unset), from the compose files of the product's features, whose servers the tests job runs, and from the forge host `SPLENT_FORGE_HOST` (git.splent.io by default), which the jobs use to clone the features and open the pull request. Each one starts with `# splent-generated sha256 <hash>`, the hash of the rest of the file.

The commands that change the features write the group again on their own while the files stay as written (see [Keeping the workflows in step](/foundations/continuous-delivery#keeping-the-workflows-in-step)). Run `--ci` after changing `[tool.splent.ci]` or the forge host, after a CLI upgrade, and to bring back a workflow that was edited or that an older CLI wrote.

When a feature runs a server the tests job cannot provide, the job is left out, and every run of `--ci` names the feature, the service and how to put the job back, with a line for each such service (see [The servers the features need](/foundations/continuous-delivery#the-servers-the-features-need)).

```
  The test job is left out of splent-validate.yml. splent_feature_ldap runs splent_feature_ldap (image osixia/openldap:1.5.0), a service the CI does not know how to run.
  To run the tests anyway, set tests = true under [tool.splent.ci].
  If they need splent_feature_ldap, add [tool.splent.ci.services.splent_feature_ldap] with image = "osixia/openldap:1.5.0".
```

When the product keeps tests under `tests/` and `[tool.splent.runtime]` pins a `splent_cli` up to 1.36.0, whose `product:test` runs only the features' tests, every run of `--ci` says that the product's own tests never run in the job (see [The features' tests](/foundations/continuous-delivery#the-features-tests)).

A feature that is not in the workspace has compose files nobody can read yet. Then `--ci` stops with exit code 1 and writes nothing. A sync without a group flag syncs the other groups as usual, leaves `.forgejo/workflows/` as it is, and ends with the same message and exit code 1, also with `--dry-run`. The product's `cli_version` is not recorded then.

```
Error: splent_feature_redis is not in the workspace, so the servers splent-validate.yml has to run for their tests are not known, and .forgejo/workflows/ was left as it is. Run splent product:resolve, then splent product:sync-template myapp --ci again.
```

`product:resolve` fetches a pinned feature but only links an editable one from the workspace root, so for an editable feature the message names [`feature:install --editable`](/cli/feature/install), which clones it there.

```
Error: splent_feature_notes is not in the workspace, so the servers splent-validate.yml has to run for their tests are not known, and .forgejo/workflows/ was left as it is. splent_feature_notes is editable, and product:resolve does not fetch an editable feature. Run splent feature:install splent-io/splent_feature_notes --editable, then splent product:sync-template myapp --ci again.
```

## Errors

`<product_name>` must be a lowercase identifier naming a directory directly under the workspace whose `pyproject.toml` has `[tool.splent]` and no `[tool.splent.contract]`. Paths, SPLENT repositories and other directories are refused.

```
Error: '<name>' is not a valid product name. Use lowercase letters, digits and underscores, starting with a letter or underscore, for example my_shop.
Error: Product '<name>' not found.
Error: '<name>' does not resolve to a directory directly under the workspace (<workspace>).
Error: '<name>' is the name of a SPLENT repository, not a product.
Error: '<name>' is not a SPLENT product: <reason>.
```

The reason is one of `it has no pyproject.toml`, `its pyproject.toml cannot be read`, `its pyproject.toml has no [tool.splent] table` or `its pyproject.toml declares [tool.splent.contract], so it is a feature`.

## See also

- [`feature:sync-template`](/cli/feature/sync-template) does the same for a feature.
