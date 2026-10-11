---
layout: default
title: pyproject.toml
parent: Sources of truth
grand_parent: Foundations
permalink: /foundations/sources-of-truth/pyproject
nav_order: 1
---

# pyproject.toml
{: .no_toc }

Every moving part of SPLENT reads from `pyproject.toml`. It is the only place where you declare what something is, what version it is, and what it depends on.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Why it matters

SPLENT does not use separate config files for versioning, feature declarations, deployment metadata, UVL configuration, or feature contracts. Everything lives in `pyproject.toml`. This means the following.

- There is no version drift between what is declared and what is installed.
- The CLI, the framework, and the cache all read from the same file.
- A product's entire composition (which features, at which version, for which environment) is readable in one place.
- A feature's public interface (routes, blueprints, models, dependencies) is declared alongside its version.

---

## In a product

A product's `pyproject.toml` is the authoritative definition of what that product is and what it is made of.

```toml
[project]
name = "sample_splent_app"
version = "0.0.1"
requires-python = ">=3.13"

[project.optional-dependencies]
dev = ["watchdog"]
core = ["splent_framework"]

[tool.splent]
cli_version = "1.4.5"
spl = "sample_splent_spl"

# Features active in ALL environments
features = [
    "splent-io/splent_feature_auth@v1.5.8",
    "splent-io/splent_feature_public@v1.6.0",
    "splent-io/splent_feature_theme@v0.12.1",
    "splent-io/splent_feature_settings@v0.4.0",
    "splent-io/splent_feature_redis@v1.5.6",
    "splent-io/splent_feature_mail@v1.3.6",
    "splent-io/splent_feature_admin@v1.0.0",
    "splent-io/splent_feature_profile",
    "splent-io/splent_feature_session_redis@v1.0.7",
    "splent-io/splent_feature_nginx@v1.0.0",
]

# Features active only in dev
features_dev = []

# Features active only in prod
features_prod = []

# Where the SPL model itself comes from. The name above is not enough
# to download anything, so the DOI travels with the product and any
# clone of this repository can resolve the model from UVLHub alone.
[tool.splent.spl_model]
mirror = "uvlhub.io"
doi = "10.5281/zenodo.23076870"
# Same line, every version. Used to report that a newer model exists.
concept_doi = "10.5281/zenodo.18873371"
version = "v4"
file = "sample_splent_spl.uvl"

# What the production image installs besides the features. splent
# product:build keeps splent_framework and splent_cli at the versions this
# product is built with; a bare version means exactly that version.
[tool.splent.runtime]
splent_framework = "1.18.1"
splent_cli = "1.33.0"
gunicorn = ">=23,<24"
```

Every entry in the three feature lists must be a feature of the SPL that `spl` names. [`product:validate`](/cli/product/validate) rejects one that is not with `Unknown feature(s) not in UVL`, and the pre-flight checks of `product:derive` and `product:build` stop on the same error.

### The SPL model pin

`spl` names the product line. `[tool.splent.spl_model]` is what makes that
name resolvable, since a name on its own cannot be turned into a download.
With the DOI recorded here, any clone of this repository fetches the model
from UVLHub with nothing else in the workspace and no marketplace.

| Key | Meaning |
|-----|---------|
| `mirror` | Where the model is published. Only `uvlhub.io` is implemented |
| `doi` | The **version** DOI. This is what gets downloaded, and it pins the exact bytes |
| `concept_doi` | The DOI of the line, stable across versions. Used by [`spl:outdated`](/cli/spl/outdated) to report that a newer model exists |
| `version` | A label for humans reading the file, and what the cache directory is keyed on when it is known |
| `file` | The model's filename on UVLHub. Without it the CLI asks for `<name>.uvl`. `spl:pin` writes it whenever the pin it records carries one |

The block is machine managed. Write it with [`spl:pin`](/cli/spl/pin)
rather than by hand, and it is replaced wholesale rather than merged.

### What the production image installs

The features are not all the production image installs from SPLENT. It also needs the framework, the CLI and a WSGI server, and `[tool.splent.runtime]` pins them, in the same file as the features, so one `pyproject.toml` says every SPLENT version a release runs.

