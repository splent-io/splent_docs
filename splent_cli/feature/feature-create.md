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

Scaffolds a new feature at the workspace root, `<workspace>/<feature_name>/`, with only the files its type needs, and makes it a git repository with the scaffold as its first commit. It adds the feature to no product. Link it to the selected product with [`feature:add`](/cli/feature/add).

---

## Example

```bash
# Domain feature with models, UI and migrations (the default type)
splent feature:create splent-io/splent_feature_billing

# Infrastructure, config.py only
splent feature:create splent-io/splent_feature_redis --type config

# UI without models or migrations
splent feature:create splent-io/splent_feature_sidebar --type light

# Backend service without UI
splent feature:create splent-io/splent_feature_email_queue --type service

# A service that runs a server of its own, such as a broker
splent feature:create splent-io/splent_feature_rabbitmq --type service --docker

# A feature with a JavaScript bundle of its own, built by the SPLENT toolchain
splent feature:create splent-io/splent_feature_charts --frontend

# The same, in legacy mode, with a webpack.config.js of its own
splent feature:create splent-io/splent_feature_charts --js
```

The output says where the feature is and what became of its repository.

```
  ✅ Feature 'splent-io/splent_feature_billing' created (full)
     /workspace/splent_feature_billing
     git  a repository on main, the scaffold its first commit (3f9c2ab)
```

Then link it to the product.

```bash
splent feature:add splent-io/splent_feature_billing
```

## Options

