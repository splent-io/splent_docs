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

A product's `pyproject.toml` says which features it runs, at which versions, which SPL model it follows and what its production image installs. A feature's `pyproject.toml` carries its contract, what it provides, requires and lets others override. There is no other file for any of this.
{: .fs-5 .fw-300 }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## In a product

<figure class="splent-figure">
<svg viewBox="0 0 760 384" role="img" aria-labelledby="ppt-fig-title">
  <title id="ppt-fig-title">The tables of a product's pyproject.toml and what reads each one</title>
  <defs>
    <marker id="ppt-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">THE PRODUCT'S PYPROJECT.TOML</text>
  <text x="420" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">READ BY</text>

  <rect x="20" y="38" width="330" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="58" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">[project]</text>
  <text x="36" y="75" font-size="11" fill="var(--fg-muted)">name, version, Python dependencies</text>
  <line x1="352" y1="61" x2="416" y2="61" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ppt-arrow)"/>
  <rect x="420" y="38" width="320" height="46" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="436" y="66" font-size="12" fill="var(--fg)">pip, product:release</text>

  <rect x="20" y="94" width="330" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="114" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">[tool.splent]</text>
  <text x="36" y="131" font-size="11" fill="var(--fg-muted)">features, features_dev, features_prod, spl</text>
  <line x1="352" y1="117" x2="416" y2="117" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ppt-arrow)"/>
  <rect x="420" y="94" width="320" height="46" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="436" y="113" font-size="12" fill="var(--fg)">the framework at boot, product:resolve,</text>
  <text x="436" y="130" font-size="12" fill="var(--fg)">product:up, db:upgrade, product:build</text>

  <rect x="20" y="150" width="330" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="170" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">[tool.splent.spl_model]</text>
  <text x="36" y="187" font-size="11" fill="var(--fg-muted)">the DOI of the UVL model</text>
  <line x1="352" y1="173" x2="416" y2="173" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ppt-arrow)"/>
  <rect x="420" y="150" width="320" height="46" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="436" y="178" font-size="12" fill="var(--fg)">spl:*, product:validate, feature:order</text>

  <rect x="20" y="206" width="330" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="226" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">[tool.splent.runtime]</text>
  <text x="36" y="243" font-size="11" fill="var(--fg-muted)">framework, CLI and gunicorn pins</text>
  <line x1="352" y1="229" x2="416" y2="229" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ppt-arrow)"/>
  <rect x="420" y="206" width="320" height="46" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="436" y="234" font-size="12" fill="var(--fg)">product:build, the production Dockerfile</text>

  <rect x="20" y="262" width="330" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="282" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">[tool.splent.distributions]</text>
  <text x="36" y="299" font-size="11" fill="var(--fg-muted)">PyPI names that are not the feature's own</text>
  <line x1="352" y1="285" x2="416" y2="285" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ppt-arrow)"/>
  <rect x="420" y="262" width="320" height="46" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="436" y="290" font-size="12" fill="var(--fg)">feature:pip-install, in the image build</text>

  <rect x="20" y="318" width="330" height="46" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="338" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">[tool.splent.config]</text>
  <text x="36" y="355" font-size="11" fill="var(--fg-muted)">the feature settings the product decides</text>
  <line x1="352" y1="341" x2="416" y2="341" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ppt-arrow)"/>
  <rect x="420" y="318" width="320" height="46" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="436" y="346" font-size="12" fill="var(--fg)">product:env --merge, product:build</text>
</svg>
<figcaption>Each table has its readers. The feature lists are the ones almost every command reads.</figcaption>
</figure>

```toml
[project]
name = "sample_splent_app"
version = "0.0.1"
requires-python = ">=3.13"

[project.optional-dependencies]
dev = ["watchdog"]
core = ["splent_framework"]

[tool.splent]
cli_version = "1.44.0"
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

# Where the SPL model comes from, so any clone of this repository
# resolves it from UVLHub alone.
[tool.splent.spl_model]
mirror = "uvlhub.io"
doi = "10.5281/zenodo.23076870"
# Same line, every version. Used to report that a newer model exists.
concept_doi = "10.5281/zenodo.18873371"
version = "v4"
file = "sample_splent_spl.uvl"

# What the production image installs besides the features.
[tool.splent.runtime]
splent_framework = "1.26.0"
splent_cli = "1.44.0"
gunicorn = ">=23,<24"
```

