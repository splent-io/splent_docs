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

## Introduction

`feature:create` scaffolds a new feature at the workspace root, with only the files its type needs. The feature becomes a git repository with the scaffold as its first commit. It joins no product until you link it with [`feature:add`](/cli/feature/add).

```bash
splent feature:create splent-io/splent_feature_billing
```

```
  ✅ Feature 'splent-io/splent_feature_billing' created (full)
     /workspace/splent_feature_billing
     git  a repository on main, the scaffold its first commit (3f9c2ab)
```

Then link it to your product.

```bash
splent feature:add splent-io/splent_feature_billing
```

---

## Choosing a type
{: #feature-types }

```bash
splent feature:create splent-io/splent_feature_sidebar --type light
```

`full` is the default.

| Type | Use it for | What you get |
|------|------------|--------------|
| `full` | Domain features with CRUD, UI and database | Models, repositories, services, routes, forms, hooks, signals, commands, config, seeders, templates, migrations, translations and every test level |
| `light` | UI without tables of its own | The blueprint, routes, hooks, a template and functional tests |
| `config` | Infrastructure, such as Redis or a mail provider | `config.py` with `inject_config()` |
| `service` | Backend services without UI | Services, config, signals and commands, registered with `register_service` |

Every type also gets `pyproject.toml`, `README.md`, `MANIFEST.in`, `.gitignore`, the licence files and unit tests. [Feature archetypes](/foundations/feature-anatomy/archetypes) explains when to pick each one, and [Feature anatomy](/foundations/feature-anatomy) shows every file.

---

## A feature that runs a server

```bash
splent feature:create splent-io/splent_feature_rabbitmq --type service --docker
```

`--docker` adds a stack of the feature's own, with any type.

```
docker/
├── docker-compose.dev.yml
├── docker-compose.prod.yml
└── .env.example
```

Every product that installs the feature gets its own instance of that stack. Replace every `CHANGEME`, then run [`check:infra`](/cli/check/infra). See [Feature Docker services](/foundations/feature-docker-services).

---

## A feature with JavaScript of its own
{: #with---frontend }

```bash
splent feature:create splent-io/splent_feature_charts --frontend
```

`--frontend` gives the feature a [`frontend/`](/cli/feature/compile#a-feature-with-frontend) the SPLENT toolchain builds, with npm dependencies of its own.

```
splent_feature_charts/
├── frontend/
│   ├── package.json
│   └── .npmrc
└── src/<namespace>/splent_feature_charts/assets/js/
    └── scripts.js
```

There is no `webpack.config.js`. Add packages with [`feature:npm`](/cli/feature/npm) and build `assets/dist/charts.bundle.js` with [`feature:compile`](/cli/feature/compile).

```bash
splent feature:npm charts install chart.js@4.5.1
splent feature:compile charts
```

### The legacy webpack mode
{: #with---js }

```bash
splent feature:create splent-io/splent_feature_charts --js
```

`--js` writes `assets/js/scripts.js` and a `webpack.config.js` of the feature's own, built against the product's `node_modules`. Prefer `--frontend`. You cannot pass both.

{: .note }
> Without either flag the feature has no `assets/js/` and no bundle to build, so it costs no watcher and no build step. A plain stylesheet or a vendored library needs no bundle. Register it with `register_asset` (see [Assets per shell](/framework/menus-and-shells#assets-per-shell)).

---

## The git repository

A release commits, tags and pushes, so the feature gets a repository of its own on `main`, the scaffold its first commit. The commit uses your configured git identity (`user.name` and `user.email`, or the `GIT_AUTHOR_*` and `GIT_COMMITTER_*` variables), never a guessed one. Before your first release, add the forge repository as `origin`.

| Situation | Result |
|-----------|--------|
| Git has an identity | A repository on `main`, the scaffold its first commit |
| No identity, or the commit fails | A repository on `main` with the scaffold staged. The output shows the `git -C <feature> commit` to run |
| The workspace is inside a git repository | No repository of its own. The output names the one it is in |
| Git is not installed, or you pass `--no-git` | No repository |

---

## Naming
{: #naming }

Name a feature for what it does, never for a product. The command refuses a name that ends in a product's brand. The brand is a workspace product's name without its generic words (`app`, `splent`, `product`, `site`, `web`), so `acme` for `acme_app`.

```
❌ notes_acme is named after the product acme_app. A feature is named for what it does, so another product can choose it. ...
```

`splent_feature_notes_acme` is refused, `splent_feature_acme` is not. What only one product wants goes in the product, and what several want goes in the base feature as a slot or a setting.

---

## The licence

A new feature starts under LGPL-3.0-or-later, with the texts in `COPYING.LESSER` and `COPYING` and both declared in `pyproject.toml`. A product that uses it can carry any licence. To publish the feature under another one, replace both files and the `license` and `license-files` keys before the first release.

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `--type TYPE` | `full` (default), `light`, `config` or `service` |
| `--docker` | Also scaffold `docker/`, with any type |
| `--frontend` | Also scaffold `frontend/` and `assets/js/scripts.js`, built by the SPLENT toolchain. Not with `--js` |
| `--js` | Also scaffold `assets/js/` with a `webpack.config.js`, the legacy mode. Not with `--frontend` |
| `--no-git` | Leave the feature without a git repository |

### Errors

| Message | What to do |
|---------|------------|
| `Invalid format. Use: <namespace>/<feature_name>` | Give the namespace too |
| `Invalid namespace '...'` | Use letters, digits, `-` and `_`, starting with a letter or digit |
| `Invalid feature name '...'` | Use `splent_feature_<name>`, where `<name>` starts with a lowercase letter and holds only lowercase letters, digits and `_` |
| `... is named after the product ...` | Rename it for what it does. See [Naming](#naming) |
| `The feature '...' already exists at ...` | Pick another name, or remove the directory. A partial one from a failed run is not completed |

Each of these exits 1, before any file is written. `--js` with `--frontend` is a usage error.

---

## Requirements

- No directory of that name at the workspace root.
- No product needs to be selected.

---

## See also

- [`feature:add`](/cli/feature/add) links the new feature to the selected product.
- [`feature:clean`](/cli/feature/clean) removes the scaffold you did not use.
- [`feature:release`](/cli/feature/release) publishes the feature.
- [Feature anatomy](/foundations/feature-anatomy) shows the full directory structure.
