---
layout: default
title: product:build
parent: Product Release & Deploy
grand_parent: SPLENT CLI
permalink: /cli/product/build
nav_order: 1
---

# product:build
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`product:build` prepares your product for production. It checks the product, writes the deploy bundle `deploy/` and the pins the image is built from, and builds the production image. Commit what it writes, and a clone of the repository deploys with `docker compose` alone.

```bash
splent product:build
```

```
🏗️  Building deployment artifacts for product: my_first_app

  validate UVL configuration is satisfiable
  contract no conflicts detected
  refiners no collisions detected (0 refiners)
  features  all 7 feature(s) versioned and on PyPI
📦 Generating deploy/.env.example...
✅ Created: /workspace/my_first_app/deploy/.env.example

🐳 Generating deploy/docker-compose.yml...
✅ Created: /workspace/my_first_app/deploy/docker-compose.yml
✅ Pinned splent_framework 1.26.0, splent_cli 1.44.0, gunicorn >=23,<24 in pyproject.toml [tool.splent.runtime]
✅ Created: /workspace/my_first_app/splent.contracts.json
✅ Created: /workspace/my_first_app/docker/frontend.lock.json
✅ Staged the UVL model: /workspace/my_first_app/docker/spl/sample_splent_spl/sample_splent_spl.uvl

🐳 Building Docker image: my_first_app:0.0.1...
...
✅ Image built: my_first_app:0.0.1
✅ Pinned 45 third-party package(s) in docker/requirements.lock

🎯 product:build completed successfully.
```

The image takes several minutes the first time. Later builds reuse what has not changed, see [Docker image](#docker-image). [Build, deploy and release](/foundations/build-deploy-release) tells this command apart from [`product:deploy`](/cli/product/deploy) and [`product:release`](/cli/product/release).

---

## What it writes
{: #what-it-writes }

<figure class="splent-figure">
<svg viewBox="0 0 760 330" role="img" aria-labelledby="pb-fig-title">
  <title id="pb-fig-title">What product:build reads and what it writes</title>
  <defs>
    <marker id="pb-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">READS</text>
  <rect x="20" y="40" width="180" height="80" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="110" y="74" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">pyproject.toml</text>
  <text x="110" y="96" text-anchor="middle" font-size="12" fill="var(--fg-muted)">feature and runtime pins</text>
  <rect x="20" y="136" width="180" height="80" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="110" y="170" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Pinned releases</text>
  <text x="110" y="192" text-anchor="middle" font-size="12" fill="var(--fg-muted)">in .splent_cache</text>
  <rect x="20" y="232" width="180" height="80" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="110" y="266" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">UVL model</text>
  <text x="110" y="288" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the pinned version</text>

  <line x1="202" y1="80" x2="246" y2="80" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pb-arrow)"/>
  <line x1="202" y1="176" x2="246" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pb-arrow)"/>
  <line x1="202" y1="272" x2="246" y2="272" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pb-arrow)"/>

  <rect x="250" y="40" width="230" height="272" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="365" y="70" text-anchor="middle" font-size="14" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">product:build</text>
  <circle cx="280" cy="112" r="11" fill="var(--brand)"/>
  <text x="280" y="116" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">1</text>
  <text x="300" y="108" font-size="14" font-weight="600" fill="var(--fg-strong)">Check</text>
  <text x="300" y="126" font-size="12" fill="var(--fg-muted)">model, contracts, releases</text>
  <circle cx="280" cy="188" r="11" fill="var(--brand)"/>
  <text x="280" y="192" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">2</text>
  <text x="300" y="184" font-size="14" font-weight="600" fill="var(--fg-strong)">Write</text>
  <text x="300" y="202" font-size="12" fill="var(--fg-muted)">the bundle and the pins</text>
  <circle cx="280" cy="264" r="11" fill="var(--brand)"/>
  <text x="280" y="268" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">3</text>
  <text x="300" y="260" font-size="14" font-weight="600" fill="var(--fg-strong)">Build the image</text>
  <text x="300" y="278" font-size="12" fill="var(--fg-muted)">skipped with --no-image</text>

  <line x1="482" y1="88" x2="526" y2="88" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pb-arrow)"/>
  <line x1="482" y1="196" x2="526" y2="196" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pb-arrow)"/>
  <line x1="482" y1="284" x2="526" y2="284" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pb-arrow)"/>

  <text x="530" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">WRITES</text>
  <rect x="530" y="40" width="210" height="96" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="546" y="62" font-size="13" font-weight="600" fill="var(--fg-strong)">deploy/, what a server runs</text>
  <g font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">
    <text x="546" y="82">docker-compose.yml</text>
    <text x="546" y="98">.env.example</text>
    <text x="546" y="114">features/&lt;service&gt;/</text>
    <text x="546" y="130">README.md</text>
  </g>
  <rect x="530" y="148" width="210" height="96" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="546" y="170" font-size="13" font-weight="600" fill="var(--fg-strong)">What the image is built from</text>
  <g font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">
    <text x="546" y="190">[tool.splent.runtime]</text>
    <text x="546" y="206">docker/requirements.lock</text>
    <text x="546" y="222">splent.contracts.json</text>
    <text x="546" y="238">docker/spl/&lt;spl&gt;/</text>
  </g>
  <rect x="530" y="256" width="210" height="56" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="635" y="280" text-anchor="middle" font-size="12.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">&lt;product&gt;:&lt;version&gt;</text>
  <text x="635" y="299" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the image, on this machine</text>
