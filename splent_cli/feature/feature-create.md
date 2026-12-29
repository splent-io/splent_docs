---
layout: default
title: feature:create
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/create
nav_order: 1
---

# feature:create
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:create` scaffolds a new feature at the workspace root, as a git repository. To put it in a product, run [`feature:add`](/cli/feature/add).

```bash
splent feature:create splent-io/splent_feature_billing
```

```
  ✅ Feature 'splent-io/splent_feature_billing' created (full)
     /workspace/splent_feature_billing
     git  a repository on main, the scaffold its first commit (3f9c2ab)
```

---

## Choosing a type
{: #feature-types }

```bash
splent feature:create splent-io/splent_feature_sidebar --type light
```

| Type | For | You get |
|------|-----|---------|
| `full` (default) | Domain features with CRUD, UI and tables | Models, repositories, services, routes, forms, hooks, signals, commands, config, seeders, templates, migrations, translations, every test level |
| `light` | UI without tables | Routes, hooks, a template, functional tests |
| `config` | Infrastructure, such as Redis | `config.py` with `inject_config()` |
| `service` | Backend services without UI | Services, config, signals, commands |

Every type also gets `pyproject.toml`, `README.md`, `MANIFEST.in`, `.gitignore`, the license files, unit tests and [the CI that runs them](/cli/feature/sync-template#ci). See [Feature archetypes](/foundations/feature-anatomy/archetypes) and [Feature anatomy](/foundations/feature-anatomy). [`feature:clean`](/cli/feature/clean) removes what you did not use.

---

## A feature that runs a server

```bash
splent feature:create splent-io/splent_feature_rabbitmq --type service --docker
```

`--docker` adds `docker/` with `docker-compose.dev.yml`, `docker-compose.prod.yml` and `.env.example`. Every product that installs the feature gets its own instance. Replace every `CHANGEME`, then run [`check:infra`](/cli/check/infra). See [Feature Docker services](/foundations/feature-docker-services).

---

## A feature with JavaScript of its own
{: #with---frontend }

```bash
splent feature:create splent-io/splent_feature_charts --frontend
splent feature:npm charts install chart.js@4.5.1
splent feature:compile charts
```

`--frontend` writes `frontend/package.json`, `frontend/.npmrc` and `assets/js/scripts.js`. You add packages with [`feature:npm`](/cli/feature/npm) and build with [`feature:compile`](/cli/feature/compile#a-feature-with-frontend).

A plain stylesheet or a vendored library needs no bundle. Register it with [`register_asset`](/cli/feature/assets#register_asset).

### The legacy webpack mode
{: #with---js }

`--js` writes `assets/js/scripts.js` and a `webpack.config.js`, built against the product's `node_modules`. Prefer `--frontend`. The two cannot go together.

---

## The git repository

[`feature:release`](/cli/feature/release) commits, tags and pushes, so the feature needs a repository. Add the forge repository as `origin` before your first release.

| Situation | Result |
|-----------|--------|
| Git has an identity (`user.name` and `user.email`, or `GIT_AUTHOR_*` and `GIT_COMMITTER_*`) | The scaffold committed on `main` |
| No identity, or the commit fails | The scaffold staged. The output shows the commit to run |
| The workspace is inside a git repository | No repository of its own |
| No git, or `--no-git` | No repository |

The files belong to the owner of the workspace folder, also when the CLI runs as root in its container, so you can edit them from the host.

---

## Naming
{: #naming }

Name a feature for what it does. A name that ends in a product's brand is refused. The brand is the name of a workspace product without `app`, `splent`, `product`, `site` or `web`, so `acme` for `acme_app`.

`splent_feature_notes_acme` is refused, `splent_feature_acme` is not. What one product wants goes in the product. What several want goes in the base feature, as a slot or a setting.

---

## Reference

| Option | Description |
|--------|-------------|
| `--type TYPE` | `full` (default), `light`, `config` or `service` |
| `--docker` | Also scaffold `docker/`, with any type |
| `--frontend` | Also scaffold `frontend/` and `assets/js/scripts.js` |
| `--js` | Also scaffold `assets/js/` with a `webpack.config.js`, the legacy mode |
| `--no-git` | Leave the feature without a git repository |

| Message | What to do |
|---------|------------|
| `Invalid format. Use: <namespace>/<feature_name>` | Add the namespace |
| `Invalid namespace '...'` | Letters, digits, `-` and `_`, starting with a letter or digit |
| `Invalid feature name '...'` | `splent_feature_<name>`, lowercase letters, digits and `_`, starting with a letter |
| `... is named after the product ...` | See [Naming](#naming) |
| `The feature '...' already exists at ...` | Pick another name, or remove the directory |

Each exits 1 before any file is written. No product needs to be selected.

**License.** A new feature starts under LGPL-3.0-or-later, in `COPYING.LESSER` and `COPYING`, and a product that uses it can carry any license. To change it, replace both files and the `license` and `license-files` keys before the first release.
