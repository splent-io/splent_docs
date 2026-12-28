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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:sync-template` updates the files SPLENT owns in a product to the current templates. Run it after you upgrade the CLI.

```bash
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

| Files | Update only these |
|-------|-------------------|
| The 10 numbered startup scripts of `scripts/` | `--scripts` |
| `entrypoints/entrypoint.dev.sh` and `entrypoint.prod.sh` | `--entrypoints` |
| `docker/`, with `Dockerfile.{name}.dev`, `Dockerfile.{name}.prod`, their `.dockerignore` files and `.env.*.example` | `--docker` |
| `splent-validate.yml` and `splent-upgrade.yml` in `.forgejo/workflows/` | `--ci` |

A file the product lacks is created and listed as `(new file)`. It never touches `src/{name}/`, `pyproject.toml` (except `cli_version`, below) or `docker-compose.*.yml`.

To see the changes without writing them, add `--dry-run`. [`product:drift`](/cli/product/drift) shows more detail.

After `--scripts` or `--docker`, rebuild the containers with `product:derive --dev`. Sync `--docker` before the next `product:build` or `product:release`, because the production image is built from these files. [`product:release`](/cli/product/release#deployable-guard) refuses a production Dockerfile that cannot build from the repository.

A run with no group flag also sets `[tool.splent].cli_version` to the running CLI.

---

## Continuous integration
{: #continuous-integration }

```bash
splent product:sync-template myapp --ci
```

`--ci` writes the two Forgejo Actions workflows of [`product:create`](/cli/product/create#continuous-integration). Commit and push them with the product. They depend on `[tool.splent.ci]`, on the compose files of the product's features and on `SPLENT_FORGE_HOST` (git.splent.io by default).

Run it after you change `[tool.splent.ci]` or the forge host, after a CLI upgrade, and to bring back a workflow you edited. The commands that change the features update the workflows themselves, unless you edited them (see [Keeping the workflows in step](/foundations/continuous-delivery#keeping-the-workflows-in-step)).

### A server the CI cannot run

The tests job is left out when a feature needs a server the job cannot provide. The output says how to put it back (see [The servers the features need](/foundations/continuous-delivery#the-servers-the-features-need)).

```
  The test job is left out of splent-validate.yml. splent_feature_ldap runs splent_feature_ldap (image osixia/openldap:1.5.0), a service the CI does not know how to run.
  To run the tests anyway, set tests = true under [tool.splent.ci].
  If they need splent_feature_ldap, add [tool.splent.ci.services.splent_feature_ldap] with image = "osixia/openldap:1.5.0".
```

It also warns when the product has its own tests under `tests/` and `[tool.splent.runtime]` pins a `splent_cli` too old to run them in the job.

### A feature that is not in the workspace

The workflows need every feature's compose files. When one is missing, `--ci` writes nothing and exits 1. A full sync updates the other groups, leaves `.forgejo/workflows/` and `cli_version` alone, and exits 1 too.

```
Error: splent_feature_cache is not in the workspace, so the servers splent-validate.yml has to run for their tests are not known, and .forgejo/workflows/ was left as it is. Run splent product:resolve, then splent product:sync-template myapp --ci again.
```

For an editable feature the message names [`feature:install --editable`](/cli/feature/install) instead.

---

## Reference

| Option | Description |
|--------|-------------|
| `<product_name>` | The product to update. Default, the active product (`SPLENT_APP`) |
| `--scripts` | Only `scripts/` |
| `--entrypoints` | Only `entrypoints/` |
| `--docker` | Only the files of `docker/` |
| `--ci` | Only the workflows in `.forgejo/workflows/` |
| `--dry-run` | Show what would change and write nothing |
| `--yes` | Do not ask for confirmation |

| Message | Meaning |
|---------|---------|
| `'<name>' is not a valid product name.` | Use lowercase letters, digits and underscores |
| `Product '<name>' not found.` | No such directory in the workspace |
| `'<name>' does not resolve to a directory directly under the workspace` | The folder is a link to somewhere else |
| `'<name>' is the name of a SPLENT repository, not a product.` | The framework, the CLI, the docs, features and SPLs are refused |
| `'<name>' is not a SPLENT product: <reason>.` | Its `pyproject.toml` is missing, unreadable, has no `[tool.splent]`, or declares `[tool.splent.contract]` |

[`feature:sync-template`](/cli/feature/sync-template) does the same for a feature.
