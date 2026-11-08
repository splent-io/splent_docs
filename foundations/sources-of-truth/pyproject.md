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

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

Your product's `pyproject.toml` says which features it runs, at which versions, which SPL model it follows and what its production image installs. A feature's `pyproject.toml` carries its contract, what it provides and requires. There is no other file for any of this.

```toml
[tool.splent]
spl = "my_spl"
features = [
    "splent-io/splent_feature_notes@v1.5.8",
    "splent-io/splent_feature_reports",
]
```

This product follows the line `my_spl` and runs two features, one pinned and one editable.

---

## What a product's file holds
{: #in-a-product }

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
name = "my_product"
version = "0.0.1"
requires-python = ">=3.13"

[project.optional-dependencies]
dev = ["watchdog"]
core = ["splent_framework"]

[tool.splent]
cli_version = "1.44.0"
spl = "my_spl"
features = [
    "splent-io/splent_feature_notes@v1.5.8",
    "splent-io/splent_feature_notes_tags@v0.4.0",
    "splent-io/splent_feature_cache@v1.5.6",
    "splent-io/splent_feature_reports",
]
features_dev = []
features_prod = []

[tool.splent.spl_model]
mirror = "uvlhub.io"
doi = "10.5281/zenodo.10000002"
concept_doi = "10.5281/zenodo.10000001"
version = "v2"
file = "my_spl.uvl"

[tool.splent.runtime]
splent_framework = "1.26.0"
splent_cli = "1.44.0"
gunicorn = ">=23,<24"
```

Every feature you list must belong to the SPL that `spl` names. [`product:validate`](/cli/product/validate) rejects any other with `Unknown feature(s) not in UVL`. `cli_version` records which CLI's templates the product came from, for [`product:drift`](/cli/product/drift).

### Choosing where a feature loads
{: #feature-groups }

| Key | Loaded | Typical content |
|-----|--------|-----------------|
| `features` | In every environment | What the product needs everywhere |
| `features_dev` | With `SPLENT_ENV=dev` | Debug panels, fake data, mail catchers |
| `features_prod` | With `SPLENT_ENV=prod` | Monitoring, caching, analytics |

Development runs `features + features_dev`, and production runs `features + features_prod`. An entry with `@<tag>` is pinned and one without is editable. See [Editable and pinned features](/foundations/editable-and-pinned).

A feature is the same whatever the spelling of its org (`splent-io`, `splent_io` and `splent.io` are one org), and an entry without an org is `splent-io`. Declaring the same feature twice with different versions, or once pinned and once editable, is an error.

### Pinning the SPL model
{: #the-spl-model-pin }

`[tool.splent.spl_model]` turns the name in `spl` into a download, so any clone fetches the model from UVLHub with nothing else. Write it with [`spl:pin`](/cli/spl/pin), not by hand.

| Key | Meaning |
|-----|---------|
| `mirror` | Where the model is published. Only `uvlhub.io` is implemented |
| `doi` | The DOI of this version, which pins the exact bytes |
| `concept_doi` | The DOI of the line. [`spl:outdated`](/cli/spl/outdated) uses it to find a newer model |
| `version` | A label for people, and the cache directory's name |
| `file` | The model's filename on UVLHub. Without it, `<name>.uvl` |

A product that names no SPL can point at a model file with `[tool.splent.uvl].file` instead. See [UVL feature model](/foundations/sources-of-truth/uvl#location).

### Pinning what the image installs
{: #what-the-production-image-installs }

`[tool.splent.runtime]` pins what the image installs besides the features. [`product:build`](/cli/product/build#toolsplentruntime-in-pyprojecttoml) sets `splent_framework` and `splent_cli` on every build, and `gunicorn` is yours to change. A bare version means exactly that version, anything else is a pip specifier. A package you add is installed and left alone. Third-party packages are pinned apart, in `docker/requirements.lock`.

### Installing a feature published under another name
{: #pypi-names-that-are-not-the-features-own }

```toml
[tool.splent.distributions]
splent_feature_notes = "splent-feature-notes-alice"
```

When a version was published under another `[project].name`, the image installs that distribution. [`feature:attach`](/cli/feature/attach) writes the entry, and [`feature:detach`](/cli/feature/detach) and [`feature:remove`](/cli/feature/remove) remove it.

### Handing variables to your product's tests
{: #what-the-products-own-tests-are-handed }

```toml
[tool.splent.test]
env = ["MIGRATION_V2_TEST_*"]
```

[`product:test`](/cli/product/test#what-the-own-tests-are-handed) hands these variables of your environment to your product's own tests, in the web container too. Each entry is a name or a prefix ending in `*`. `SPLENT_*` and `MARIADB_*` are never handed over.

### Deciding feature settings

`[tool.splent.config]` holds the feature settings your product decides. See [Feature settings](/foundations/feature-settings).

### Overriding a dependency for the whole product
{: #product-overrides }

```toml
[tool.uv]
override-dependencies = ["python-sat==1.9.dev21"]
```

Your product's overrides join those of its features, and win over them for the same package. When two features override one package differently, [`product:build`](/cli/product/build#dockerrequirementsoverrides) stops and names both, and an entry here settles it. See [Overriding a dependency's pin](#feature-overrides).

---

## Commands that edit it
{: #commands-that-edit-it }

[`feature:add`](/cli/feature/add), [`feature:attach`](/cli/feature/attach), [`feature:detach`](/cli/feature/detach), [`feature:remove`](/cli/feature/remove), [`feature:pin`](/cli/feature/pin), [`feature:unlock`](/cli/feature/unlock), [`feature:rename`](/cli/feature/rename), [`product:configure`](/cli/product/configure) and [`product:auto-require`](/cli/product/auto-require) write your product's `pyproject.toml`. [`feature:upgrade`](/cli/feature/upgrade) writes its pins, and [`product:build`](/cli/product/build) writes `[tool.splent.runtime]`.

None of them rewrites the file. Each edits only the entries it changes. Comments, blank lines, key order and quote style stay as they were, so the comments that document your settings survive any number of commands.

- A changed entry is rewritten between its quotes, so a comment after it stays.
- A new entry goes on its own line after the one before it, with the same indentation.
- A removed entry takes its line with it, comment included.
- Windows line endings stay.

When an edit cannot be made exactly, for instance with dotted keys (`splent.features = [...]` under `[tool]`), the command writes nothing, prints `<path> was left as it was, because <reason>` and exits 1. `feature:rename` is the exception. It warns, renames the feature anyway and leaves the entry for you.

---

## What a feature's file holds
{: #in-a-feature }

A feature is a Python package with its own `pyproject.toml`. Besides the package metadata, it holds the feature contract.

```toml
[project]
name = "splent_feature_notes"
version = "1.5.8"
requires-python = ">=3.13"

[tool.splent.contract]
description = "Notes with a list, an editor and an admin screen"
archetype = "full"

[tool.splent.contract.provides]
routes   = ["/notes/", "/notes/create"]
models   = ["Notes"]
services = ["NotesService"]

[tool.splent.contract.requires]
features = []
env_vars = ["NOTES_NAV", "NOTES_PATH"]

[tool.splent.contract.extensible]
services  = ["NotesService"]
templates = ["notes/index.html"]
```

### The feature contract
{: #the-feature-contract }

[`feature:contract --write`](/cli/feature/contract) generates the contract from the source, and [`feature:release`](/cli/feature/release) refreshes it, so you never maintain it by hand. [Feature contract](/foundations/feature-anatomy/contract) explains each field and what it is inferred from.

A feature that belongs in one environment says so with `env = "dev"` or `env = "prod"` in `[tool.splent.contract]`. `feature:install`, `feature:add`, `feature:attach` and `product:configure` then place it in the right list.

{: .warning }
> `product:build` never reads `env` itself. A development feature written by hand into `features` ships to production, so keep it in `features_dev`.

A refiner declares what it refines in `[tool.splent.refinement]`. See [Refinement](/foundations/extensibility/refinement).

### Overriding a dependency's pin
{: #feature-overrides }

Some packages pin a dependency tighter than they need. `flamapy-sat` asks for `python-sat~=0.1.7`, a release with no wheel for current Pythons, so every install compiled it for two minutes. Override it in the feature.

```toml
[tool.uv]
override-dependencies = ["python-sat>=1.8.dev19"]
```

The override replaces whatever any requirement asks of that package, so only declare one you have tested. It is uv's own setting, so `uv pip install` in the feature's checkout already applies it. Every product that declares the feature applies it too, in development and in its image, through [`docker/requirements.overrides`](/cli/product/build#dockerrequirementsoverrides). pip has no overrides, so these installs go through uv.

### The Docker contract
{: #docker-contract }

A feature that ships Docker services gets `[tool.splent.contract.docker]`, inferred from its compose file.

```toml
[tool.splent.contract.docker]
services    = ["splent_feature_proxy"]
ports       = ["${PROXY_HTTPS_HOST_PORT}:443", "${PROXY_HTTP_HOST_PORT}:80"]
volumes     = ["certbot_webroot", "letsencrypt"]
networks    = ["splent_network"]
build       = true
healthcheck = false

[tool.splent.contract.docker.depends_on]
services = []
```

[`check:infra`](/cli/check/infra) reads it to find port conflicts, volume collisions and missing health checks.

---

## Who reads what

| Section | Read by |
|---------|---------|
| `[project]` | pip, the framework, the CLI, the release commands |
| `[tool.splent]` feature lists | The framework at boot, `product:resolve`, `product:up`, `db:upgrade`, `db:migrate`, `db:seed`, `product:build`, the startup scripts |
| `[tool.splent].spl`, `[tool.splent.spl_model]` | `spl:*`, `product:validate`, `product:missing`, `product:auto-require`, `feature:order`, `doctor`. The running app reads the model from disk only, to order features |
| `[tool.splent.runtime]` | The production Dockerfile, `product:build`, `product:release` |
| `[tool.splent.distributions]` | `feature:pip-install` |
| `[tool.splent.config]` | `product:env --merge`, `product:build` |
| `[tool.splent.test]` | `product:test` |
| `[tool.uv] override-dependencies` | `product:build`, `feature:pip-install`, the startup scripts |
| `[tool.splent.contract]` | `feature:install`, `feature:add`, `feature:attach`, `feature:remove`, `feature:detach`, `product:validate`, `product:build`, `export:puml` |
| `[tool.splent.refinement]` | The framework, `product:validate`, `product:build` |

The CLI and the framework have their own `pyproject.toml` in the workspace. `version` shows the CLI's version from it, and `release:cli` and `release:framework` bump it.
