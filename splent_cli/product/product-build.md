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

Prepares a product for production. It checks the product, writes the deploy bundle `deploy/` and the pins the production image is built from, and builds that image. Everything it writes is committed with the product, so a clone of the repository deploys with `docker compose` alone and builds the same image.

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

{: .note }
> [Build, deploy and release](/foundations/build-deploy-release) tells this command apart from `product:deploy` and `product:release`.

---

## Example

```bash
splent product:build
```

```
🏗️  Building deployment artifacts for product: my_first_app

  validate UVL configuration is satisfiable
  contract no conflicts detected
  features  all 7 feature(s) versioned and on PyPI
📦 Generating deploy/.env.example...
✅ Created: /workspace/my_first_app/deploy/.env.example

🐳 Generating deploy/docker-compose.yml...
✅ Created: /workspace/my_first_app/deploy/docker-compose.yml
✅ Created: /workspace/my_first_app/splent.contracts.json

🐳 Building Docker image: my_first_app:0.0.1...
...
✅ Image built: my_first_app:0.0.1

🎯 product:build completed successfully.
```

The image build takes several minutes the first time. Commit what changed in the product afterwards.

## Options

| Option | Description |
|--------|-------------|
| `--no-image` | Write every file but do not build the image. |

---

## What it does

1. **Checks** that the pinned releases are on disk and that the product is fit for production (see [Checks](#pre-flight-checks)). Nothing is written when a check fails.
2. **Writes** the files in the table below, from the releases the product pins.
3. **Builds** the image `<product>:<version>`, also tagged `<product>:latest`, on the local Docker daemon (see [Docker image](#docker-image)).

### What it writes
{: #what-it-writes }

| Path | What it is |
|------|------------|
| `deploy/docker-compose.yml` | Every service of the product and its features, in one Compose project that runs with Docker alone |
| `deploy/.env.example` | Every production setting. Secrets are empty and marked `# required` |
| `deploy/features/<service>/` | The Dockerfiles and files of the features' own services |
| `deploy/docker-compose.build.yml` | An override that builds the web image instead of pulling it. Only when releases publish an image |
| `deploy/README.md` | How to run and upgrade the bundle, for whoever runs the server |
| `pyproject.toml` `[tool.splent.runtime]` | The framework, the CLI and gunicorn the image installs |
| `docker/requirements.lock` | Every third-party package the image installs, at an exact version |
| `docker/frontend.lock.json` | The bundle of every feature with `frontend/`, which the image checks the installed ones against |
| `splent.contracts.json` | The refinement metadata of every feature, which the image reads |
| `docker/spl/<spl>/` | The UVL model the product pins, so features load in the model's order |

The real settings of a deployment, `deploy/.env`, are written by [`product:deploy`](/cli/product/deploy) and never committed. [`product:release`](/cli/product/release) writes the same files as this command for the version it releases, and commits them.

### After a pin changes
{: #after-a-pin-changes }

These files come from the releases the product pins, and its CI fails when the committed ones are not the ones those releases give. Since CLI 1.45 the commands that change the selection or the pins write them again themselves: [`feature:attach`](/cli/feature/attach), and so `feature:release --attach`, [`feature:upgrade`](/cli/feature/upgrade), `feature:pin`, `feature:add`, `feature:remove`, `feature:install` and [`product:resolve`](/cli/product/resolve), which a pin edited by hand needs anyway. Once such a command succeeds, when the product keeps a bundle (`deploy/docker-compose.yml`) and the releases `splent.contracts.json` was written from are not the ones `pyproject.toml` pins for production, it writes `deploy/`, `splent.contracts.json`, `docker/spl/` and `docker/frontend.lock.json` as `product:build --no-image` does and says which changed. `pyproject.toml` is left alone, `[tool.splent.runtime]` included, and PyPI is not asked about the runtime pins.

```
  Updated deploy, splent.contracts.json for the pins, as product:build --no-image writes them. Commit them with the pins.
```

A pin that is not resolved yet waits for `product:resolve`, and a production feature without a version for a release; one line says which. `splent product:build --no-image` writes them by hand, with nothing else to set: the bundle names the forge the same way on every machine (see [`deploy/docker-compose.yml`](#deploydocker-composeyml)).

### Checks
{: #pre-flight-checks }

| Check | Fails when |
|-------|------------|
| Pinned releases | A pinned feature of the prod selection is not in `.splent_cache` or not linked in `<product>/features/` |
| pyproject | A feature appears twice across `features`, `features_dev` and `features_prod`, or `spl` names a model that is not available |
| Satisfiability | The prod selection (`features` plus `features_prod`) does not satisfy the UVL model |
| Contracts and refiners | Two features collide on a route or blueprint, or two refiners of the prod selection collide |
| Parameters | A value of the product's `[tool.splent.config]` that a feature's schema refuses, or a required key left unset ([phase 6](/cli/product/validate#phase-6-parameters)) |
| Frontend | A peer the shell does not provide at a version in range, a singleton two bundles ship, or a release whose bundle is not the one it built ([phase 7](/cli/product/validate#phase-7-frontend)) |
| Feature readiness | A prod feature has no version, or its version is neither on PyPI nor tagged on the forge |

A feature that is only tagged on the forge passes with a warning, and the image installs it from its tag. The first failed check stops the build.

```
  The build reads the releases pyproject.toml pins, and these are not resolved in this workspace.
    splent_feature_reports@v0.2.1  not in .splent_cache
  Run splent product:resolve and build again.
```

The pinned releases check is the first of these. Its fix is always [`product:resolve`](/cli/product/resolve).

---

## The deploy bundle

### `deploy/docker-compose.yml`
{: #deploydocker-composeyml }

The product's `docker-compose.prod.yml` (or `docker-compose.yml`) merged with every feature's. A feature service replaces a product service of the same name, with a warning. Then the build makes the file run with Docker alone.

- **Its own project and network.** `name: <product>_deploy`, and no external network, so the services meet on `<product>_deploy_default`, which Compose creates.
- **One env file.** Every service reads `deploy/.env`.
- **Ports as settings.** The web port becomes `${SPLENT_WEB_PORT:-<port>}` and the database port `${SPLENT_DB_PORT:-<port>}`, bound to loopback unless `SPLENT_DB_BIND_HOST` says otherwise.
- **Web image.** When the product's releases publish an image, the web service runs `${SPLENT_IMAGE:-<registry>/<org>/<product>:stable}`. Otherwise it builds the image from the repository (`build:` with `..` as context). See [Running a published image](/cli/product/deploy#running-a-published-image).
- **The forge of the build.** The build names the forge it installs a feature PyPI does not serve from: `SPLENT_FORGE_HOST` always, `git.splent.io` when the workspace leaves it empty, and `SPLENT_FORGE_SSH_HOST`, `SPLENT_FORGE_SSH_PORT` and `SPLENT_FORGE_API` only where they differ from what the host implies. Up to CLI 1.44 they were copied from the variables the environment set, so a workspace on the default forge wrote none, the product's CI, which sets the host, wrote it, and its check that the bundle is current failed until someone built with `SPLENT_FORGE_HOST=git.splent.io` by hand.
- **Required settings.** Each `# required` key is listed under `x-required`, so `docker compose up` refuses to start until it is set, and says which one is missing.
- **Restart and health.** Every service without a restart policy gets `unless-stopped`. The web service gets a healthcheck, after a 180 second start period: the framework's `/readyz` on port 5000 answers 200, which it does when the database and the services the product declares answer (an app on a framework before 1.21, without `/readyz`, passes with any answer below 500 at `/`). A web healthcheck an older CLI wrote, which asked `/`, is replaced by this one; one the product wrote itself is kept. A MariaDB service gets `SELECT 1`.

```yaml
name: my_first_app_deploy
x-required:
  SECRET_KEY: ${SECRET_KEY:?SECRET_KEY is required, set it in .env}
  MARIADB_PASSWORD: ${MARIADB_PASSWORD:?MARIADB_PASSWORD is required, set it in .env}
services:
  my_first_app_web_deploy:
    image: ${SPLENT_IMAGE:-git.splent.io/my-org/my_first_app:stable}
    env_file:
    - .env
    ports:
    - ${SPLENT_WEB_BIND_HOST:-0.0.0.0}:${SPLENT_WEB_PORT:-5591}:5000
    # ...
  my_first_app_db_deploy:
    image: mariadb:11.4
    ports:
    - ${SPLENT_DB_BIND_HOST:-127.0.0.1}:${SPLENT_DB_PORT:-33651}:3306
    # ...
```

### `deploy/.env.example`

Every setting, merged in four layers, the later winning over the earlier.

1. Each feature's env file (`.env.prod.example`, otherwise `.env.example`)
2. Each feature's `[tool.splent.config]`
3. The product's `[tool.splent.config]`
4. The product's env file (`docker/.env.prod.example`, otherwise `docker/.env.example`)

`SPLENT_ENV` is forced to `prod`, `__PRODUCT__` placeholders are resolved and feature ports get the product's offset, as [`product:env --merge`](/cli/product/env) does. The database names are filled in. Every other secret is left empty under a `# required` comment, because a value committed in an example is no secret.

```
# required: docker compose up refuses to start until this is set. A long random string will do: openssl rand -hex 32
SECRET_KEY=
```

Optional settings the file does not set (proxies, gunicorn workers, cookie security, the image, the ports, the upload size) are appended commented out, each with its explanation. See [Environment files](/foundations/sources-of-truth/env-files#optional-settings-in-deployenv).

### `deploy/features/`
{: #feature-services-deployfeatures }

Rebuilt from scratch on every build, from each feature's `docker/` directory. The Dockerfile and supporting files of each feature service are copied to `deploy/features/<service>/`, its `build:` context points there, and its bind mounts are rewritten to `${SPLENT_HOST_DEPLOY_DIR:-.}/features/<service>/<path>`, so the bundle never holds a path of the machine that built it. Files added here by hand disappear on the next build. They belong in the feature's own `docker/` directory.

### `deploy/docker-compose.build.yml` and `deploy/README.md`

When the web service pulls a published image, `docker-compose.build.yml` points it back at the repository, for a host that would rather build.

```bash
docker compose -f docker-compose.yml -f docker-compose.build.yml up -d --build
```

`README.md` tells whoever runs the server which settings are required and how to start and upgrade.

---

## The image

### `[tool.splent.runtime]` in `pyproject.toml`
{: #toolsplentruntime-in-pyprojecttoml }

What the image installs besides the features.

```toml
[tool.splent.runtime]
splent_framework = "1.26.0"
splent_cli = "1.44.0"
gunicorn = ">=23,<24"
```

A bare version means exactly that version, anything else is a pip specifier. [`product:create`](/cli/product/create) writes the table. Every build sets `splent_framework` to the workspace's framework and `splent_cli` to the running CLI, and leaves every other entry alone.

```
✅ Pinned splent_framework 1.26.0, splent_cli 1.44.0, gunicorn >=23,<24 in pyproject.toml [tool.splent.runtime]
```

### `docker/requirements.lock`
{: #dockerrequirementslock }

Every third-party package the image installs, read back from the image with `pip freeze`. The Dockerfile applies it as a constraint, so a clone of a commit installs exactly what that commit's image had. Each image build resolves afresh and rewrites it, and so does [`product:release`](/cli/product/release) before its commit. SPLENT's own packages are not in it, since they are pinned in `pyproject.toml`.

### `docker/frontend.lock.json`
{: #dockerfrontendlockjson }

What the bundles of the product's features are and ship, read as [phase 7 of `product:validate`](/cli/product/validate#phase-7-frontend) reads them, for the features the image installs. For each feature with `frontend/`: the release, the name PyPI knows it by, its entries, the sha256 of the `assets/meta/manifest.json` its bundle carries, each package the bundle ships with its version and licence, and each peer with the provider that satisfies it and at which version. Then the shell, what it provides and where that was read, and the features still built in legacy mode. It is written the same way every time, so the product's CI can compare it.

```json
{
  "schema": 1,
  "product": "my_first_app",
  "shell": { "source": "src/my_first_app/static/js/app.js", "provides": { "bootstrap": { "kind": "lib", "global": "bootstrap", "version": "5.2.0" } } },
  "features": {
    "splent_feature_charts": {
      "namespace": "splent_io",
      "distribution": "splent_feature_charts",
      "version": "0.6.0",
      "entries": ["charts"],
      "manifest_sha256": "2b0c5cb8…",
      "bundled": { "chart.js": "4.5.1 MIT", "webpack": "5.112.2 MIT" },
      "peers": { "bootstrap": { "range": "^5.2.0", "provider": "my_first_app", "version": "5.2.0" } },
      "shell": {},
      "consumes": {}
    }
  },
  "legacy": ["splent_feature_landing"]
}
```

The image checks every bundle pip installed against it (see [Docker image](#docker-image)), and the product's CI audits what they ship from it with [`product:frontend:audit`](/cli/product/frontend-audit). [`product:release`](/cli/product/release) commits it with the other artifacts.

### `splent.contracts.json`

Features installed with pip carry no `pyproject.toml`, so the build copies each feature's refinement and extensibility contract into this file for the framework in the image to read.

It copies each feature's [`[tool.splent.config_schema]`](/foundations/feature-settings#typed-parameters) too, as `config_schema`, with every default filled in from `[tool.splent.config]`, except a secret's. The image resolves and checks the parameters from it.

### The SPL model in the image
{: #the-spl-model-in-the-image }

The framework orders features, and their migrations, by the UVL model. The build stages the model the product pins in `docker/spl/<spl>/`, and the Dockerfile puts it where the framework looks.

| Situation | What the image ships |
|-----------|----------------------|
| The working copy matches the published model | that model |
| The working copy differs from it | the published model, with a warning to publish and pin the new one |
| The published model cannot be fetched | the working copy, with a warning to run `splent spl:fetch <spl>` |
| The pin has no DOI | the working copy |
| No model anywhere | nothing, with a warning that features load in `pyproject.toml` order |

### Docker image
{: #docker-image }

```
docker build -t <product>:<version> -t <product>:latest -f <product>/docker/Dockerfile.<product>.prod <product>
```

The build context is the product's repository alone, so a clone builds the same image, and so do [`product:release`](/cli/product/release) and a host that builds from the bundle. The Dockerfile

- installs the runtime pins, the product and every feature (from PyPI at its pinned version, or from its git tag), all constrained by the lock,
- builds the product's own frontend only when its `package.json` has a `build` script, with `npm ci` from its committed lock, with the Node and npm of the SPLENT toolchain, the official image pinned by digest. No feature is compiled there: each brings its bundle in its wheel,
- runs [`feature:compile --verify`](/cli/feature/compile#verify), which checks every bundle pip installed against `docker/frontend.lock.json`: the manifest it names, of the version it names, matching the files of `assets/dist`. One that does not stops the build, and one installed without its bundle is named with the way pip installed it,
- copies only the installed packages and the product into a slim runtime stage, without Node.js or compilers,
- runs the app as the user `splent` (uid 10001). The container starts as root only to hand its named volumes to that user,
- includes `mariadb-client`, so `db:dump`, `db:restore` and `db:console` work in production.

`docker/Dockerfile.<product>.prod.dockerignore` keeps every `.env` file (except the `*.example` templates), the deploy bundle, the development links in `features/`, caches, logs and runtime data out of the image. The forge settings (`SPLENT_FORGE_HOST` and the like) are passed as build args when set, never the token.

---

## Special cases

- **PyPI does not serve a runtime pin.** The build warns and the image build then fails at that install. Release the framework or the CLI first. [`product:release`](/cli/product/release#deployable-guard) refuses outright.
  ```
    PyPI does not serve splent_framework==1.18.3, so the image cannot install it. Release it first.
  ```
- **`.gitignore` leaves out a file a clone needs.** The build warns, and `product:release` refuses. Remove the rules that match.
  ```
    .gitignore leaves out what a clean clone needs to deploy and build the image: splent.contracts.json, docker/spl.
  ```
- **No production Dockerfile.** The build writes every file, skips the image and says to run `splent product:sync-template`.
- **A feature job that runs once.** It must say `restart: "no"`, quoted, or it gets `unless-stopped` and runs again after every exit. See [Features that run a server](/foundations/feature-docker-services#restart-and-health-in-production).
- **`--skip-preflight`.** A hidden flag that skips the checks. [`product:derive --prod`](/cli/product/derive) uses it because it has just run them, and runs `product:resolve` first.

## Requirements

- A selected product (`SPLENT_APP`) with a `docker/` directory.
- Every prod feature pinned and resolved.
- To build the image, Docker, and PyPI serving the framework and CLI versions `[tool.splent.runtime]` pins.