</svg>
<figcaption>Everything it writes except the image is committed with the product. A clone deploys with it and builds the same image.</figcaption>
</figure>

Everything comes from the releases your `pyproject.toml` pins, never from the editable copies in your workspace.

| Path | What it is |
|------|------------|
| `deploy/docker-compose.yml` | Every service of the product and its features, in one Compose project that runs with Docker alone |
| `deploy/.env.example` | Every production setting. Secrets are empty and marked `# required` |
| `deploy/features/<service>/` | The Dockerfiles and files of the features' own services |
| `deploy/docker-compose.build.yml` | An override that builds the web image instead of pulling a published one |
| `deploy/README.md` | How to run and upgrade the bundle, for whoever runs the server |
| `[tool.splent.runtime]` | The framework, the CLI and gunicorn the image installs, in `pyproject.toml` |
| `docker/requirements.lock` | Every third-party package the image installs, at an exact version |
| `docker/requirements.overrides` | The dependency overrides of the product and its features, when there are any |
| `docker/frontend.lock.json` | The bundle of every feature with `frontend/`, which the image checks |
| `splent.contracts.json` | The contracts and parameter schemas of the features, which the image reads |
| `docker/spl/<spl>/` | The UVL model the product pins |

The settings of a real deployment go in `deploy/.env`, which [`product:deploy`](/cli/product/deploy) writes and git never sees.

---

## Writing the files without the image

```bash
splent product:build --no-image
```

Every file is written and no image is built. Use it when a server or your CI builds the image.

---