| Option | Description |
|--------|-------------|
| `--type` | `full` (default), `light`, `config` or `service`. See [Feature types](#feature-types). |
| `--docker` | Also scaffold `docker/`, for a feature that runs a server of its own. Works with any type. |
| `--frontend` | Also scaffold `frontend/` and `assets/js/scripts.js`, for a feature whose bundle the SPLENT toolchain builds, with npm dependencies of its own. Works with any type. Not with `--js`. See [With `--frontend`](#with---frontend). |
| `--js` | Also scaffold `assets/js/` with a `webpack.config.js`, the legacy mode, for a feature with a JavaScript bundle of its own. Works with any type. See [With `--js`](#with---js). |
| `--no-git` | Leave the feature without a git repository. |

---

## Feature types

| Type | Use it for | What you get |
|------|------------|--------------|
| **`full`** (default) | Domain features with CRUD, UI and database | Models, routes, services, repositories, hooks, signals, seeders, commands, templates, migrations and the full test suite |
| **`light`** | UI without database tables of its own | Routes, hooks, templates and functional tests. No models, migrations or seeders |
| **`config`** | Infrastructure (Redis, session backends, mail providers) | Only `config.py` with `inject_config()`, and unit tests |
| **`service`** | Backend services without UI (queues, integrations, APIs) | Services, config, commands, signals and unit tests. No routes or templates |

[Feature archetypes](/foundations/feature-anatomy/archetypes) explains when to pick each one.

## Generated structure

### full (default)

```
splent_feature_billing/
├── pyproject.toml
├── README.md               ← What the feature is; how to add, test and release it
├── MANIFEST.in
├── COPYING.LESSER          ← LGPL-3.0-or-later, the license it starts with
├── COPYING                 ← the GNU GPL the LGPL builds on
├── .gitignore
├── src/<namespace>/splent_feature_billing/
│   ├── __init__.py          ← Blueprint + register_service
│   ├── models.py            ← SQLAlchemy model
│   ├── repositories.py      ← Data access layer
│   ├── services.py          ← Business logic
│   ├── routes.py            ← Flask routes
│   ├── forms.py             ← WTForms
│   ├── hooks.py             ← Template hook registration
│   ├── signals.py           ← Signal definitions
│   ├── commands.py          ← CLI commands (feature:billing ...)
│   ├── config.py            ← Environment variable injection
│   ├── seeders.py           ← Dev/test data
│   ├── templates/billing/
│   │   └── index.html
│   ├── migrations/
│   │   ├── env.py
│   │   ├── alembic.ini
│   │   ├── script.py.mako
│   │   └── versions/
│   ├── translations/
│   └── tests/
│       ├── conftest.py
│       ├── unit/test_services.py
│       ├── integration/test_repositories.py
│       ├── functional/test_routes.py
│       ├── e2e/test_browser.py
│       └── load/locustfile.py
```

### light, config and service

Every type gets the same files at the feature root as `full`, and `tests/conftest.py` and `tests/unit/test_services.py` in the package. The rest of the package is this.

| Type | `__init__.py` | Other files |
|------|---------------|-------------|
| `light` | The blueprint only | `routes.py`, `hooks.py`, `templates/<name>/index.html`, `tests/functional/test_routes.py` |
| `config` | Calls `inject_config(app)` | `config.py` |
| `service` | Registers the service with `register_service` | `services.py` (a plain class: with no models there is no repository for `BaseService` to wrap), `config.py`, `signals.py`, `commands.py` |

### With `--docker`

`--docker` adds three files next to `pyproject.toml`, always together.

```
docker/
├── docker-compose.dev.yml
├── docker-compose.prod.yml
└── .env.example            ← the defaults product:env offsets per product
```

Every product that installs the feature gets its own instance of that stack. The command reminds you to replace every `CHANGEME` and then run [`check:infra`](/cli/check/infra). See [Feature Docker services](/foundations/feature-docker-services).

### With `--frontend`
{: #with---frontend }

`--frontend` gives a feature of any type a [`frontend/`](/cli/feature/compile#a-feature-with-frontend) of its own: `package.json`, which declares the bundle and the npm packages it imports, the `.npmrc` SPLENT owns, and the entry point.

```
splent_feature_charts/
├── frontend/
│   ├── package.json
│   └── .npmrc
└── src/<namespace>/splent_feature_charts/assets/js/
    └── scripts.js
```

There is no `webpack.config.js`: the SPLENT toolchain builds `scripts.js` into `assets/dist/charts.bundle.js` with its preset ([`feature:compile`](/cli/feature/compile)). Add a dependency with [`feature:npm`](/cli/feature/npm), which also writes `frontend/package-lock.json`.

```bash
splent feature:npm charts install chart.js@4.5.1
splent feature:compile charts
```

`.gitignore` and `MANIFEST.in` are written in their `frontend/` variants: `assets/meta` is ignored like `assets/dist`, no `.map` ships, and the sdist carries `frontend/package.json` and the lock.

### With `--js`
{: #with---js }

`--js` adds the entry point webpack compiles into `assets/dist/<feature>.bundle.js`, and its config, to a feature of any type. This is the legacy mode, which compiles against the product's `node_modules` and lasts until CLI 2.0; prefer [`--frontend`](#with---frontend).

```
src/<namespace>/splent_feature_charts/
└── assets/js/
    ├── scripts.js
    └── webpack.config.js
```

Without it the feature has no `assets/` and nothing compiles a bundle for it. Every `webpack.config.js` is a webpack that runs, a watcher at each development start of a product with the feature editable ([`feature:compile --watch`](/cli/feature/compile)) and a build in each image, so a feature with no JavaScript pays for neither. A plain stylesheet or a vendored library needs no bundle, and the feature registers it with `register_asset` (see [Assets per shell](/framework/menus-and-shells#assets-per-shell)). Up to CLI 1.36 every `full` feature got both files, `scripts.js` holding only a comment. [`feature:clean`](/cli/feature/clean) and [`feature:refine`](/cli/feature/refine) still recognise them as scaffold.

### License

A new feature starts under LGPL-3.0-or-later, the license SPLENT's own features use. `COPYING.LESSER` and `COPYING` hold the texts of the GNU Lesser General Public License and of the GNU General Public License it builds on, and `pyproject.toml` declares them, so a release takes them to PyPI.

```toml
[project]
license = "LGPL-3.0-or-later"
license-files = ["COPYING", "COPYING.LESSER"]
```

A product that uses the feature can carry any license of its own, and changes to the feature itself stay under the LGPL. To publish your feature under another license, replace both files and those two lines before the first release.

---

## Git repository

A release commits the version bump, tags it and pushes both, so a feature needs a repository of its own. `feature:create` runs `git init -b main` in the new feature, stages every file the scaffold wrote (the generated `.gitignore` applies) and commits them as `feat: scaffold <feature_name> with splent feature:create`.

The commit uses the identity git is configured with, `user.name` and `user.email` or the `GIT_AUTHOR_*` and `GIT_COMMITTER_*` variables. Git is never left to guess one from the user and host names. What remains for the first release is a repository on the forge, added as `origin`.

| Situation | Result |
|-----------|--------|
| Git has an identity | A repository on `main` with one commit, the scaffold |
| Git has no identity, or the commit fails | A repository on `main` with the scaffold staged. The output says why and shows the `git -C <feature> commit` to run |
| The workspace is itself inside a git repository | No repository of its own. The output names the one it is in |
| Git is not installed, or `--no-git` | No repository |

## Naming

A feature is named for what it does, never for a product. The command refuses a name that ends in a product's brand, the name of a product in the workspace without its generic words (`uvlhub` for `uvlhub_splent`, `innosoft` for `innosoft_app`): `splent_feature_auth_uvlhub` is refused, `splent_feature_marketplace` is not, since there the brand is the whole name. What only one product wants goes in the product, its templates, seeders and `[tool.splent.config]`. What several want goes in the base feature, as a slot, a registry or a setting. [`feature:refine`](/cli/feature/refine) refuses such a refiner, and [`product:validate`](/cli/product/validate) warns about the ones a product already has.

## Requirements

- The `<namespace>/<feature_name>` format. The namespace uses letters, digits, `-` and `_` and starts with a letter or digit. The name is `splent_feature_<name>`, where `<name>` starts with a lowercase letter and holds only lowercase letters, digits and `_`. Anything else is refused before a file is written, with `Invalid namespace '...'` or `Invalid feature name '...'`.
- No directory of that name at the workspace root. A directory left by a failed run is not completed, so remove it first.

## See also

- [`feature:add`](/cli/feature/add). Link the new feature to the selected product
- [`feature:clean`](/cli/feature/clean). Remove the scaffold you did not use
- [`feature:release`](/cli/feature/release). Publish the feature
- [Feature anatomy](/foundations/feature-anatomy). The full directory structure