| Key | Value |
|-----|-------|
| `splent_framework` | The framework the workspace develops against. [`product:build`](/cli/product/build#toolsplentruntime-in-pyprojecttoml) keeps it current |
| `splent_cli` | The CLI that built the product last. `product:build` keeps it current too |
| `gunicorn` | `">=23,<24"`, the product's to change |

A bare version means exactly that version, and anything else is a pip specifier used as written. A product can add a package of its own to the table and the build leaves it as it is. The production Dockerfile reads the table, so the image a clone of a release tag builds installs the same framework and CLI as the one the release pushed. Every third-party package below them is pinned apart, in `docker/requirements.lock`, because it is written from what the image installed rather than chosen.

`[tool.splent].cli_version` is not part of this. It records which CLI's templates the product was generated from, for [`product:drift`](/cli/product/drift), and it does not move when the product is built.

### PyPI names that are not the feature's own

A pinned feature is installed in the production image from PyPI by its
name. When a version was released under a PyPI name of its own (its
`[project].name`, for instance a personal release of
`splent_feature_notes` published as `splent-feature-notes-alice`), the
product records it, so the image installs the right distribution while
everything else keeps calling the feature `splent_feature_notes`.

```toml
[tool.splent.distributions]
splent_feature_notes = "splent-feature-notes-alice"
```

[`feature:attach`](/cli/feature/attach) writes the entry when the attached
version's `[project].name` differs, and [`feature:detach`](/cli/feature/detach)
and [`feature:remove`](/cli/feature/remove) remove it. A feature published
under its own name has no entry.

### Feature groups

Features are declared under `[tool.splent]`, not in `[project.optional-dependencies]`, because SPLENT feature entries use the `org/name@version` format which is not PEP 508 compliant.

| Key | When loaded | Example |
|-----|-------------|---------|
| `features` | Always (all environments) | Core features needed everywhere |
| `features_dev` | Only when `SPLENT_ENV=dev` or `--dev` | Debug panels, fake data generators, test seeders |
| `features_prod` | Only when `SPLENT_ENV=prod` or `--prod` | Monitoring, caching, analytics |

`SPLENT_ENV` is read the way the Flask config profile reads it, case-insensitive and trimmed, with `development`, `production` and `testing` accepted as aliases of `dev`, `prod` and `test`.

When running with `--dev`, the effective feature list is `features + features_dev`.
When running with `--prod`, the effective feature list is `features + features_prod`.
Entries are deduplicated by feature, not by spelling. The org is compared with `-` and `.` read as `_` (`splent-io`, `splent_io` and `splent.io` are one org), and an entry without an org is `splent-io`. The first spelling is kept. The same feature declared with two different versions (including one pinned and one editable) is an error that names both entries.

An entry with a version (`@v1.17.0`) is a pinned feature and an entry without one is editable. Each list accepts both kinds, and [Editable and pinned features](/foundations/editable-and-pinned) explains the difference.

### Who reads this

| Consumer | What it reads | Why |
|----------|--------------|-----|
| `splent_framework` | `[tool.splent].features` + env-specific | Discovers and loads features at runtime (in topological order) |
| `product:resolve` | `[tool.splent].features` + env-specific | Clones and installs all declared features |
| `product:up` / `product:down` | `[tool.splent].features` + env-specific | Starts/stops Docker containers for features |
| `feature:compile` | `[tool.splent].features` + env-specific | Compiles webpack assets for active features |
| `feature:order` | `[tool.splent].features` + UVL | Resolves and displays the topological load order |
| `db:upgrade` / `db:migrate` | `[tool.splent].features` + env-specific | Applies migrations in dependency order |
| `db:seed` | `[tool.splent].features` + UVL | Runs seeders in topological order |
| `feature:status` | `[tool.splent].features` + env-specific | Shows which features from pyproject are tracked in manifest |
| `spl:*` / `product:validate` / `product:missing` / `product:auto-require` | `[tool.splent].spl` plus `[tool.splent.spl_model]`, or `[tool.splent.uvl]` | Resolves the UVL model from the working copy, the cache, then UVLHub by DOI (preferred), or from the legacy per-product `uvl/` file |
| `splent_framework` (load order) | `[tool.splent].spl` plus `[tool.splent.spl_model]`, or `[tool.splent.uvl]` | Finds the model **on disk only** (working copy, cache, legacy per-product file) to order features; never downloads |
| `doctor` | Multiple sections | Validates the full product configuration |
| The production Dockerfile | `[tool.splent.runtime]` | Installs the framework, the CLI and gunicorn at those versions |
| `product:build` / `product:release` | `[tool.splent.runtime]` | Keep the framework and CLI pins current, and refuse a release PyPI could not serve |

{: .note }
> **Legacy support**. Products that still declare features under `[project.optional-dependencies].features` continue to work. The framework and CLI read from `[tool.splent.features]` first, then fall back to the legacy location.

### Commands that edit it

[`feature:add`](/cli/feature/add), [`feature:attach`](/cli/feature/attach), [`feature:detach`](/cli/feature/detach), [`feature:remove`](/cli/feature/remove), [`feature:pin`](/cli/feature/pin), [`feature:unlock`](/cli/feature/unlock), [`feature:rename`](/cli/feature/rename), [`product:configure`](/cli/product/configure) and [`product:auto-require`](/cli/product/auto-require) write the product's `pyproject.toml` for you, and [`feature:upgrade`](/cli/feature/upgrade) writes its pins, as [`product:build`](/cli/product/build) does with `[tool.splent.runtime]`. None of them rewrites the file. Each one edits only the entries it changes. Comments, blank lines, key order and quote style stay as they were, so the comments that explain each value of `[tool.splent.config]` survive any number of commands.

- An entry that changes is rewritten between its quotes, in the quote style it had, so a comment after it stays.
- A new entry goes on a line of its own after the entry before it, with that entry's indentation. In a list written on one line it goes after that entry on the same line.
- An entry that goes takes its own line with it, comment included.
- When a run of entries is replaced by a different number of entries, the old lines go with their comments, so no comment ends up beside an entry it was not written for.
- A product with `[tool.splent.config]` but no `[tool.splent]` header gets that header just before `[tool.splent.config]` and the comments above it. A legacy product that declares its features in `[project.optional-dependencies]` and has no `[tool.splent]` at all gets the table added.
- A file with Windows line endings keeps them, and the lines a command adds use the file's own line ending.

The edited text is parsed again and compared with what the command meant to write. When the edit cannot be made exactly, for instance because the table it has to change is written with dotted keys (`splent.features = [...]` under `[tool]`), the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1. Symlinks and the manifest stay as they were too, and `feature:unlock` removes the editable copy it had just made. `feature:rename` is the one exception. It warns and still renames the feature, leaving the entry for you to edit.

---

## In a feature

Each feature is its own Python package with its own `pyproject.toml`. It contains the package metadata and the **feature contract**, a machine-readable declaration of what the feature provides and requires.

```toml
[project]
name = "splent_feature_auth"
version = "1.2.2"
requires-python = ">=3.13"

[tool.setuptools]
package-dir = { "" = "src" }

[tool.setuptools.packages.find]
where = ["src"]

# ── Feature Contract (auto-generated) ─────────────────────────────────────────
[tool.splent.contract]
description = "Authentication feature: registration, login, logout, and session management"
archetype = "full"
category = "infrastructure"
tags = ["auth", "session"]

[tool.splent.contract.provides]
routes       = ["/login", "/logout", "/signup/"]
blueprints   = ["auth_bp"]
models       = ["User"]
commands     = []
hooks        = ["layout.anonymous_sidebar", "layout.authenticated_sidebar"]
services     = ["AuthenticationService"]
signals      = ["user-registered"]
translations = ["es"]
docker       = []

[tool.splent.contract.requires]
features  = []
env_vars  = ["SECRET_KEY"]
signals   = []

[tool.splent.contract.extensible]
services  = ["AuthenticationService"]
models    = ["User"]
templates = ["auth/login_form.html", "auth/signup_form.html"]
hooks     = ["layout.anonymous_sidebar", "layout.authenticated_sidebar"]
routes    = true
```

### The feature contract

The `[tool.splent.contract]` section is **auto-generated by `splent feature:contract --write`** and kept up to date by `splent feature:release`. You do not need to maintain it manually.

| Field | Inferred from |
|-------|--------------|
| `archetype` | Source-file analysis (models → `full`, routes only → `light`, implemented services → `service`, otherwise `config`) |
| `provides.routes` | `@<bp>.route(...)` decorators in `routes.py` |
| `provides.blueprints` | Blueprint variable names in `__init__.py` |
| `provides.models` | `class <Name>(db.Model)` in `models.py` |
| `provides.hooks` | `register_template_hook("slot", func)` calls in `hooks.py` |
| `provides.services` | `class <Name>(BaseService)` in `services.py` **plus** `register_service(app, "Name", …)` calls in `__init__.py` |
| `provides.signals` | `define_signal("name")` calls in `signals.py` |
| `provides.translations` | Language directories under `translations/` |
| `provides.commands` | `@click.command("name")` decorators in `commands.py`. Only a command given an explicit string name is found |
| `provides.docker` | `docker-compose*.yml` / `docker-compose*.yaml` files in the feature's `docker/` directory |
| `requires.features` | Imports of other `splent_feature_*` packages **plus** bare `service_proxy("XService")` usages resolved against the other features' registered services |
| `requires.features_optional` | `service_proxy(...)` usages wrapped in `try:`, the codebase idiom for graceful degradation (e.g. public showing events only when installed). Soft, shown by the marketplace but never enforced by `feature:install` |
| `requires.env_vars` | `os.getenv(...)` and `os.environ[...]` calls |
| `requires.signals` | `connect_signal("name", ...)` calls in `signals.py` |

The `requires` fields are read from the feature's own code, never from its `tests/` directory, so a test that imports another feature to build a scenario does not turn it into a requirement.

**Preserved fields.** `description`, `category`, `tags`, `env`,
`requires.features_manual` and `provides.routes_manual` survive
regeneration. Set them once and they stay. `features_manual` declares real
dependencies that static analysis cannot see (e.g. `team` storing photos
through the media admin UI); the generator writes `requires.features` as
the union of what it infers plus `features_manual`, so auto-inferred
entries expire when the code stops using them while manual ones persist.
`check:contracts` tells you when a manual entry is missing. `routes_manual`
declares routes built from configuration at registration time, which have
no literal path for the scan to find (a feature serving its pages under a
word the product chooses); the generator merges them into
`provides.routes`. `category` and `tags` are presentation metadata
for the marketplace (`feature:search --category content`, the web catalog).

### `env` field

Features that only belong in a specific environment declare `env` in their contract.

```toml
[tool.splent.contract]
description = "phpMyAdmin database management UI for development"
env = "dev"
```

When `env = "dev"` is set, the following happens.
- `feature:install`, `feature:add`, and `feature:attach` automatically place the feature in `features_dev` (no need for `--dev` flag)
- `product:configure` classifies it correctly
- Because the feature sits in `features_dev`, `product:build` leaves it out of production artifacts. The build reads `features` and `features_prod` only

`product:build` never reads `env` itself. The field acts when the feature is placed, so a dev-only feature written by hand into `features` ships to production. Keep such a feature in `features_dev`.

### Refinement section

Features that refine another feature declare it in `[tool.splent.refinement]`.

```toml
[tool.splent.refinement]
refines = "splent_feature_notes"

[tool.splent.refinement.extends]
models = [{ target = "Notes", mixin = "NotesTagsMixin" }]

[tool.splent.refinement.overrides]
services = [{ target = "NotesService", replacement = "NotesServiceWithTags" }]
```

See [Refinement](/foundations/extensibility/refinement) for the full explanation.

### Docker contract
{: #docker-contract }

Features that ship Docker infrastructure declare it in `[tool.splent.contract.docker]`. This section is auto-inferred from the feature's `docker/docker-compose.yml` by `feature:contract --write` and updated during `feature:release`.

```toml
[tool.splent.contract.docker]
services    = ["splent_feature_redis"]
ports       = ["${REDIS_HOST_PORT}:6379"]
volumes     = []
networks    = ["splent_network"]
build       = false          # true if the feature includes a Dockerfile
healthcheck = false           # true if the service defines a health check

[tool.splent.contract.docker.depends_on]
services = []                # other feature Docker services this one requires
```

Port variables use the `_HOST_PORT` suffix so the [port offset](/foundations/port-offset) mechanism adjusts them automatically.

| Field | Description |
|-------|-------------|
| `services` | Docker Compose service names defined by this feature |
| `ports` | Host-to-container port mappings (`"host:container"`) |
| `volumes` | Named volumes declared by this feature |
| `networks` | Docker networks used or created |
| `build` | Whether the feature includes a custom `Dockerfile` |
| `healthcheck` | Whether the service defines a Docker health check |
| `depends_on.services` | Service names from other features that must be running first |

Here is an example for nginx (with custom Dockerfile for prod).

```toml
[tool.splent.contract.docker]
services    = ["splent_feature_nginx"]
ports       = ["${NGINX_HTTP_HOST_PORT}:80", "${NGINX_HTTPS_HOST_PORT}:443"]
volumes     = ["letsencrypt", "certbot_webroot"]
networks    = ["splent_network"]
build       = true
healthcheck = false

[tool.splent.contract.docker.depends_on]
services = []
```

[`check:infra`](/cli/check/infra) reads these declarations to detect port conflicts, volume collisions, and missing health checks across the entire product.

The following consumers read the contract.

| Consumer | What it reads | Why |
|----------|--------------|-----|
| `feature:install` | `requires.features`, `env` | Checks dependencies before installing; auto-detects dev/prod scope |
| `feature:add` / `feature:attach` | `env` | Auto-classifies into `features_dev` or `features_prod` |
| `feature:remove` / `feature:detach` | `requires.features`, `requires.features_manual` | Blocks removal if another feature depends on this one |
| `product:validate` | All contract fields | Detects conflicts between features |
| `product:build` | `extensible`, plus `[tool.splent.refinement]` | Writes them to `splent.contracts.json`, which the production image reads because it has no feature `pyproject.toml` to read |
| `export:puml` | All contract fields | Generates PlantUML diagrams |

---

## In splent_cli and splent_framework

The CLI and the framework are themselves Python packages with their own `pyproject.toml` files inside the workspace.

```toml
[project]
name = "splent_cli"
version = "1.7.0"
```

The following consumers read this.

| Consumer | What it reads | Why |
|----------|--------------|-----|
| `version` | `[project].version` | Reads directly from source, never from stale installed metadata |
| `doctor` | The installed `splent_cli` and `splent_framework` package metadata, not this file | Cross-checks CLI and framework major versions for compatibility |
| `release:cli`, `release:framework` | `[project].version` | Bumps the version before tagging and publishing |

{: .important }
The `version` command reads CLI and framework versions directly from their `pyproject.toml` files in the workspace, not from `importlib.metadata`. This ensures the version shown is always current, even if the editable install has not been refreshed since the last version bump.

---

## Key sections reference

| Section | Used by | Purpose |
|---------|---------|---------|
| `[project].name` | pip, framework, CLI | Package identity |
| `[project].version` | `version`, `doctor`, release commands | Current version |
| `[project].requires-python` | pip | Python version constraint |
| `[project].dependencies` | `doctor` | Runtime dependency validation |
| `[project.optional-dependencies].dev` | pip | Development dependencies |
| `[project.optional-dependencies].core` | pip | Core framework dependency |
| `[tool.splent].features` | framework, CLI, startup scripts | Base feature composition (all envs) |
| `[tool.splent].features_dev` | framework, CLI, startup scripts | Dev-only features |
| `[tool.splent].features_prod` | framework, CLI, startup scripts | Prod-only features |
| `[tool.splent].spl` | `product:validate`, `product:missing`, `product:auto-require`, `doctor`, `feature:order` | SPL name. Resolved to a model through the working copy, the cache, then UVLHub |
| `[tool.splent.spl_model]` | Everything that resolves the SPL above | The DOI pointer that makes the name resolvable. Written by [`spl:pin`](/cli/spl/pin) |
| `[tool.splent.runtime]` | The production Dockerfile, `product:build`, `product:release` | The framework, the CLI and gunicorn the production image installs. Kept current by `product:build` |
| `[tool.splent.uvl]` | `product:validate`, `product:missing`, `product:auto-require`, `doctor`, `feature:order` | **(Legacy)** UVL model location and metadata; still supported, but `spl` is preferred |
| `[tool.splent.contract]` | `feature:remove`, `feature:detach`, `product:validate`, `product:build`, `export:puml` | Feature public interface declaration |
| `[tool.setuptools]` | pip | Package discovery (`src/` layout) |