## Fixing a failed check
{: #pre-flight-checks }

Before it writes anything, the build checks the prod selection (`features` plus `features_prod`) as [`product:validate`](/cli/product/validate) would, in phases 1, 2, 4, 6 and 7, and adds two checks of its own. When one fails it says why and writes nothing.

| Check | Fails when | Fix |
|-------|------------|-----|
| Pinned releases | A pinned prod feature is not in `.splent_cache` or not linked in `<product>/features/` | [`product:resolve`](/cli/product/resolve) |
| Feature readiness | A prod feature has no version, or its version is neither on PyPI nor tagged on the forge | [`feature:release`](/cli/feature/release) it, and pin the release |
| Validation | A feature listed twice, an `spl` with no model, or an error in the selection, the contracts, the refiners, a [parameter](/cli/product/validate#phase-6-parameters) or a [bundle](/cli/product/validate#phase-7-frontend) | What the line says, or `product:validate` for details |

```
  The build reads the releases pyproject.toml pins, and these are not resolved in this workspace.
    splent_feature_reports@v0.2.1  not in .splent_cache

  Run splent product:resolve and build again.
```

A feature only tagged on the forge passes with a warning, and the image installs it from its tag.

---

## Keeping the files in step with the pins
{: #after-a-pin-changes }

The product's CI fails when the committed files do not match the pinned releases. The commands that change the selection or the pins write them again for you, such as [`feature:attach`](/cli/feature/attach), [`feature:upgrade`](/cli/feature/upgrade), `feature:pin`, `feature:add`, `feature:remove` and [`product:resolve`](/cli/product/resolve).

```
  Updated deploy, splent.contracts.json for the pins, as product:build --no-image writes them. Commit them with the pins.
```

They do it only in a product that already has `deploy/docker-compose.yml`, and leave `[tool.splent.runtime]` alone.

---

## Advanced

{: .note }
> A feature service that runs once, such as an init job, must say `restart: "no"`, quoted, or it gets `unless-stopped` and runs again after every exit. See [Features that run a server](/foundations/feature-docker-services#restart-and-health-in-production).

{: .note }
> `deploy/features/` is rebuilt on every build from each feature's `docker/` directory. A file you add there by hand disappears.

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `--no-image` | Write every file, but do not build the image |

### Errors and warnings

| Message | What to do |
|---------|------------|
| `Product has no docker/ directory.` | Run [`product:sync-template`](/cli/product/sync-template) |
| `Dockerfile not found` | Run `splent product:sync-template`. The files are written, the image is not |
| `docker/Dockerfile.<product>.prod comes from an older CLI` | Run `splent product:sync-template <product> --docker` and build again |
| `PyPI does not serve splent_framework==<version>` | Release the framework or the CLI first, or the image build fails at that install |
| `.gitignore leaves out what a clean clone needs` | Remove the rules that match the listed files |
| `Docker image build failed.` | Read the Docker output above it |

### `deploy/docker-compose.yml`
{: #deploydocker-composeyml }

The product's `docker-compose.prod.yml` (or `docker-compose.yml`) merged with every feature's. A feature service replaces a product service of the same name, with a warning.

| Setting | Value |
|---------|-------|
| Project | `<product>_deploy`, on its own network |
| Env file | `deploy/.env`, for every service |
| Ports | `${SPLENT_WEB_PORT:-<port>}` and `${SPLENT_DB_PORT:-<port>}`, the database on loopback unless `SPLENT_DB_BIND_HOST` says otherwise |
| Web image | `${SPLENT_IMAGE:-<registry>/<org>/<product>:stable}` once a release publishes an image, otherwise a build from the repository. `<org>` is that of the product's repository on the default host, even when `origin` points elsewhere. See [Running a published image](/cli/product/deploy#running-a-published-image) |
| Required settings | Under `x-required`, so `docker compose up` names the missing one and refuses to start |
| Restart and health | `unless-stopped` for every service without a policy. The web asks `/readyz` after a 180 second start period, a MariaDB runs `SELECT 1` |

### `deploy/.env.example`

Four layers merged, a later one winning. Each feature's env file (`.env.prod.example`, otherwise `.env.example`), each feature's `[tool.splent.config]`, the product's `[tool.splent.config]`, and the product's `docker/.env.prod.example` (otherwise `docker/.env.example`).

`SPLENT_ENV` is `prod`, `__PRODUCT__` is resolved and feature ports get the product's offset, as in [`product:env --merge`](/cli/product/env). The database names are filled in. Every other secret is empty under `# required`, and the [optional settings](/foundations/sources-of-truth/env-files#optional-settings-in-deployenv) come last, commented out.

```
# required: docker compose up refuses to start until this is set. A long random string will do: openssl rand -hex 32
SECRET_KEY=
```

### `[tool.splent.runtime]` in `pyproject.toml`
{: #toolsplentruntime-in-pyprojecttoml }

```toml
[tool.splent.runtime]
splent_framework = "1.26.0"
splent_cli = "1.44.0"
gunicorn = ">=23,<24"
```

A bare version means exactly that version, anything else is a pip specifier. [`product:create`](/cli/product/create) writes the table, and every build sets `splent_framework` and `splent_cli` to the workspace's framework and the running CLI.

### `docker/requirements.lock`
{: #dockerrequirementslock }

Read back from the built image with `pip freeze`, and used by the Dockerfile as a constraint, so a clone of a commit installs exactly what that commit's image had. Every image build resolves afresh and rewrites it.

### `docker/requirements.overrides`
{: #dockerrequirementsoverrides }

The `[tool.uv] override-dependencies` of your product and of every feature it declares, one per package. Your product's own entry for a package wins. Two features that override one package differently stop the build, which names both, until your product overrides that package itself. The image installs the lock and the features with them, and the build removes the file when nothing overrides anything. See [Overriding a dependency's pin](/foundations/sources-of-truth/pyproject#feature-overrides).

### `docker/frontend.lock.json`
{: #dockerfrontendlockjson }

For each feature with `frontend/`, its release, its entries, the sha256 of its bundle's manifest, what it bundles with the licences, and who provides each peer, as [phase 7 of `product:validate`](/cli/product/validate#phase-7-frontend) reads them. The image checks the installed bundles against it, and [`product:frontend-audit`](/cli/product/frontend-audit) audits it.

### `splent.contracts.json`
{: #splentcontractsjson }

Features installed with pip carry no `pyproject.toml`, so their refinement contracts and their [`[tool.splent.config_schema]`](/foundations/feature-settings#typed-parameters) come here, with every default but a secret's filled in. So do their [`[tool.splent.schedule]`](/framework/schedule) tables, the jobs the image's scheduler runs. The image reads it to load the features, check the parameters and schedule the jobs.

### The SPL model in the image
{: #the-spl-model-in-the-image }

The framework orders features and their migrations by the UVL model, so the image ships the model the product pins. When your working copy differs from the published model, the image ships the published one and a warning asks you to publish and pin yours. When the published model cannot be fetched, it ships the working copy and asks you to run `splent spl:fetch <spl>`. With no model at all, features load in `pyproject.toml` order.

### Docker image
{: #docker-image }

```
docker build -t <product>:<version> -t <product>:latest -f <product>/docker/Dockerfile.<product>.prod <product>
```

The context is the product's repository alone, so a clone builds the same image. The Dockerfile installs the runtime pins and every feature from PyPI, or from its git tag, under the lock. It builds the product's own frontend with `npm ci` when `package.json` has a `build` script, and runs [`feature:compile --verify`](/cli/feature/compile#verify) on the bundles the features bring.

Each part goes in its own layer, slowest to change first, and a build only redoes the layers whose inputs changed.

| What you changed | What the build redoes |
|------------------|-----------------------|
| The product's code, or its version | The product, its frontend and the bundle check |
| A feature pin | The features and the product |
| A runtime pin | The framework, the CLI, the features and the product |
| `docker/requirements.lock` or `docker/requirements.overrides` | Everything |

uv installs the third-party packages and the features, and pip the runtime pins. Both keep what they download and compile in a BuildKit cache, so even a layer that is redone reinstalls only what changed. A server that updates the image downloads only the layers that changed.

The app runs as the user `splent` (uid 10001), with `mariadb-client` for `db:dump`, `db:restore` and `db:console`, and without Node.js or compilers. No `.env` file but the `*.example` templates reaches the image.

---

## Requirements

- A selected product (`SPLENT_APP`) with a `docker/` directory.
- Every prod feature pinned and resolved.
- To build the image, Docker, and PyPI serving the versions `[tool.splent.runtime]` pins.

---

## See also

- [`product:deploy`](/cli/product/deploy) runs the bundle on this machine.
- [`product:release`](/cli/product/release) publishes a version, image included.
- [`product:validate`](/cli/product/validate) runs every check in detail.