Every entry of the three feature lists must be a feature of the SPL that `spl` names. [`product:validate`](/cli/product/validate) rejects any other with `Unknown feature(s) not in UVL`, and so do the pre-flight checks of `product:derive` and `product:build`.

`cli_version` records which CLI's templates the product was generated from, for [`product:drift`](/cli/product/drift). Building the product does not change it.

### Feature groups

Features are declared under `[tool.splent]` and not in `[project.optional-dependencies]`, because the `org/name@version` format is not PEP 508.

| Key | Loaded | Typical content |
|-----|--------|-----------------|
| `features` | In every environment | What the product needs everywhere |
| `features_dev` | With `SPLENT_ENV=dev` or `--dev` | Debug panels, fake data, mail catchers |
| `features_prod` | With `SPLENT_ENV=prod` or `--prod` | Monitoring, caching, analytics |

- The effective list is `features + features_dev` in development and `features + features_prod` in production.
- `SPLENT_ENV` is read like the Flask config profile reads it, trimmed and case-insensitive, with `development`, `production` and `testing` as aliases of `dev`, `prod` and `test`.
- Entries are deduplicated by feature, not by spelling. The org compares with `-` and `.` read as `_`, so `splent-io`, `splent_io` and `splent.io` are one org, and an entry without an org is `splent-io`. The first spelling is kept.
- The same feature declared with two different versions, or once pinned and once editable, is an error that names both entries.
- An entry with a version (`@v1.17.0`) is pinned and an entry without one is editable. Each list accepts both. See [Editable and pinned features](/foundations/editable-and-pinned).

A product that declares its features in `[project.optional-dependencies].features` and has no lists under `[tool.splent]` is read from there.

### The SPL model pin

`spl` names the product line. `[tool.splent.spl_model]` makes that name resolvable, since a name alone cannot be turned into a download. With the DOI here, any clone of the product fetches the model from UVLHub, with nothing else in the workspace and no marketplace.

| Key | Meaning |
|-----|---------|
| `mirror` | Where the model is published. Only `uvlhub.io` is implemented |
| `doi` | The DOI of this **version**. It is what gets downloaded, and it pins the exact bytes |
| `concept_doi` | The DOI of the line, the same for every version. [`spl:outdated`](/cli/spl/outdated) uses it to report a newer model |
| `version` | A label for people, and the key of the cache directory when it is known |
| `file` | The model's filename on UVLHub. Without it the CLI asks for `<name>.uvl` |

Write the block with [`spl:pin`](/cli/spl/pin), not by hand. It replaces the block whole. A product that names no SPL can point at a model file instead with `[tool.splent.uvl].file`, read from `<product>/uvl/<file>`. See [UVL feature model](/foundations/sources-of-truth/uvl#location).

### What the production image installs

`[tool.splent.runtime]` pins what the image installs besides the features, so one file names every SPLENT version a release runs.

| Key | Value |
|-----|-------|
| `splent_framework` | The framework the workspace develops against. [`product:build`](/cli/product/build#toolsplentruntime-in-pyprojecttoml) sets it on every build |
| `splent_cli` | The CLI that built the product last. `product:build` sets it too |
| `gunicorn` | `">=23,<24"`, yours to change |

A bare version means exactly that version, anything else is a pip specifier used as written. A package you add to the table is installed and left alone by the build. Third-party packages below these are pinned apart, in `docker/requirements.lock`, which is read back from the image rather than chosen.

### PyPI names that are not the feature's own

The image installs a pinned feature from PyPI by its name. When a version was published under another name, its `[project].name` (a personal release of `splent_feature_notes` published as `splent-feature-notes-alice`, say), the product records it so the image installs the right distribution.

```toml
[tool.splent.distributions]
splent_feature_notes = "splent-feature-notes-alice"
```

[`feature:attach`](/cli/feature/attach) writes the entry when the attached version's `[project].name` differs. [`feature:detach`](/cli/feature/detach) and [`feature:remove`](/cli/feature/remove) remove it.

### What the product's own tests are handed

`[tool.splent.test]` names the variables of the caller's environment the product's own tests need, such as the address of a server the caller started for them. [`product:test`](/cli/product/test#what-the-own-tests-are-handed) hands them over, into the web container too.

```toml
[tool.splent.test]
env = ["MIGRATION_V2_TEST_*"]
```

Each entry is a variable's name or a prefix ending in `*`. `SPLENT_*` and `MARIADB_*` are never handed over.

### Commands that edit it

[`feature:add`](/cli/feature/add), [`feature:attach`](/cli/feature/attach), [`feature:detach`](/cli/feature/detach), [`feature:remove`](/cli/feature/remove), [`feature:pin`](/cli/feature/pin), [`feature:unlock`](/cli/feature/unlock), [`feature:rename`](/cli/feature/rename), [`product:configure`](/cli/product/configure) and [`product:auto-require`](/cli/product/auto-require) write the product's `pyproject.toml` for you. [`feature:upgrade`](/cli/feature/upgrade) writes its pins, and [`product:build`](/cli/product/build) writes `[tool.splent.runtime]`. None of them rewrites the file. Each one edits only the entries it changes. Comments, blank lines, key order and quote style stay as they were, so the comments that explain each value of `[tool.splent.config]` survive any number of commands.

- An entry that changes is rewritten between its quotes, in its own quote style, so a comment after it stays.
- A new entry goes on its own line after the entry before it, with that entry's indentation. In a one-line list it goes after that entry on the same line.
- A removed entry takes its line with it, comment included.
- When a run of entries is replaced by a different number of entries, the old lines go with their comments, so no comment ends up beside an entry it was not written for.
- A product with `[tool.splent.config]` but no `[tool.splent]` header gets the header just before `[tool.splent.config]` and the comments above it. A product that declares its features in `[project.optional-dependencies]` and has no `[tool.splent]` gets the table added.
- A file with Windows line endings keeps them, and added lines use the file's own line ending.

The edited text is parsed again and compared with what the command meant to write. When the edit cannot be made exactly, for instance because the table is written with dotted keys (`splent.features = [...]` under `[tool]`), the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1. Symlinks and the manifest stay as they were, and `feature:unlock` removes the editable copy it had just made. `feature:rename` is the exception. It warns, renames the feature anyway and leaves the entry for you to edit.

---

## In a feature

Each feature is a Python package with its own `pyproject.toml`. Besides the package metadata it holds the **feature contract**, a machine-readable declaration of what the feature provides and requires. Here is `splent_feature_auth`, with long lists cut.

```toml
[project]
name = "splent_feature_auth"
version = "1.19.3"
requires-python = ">=3.13"

[tool.setuptools]
package-dir = { "" = "src" }

[tool.setuptools.packages.find]
where = ["src"]

# ── Feature Contract (auto-generated) ─────────────────────────────────────────
[tool.splent.contract]
description = "Authentication with registration, login, logout and session management"
archetype = "full"

[tool.splent.contract.provides]
routes       = ["/account", "/admin/users", "/login", "/logout"]
blueprints   = ["auth_bp"]
models       = ["ThrottleFailure", "User"]
commands     = ["create-user", "list-users", "set-password", "set-role"]
hooks        = ["layout.anonymous_sidebar", "layout.authenticated_sidebar"]
services     = ["AuthenticationService"]
signals      = ["user-deleting", "user-registered"]
translations = ["es"]
docker       = []

[tool.splent.contract.requires]
features  = []
env_vars  = ["AUTH_LOGIN_LAYOUT", "AUTH_NAV_LOGIN"]
signals   = []

[tool.splent.contract.extensible]
services  = ["AuthenticationService"]
models    = ["ThrottleFailure", "User"]
templates = ["auth/login_form.html", "auth/my_account.html"]
hooks     = ["auth.login.form_footer", "layout.anonymous_sidebar"]
routes    = true
```

### The feature contract

[`feature:contract --write`](/cli/feature/contract) generates `[tool.splent.contract]` from the source, and [`feature:release`](/cli/feature/release) refreshes it. You do not maintain it by hand.

| Field | Inferred from |
|-------|---------------|
| `archetype` | The source files. Models or migrations of its own make it `full`, routes only `light`, implemented services `service`, anything else `config` |
| `provides.routes` | `@<bp>.route(...)` decorators in `routes.py` |
| `provides.blueprints` | Blueprint variable names in `__init__.py` |
| `provides.models` | `class <Name>(db.Model)` in `models.py` |
| `provides.hooks` | `register_template_hook("slot", func)` calls in `hooks.py` |
| `provides.services` | `class <Name>(BaseService)` in `services.py`, plus `register_service(app, "Name", …)` calls in `__init__.py` |
| `provides.signals` | `define_signal("name")` calls in `signals.py` |
| `provides.translations` | Language directories under `translations/` |
| `provides.commands` | `@click.command("name")` decorators in `commands.py`. Only commands given an explicit string name are found |
| `provides.docker` | `docker-compose*.yml` and `docker-compose*.yaml` files in the feature's `docker/` |
| `requires.features` | Imports of other `splent_feature_*` packages, plus bare `service_proxy("XService")` calls resolved against the services other features register. An entry may carry a PEP 440 specifier written by hand (`"auth>=1.20.0"`), which a rewrite keeps and [`product:validate`](/cli/product/validate#version-floors) checks |
| `requires.features_optional` | What the feature uses only when installed. `service_proxy(...)` or `importlib.import_module(...)` calls wrapped in a tolerant `try`, signals of other features it connects to and their slots it fills, added to the entries written by hand. The marketplace shows them, and `feature:install` never enforces them |
| `requires.env_vars` | `os.getenv(...)` and `os.environ[...]` calls |
| `requires.signals` | `connect_signal("name", ...)` calls in `signals.py` |

The `requires` fields are read from the feature's code, never from its `tests/`, so a test that imports another feature does not make it a requirement.

**Preserved fields.** Regeneration keeps `description`, `category`, `tags`, `env`, `requires.features_manual` and `provides.routes_manual`.

- `features_manual` declares real dependencies static analysis cannot see, such as `team` storing photos through the media admin UI. `requires.features` is written as what the generator infers plus `features_manual`, so inferred entries go when the code stops using them and manual ones stay. [`check:contracts`](/cli/check/contracts) says when a manual entry is missing.
- `routes_manual` declares routes built from configuration at registration time, which have no literal path to find (a feature serving its pages under a word the product chooses). They are merged into `provides.routes`.
- `category` and `tags` are presentation metadata for the marketplace (`feature:search --category content`, the web catalog).

### `env` field

A feature that only belongs in one environment says so in its contract.

```toml
[tool.splent.contract]
description = "phpMyAdmin database management UI for development"
env = "dev"
```

`feature:install`, `feature:add` and `feature:attach` then place it in `features_dev` without `--dev`, and `product:configure` classifies it the same way. `product:build` reads only `features` and `features_prod` and never reads `env` itself, so a dev-only feature written by hand into `features` ships to production. Keep it in `features_dev`.

### Refinement section

A feature that refines another declares it in `[tool.splent.refinement]`.

```toml
[tool.splent.refinement]
refines = "splent_feature_notes"

[tool.splent.refinement.extends]
models = [{ target = "Notes", mixin = "NotesTagsMixin" }]

[tool.splent.refinement.overrides]
services = [{ target = "NotesService", replacement = "NotesServiceWithTags" }]
```

See [Refinement](/foundations/extensibility/refinement).

### Docker contract
{: #docker-contract }

A feature that ships Docker services declares them in `[tool.splent.contract.docker]`. `feature:contract --write` infers the section from `docker/docker-compose.yml`, and `feature:release` refreshes it. Here is `splent_feature_nginx`.

```toml
[tool.splent.contract.docker]
services    = ["splent_feature_nginx"]
ports       = ["${NGINX_HTTPS_HOST_PORT}:443", "${NGINX_HTTP_HOST_PORT}:80"]
volumes     = ["certbot_webroot", "letsencrypt"]
networks    = ["splent_network"]
build       = true            # the feature ships a Dockerfile
healthcheck = false           # whether the service defines a health check

[tool.splent.contract.docker.depends_on]
services = []                 # services of other features that must run first
```

| Field | Description |
|-------|-------------|
| `services` | Compose service names the feature defines |
| `ports` | Host-to-container port mappings. Host ports use a `_HOST_PORT` variable so the [port offset](/foundations/port-offset) applies |
| `volumes` | Named volumes the feature declares |
| `networks` | Docker networks it uses or creates |
| `build` | Whether the feature ships its own `Dockerfile` |
| `healthcheck` | Whether the service defines a health check |
| `depends_on.services` | Services of other features that must be running first |

[`check:infra`](/cli/check/infra) reads these declarations to find port conflicts, volume collisions and missing health checks across the product.

### Who reads the contract

| Consumer | Reads | Why |
|----------|-------|-----|
| `feature:install` | `requires.features`, `env` | Checks dependencies before installing, places the feature in the right list |
| `feature:add`, `feature:attach` | `env` | Places the feature in `features_dev` or `features_prod` |
| `feature:remove`, `feature:detach` | `requires.features`, `requires.features_manual` | Refuses while another feature depends on this one |
| `product:validate` | Every field | Finds conflicts between features |
| `product:build` | `extensible` and `[tool.splent.refinement]` | Writes them to `splent.contracts.json`, which the production image reads since it has no feature `pyproject.toml` |
| `export:puml` | Every field | Draws PlantUML diagrams |

---

## In splent_cli and splent_framework

The CLI and the framework are packages with their own `pyproject.toml` in the workspace.

```toml
[project]
name = "splent_cli"
version = "1.35.0"
```

| Consumer | Reads | Why |
|----------|-------|-----|
| `version` | `[project].version` | Shows the version from the source, so it is current even when the editable install was not refreshed |
| `doctor` | The installed package metadata of `splent_cli` and `splent_framework`, not this file | Checks that the CLI and framework major versions are compatible |
| `release:cli`, `release:framework` | `[project].version` | Bumps the version before tagging and publishing |

---

## Who reads what

| Section | Read by | Purpose |
|---------|---------|---------|
| `[project]` | pip, the framework, the CLI, release commands | Identity, version, Python constraint, dependencies |
| `[tool.splent].features`, `features_dev`, `features_prod` | The framework (loads them in topological order), `product:resolve`, `product:up` and `product:down`, `feature:compile`, `db:upgrade`, `db:migrate`, `db:seed`, `feature:status`, `product:build`, the startup scripts | The product's composition |
| `[tool.splent].spl` and `[tool.splent.spl_model]` | `spl:*`, `product:validate`, `product:missing`, `product:auto-require`, `feature:order`, `doctor` | Find the UVL model in the working copy, then the cache, then UVLHub by DOI |
| The same, in the framework | The running app | Finds the model **on disk only** to order features, and never downloads |
| `[tool.splent.runtime]` | The production Dockerfile, `product:build`, `product:release` | The framework, CLI and gunicorn the image installs. `product:release` refuses a pin PyPI does not serve |
| `[tool.splent.distributions]` | `feature:pip-install` | The PyPI name of a pinned feature published under another name |
| `[tool.splent.config]` | `product:env --merge`, `product:build` | [Feature settings](/foundations/feature-settings) the product decides |
| `[tool.splent.test]` | `product:test` | The variables of the caller's environment the product's own tests are handed |
| `[tool.splent.contract]` | `feature:install`, `feature:remove`, `feature:detach`, `product:validate`, `product:build`, `export:puml` | The feature's public interface |
| `[tool.splent.refinement]` | The framework, `product:validate`, `product:build` | What a refiner extends and overrides |
| `[tool.setuptools]` | pip | Package discovery in the `src/` layout |
