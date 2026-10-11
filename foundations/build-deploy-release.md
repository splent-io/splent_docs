---
layout: default
title: Build, deploy and release
parent: Foundations
permalink: /foundations/build-deploy-release
nav_order: 6
---

# Build, deploy and release
{: .no_toc }

A product reaches production through three commands that do three different jobs. `product:build` compiles the product into a deploy bundle and a production image, `product:deploy` runs that bundle on the machine you are on, and `product:release` publishes a version of the product to the outside world, bundle included. Two of them form a chain. The third stands on its own. And a host that only runs the product needs none of them, since a clone of the product's repository deploys with `docker compose` alone.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Three verbs

<figure class="splent-figure">
<svg viewBox="0 0 760 260" role="img" aria-labelledby="bdr-fig1-title">
  <title id="bdr-fig1-title">Build compiles, deploy runs, release publishes</title>
  <defs>
    <marker id="bdr-arrow-1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="24" width="200" height="150" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="120" y="56" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">product:build</text>
  <text x="120" y="96" text-anchor="middle" font-size="28" font-weight="700" fill="var(--fg-strong)">Compile</text>
  <text x="120" y="128" text-anchor="middle" font-size="13" fill="var(--fg-muted)">Writes the deploy bundle,</text>
  <text x="120" y="148" text-anchor="middle" font-size="13" fill="var(--fg-muted)">builds the production image.</text>

  <line x1="224" y1="99" x2="254" y2="99" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#bdr-arrow-1)"/>

  <rect x="260" y="24" width="200" height="150" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="360" y="56" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">product:deploy</text>
  <text x="360" y="96" text-anchor="middle" font-size="28" font-weight="700" fill="var(--fg-strong)">Run</text>
  <text x="360" y="128" text-anchor="middle" font-size="13" fill="var(--fg-muted)">Starts the containers from</text>
  <text x="360" y="148" text-anchor="middle" font-size="13" fill="var(--fg-muted)">what build produced.</text>

  <line x1="490" y1="16" x2="490" y2="244" stroke="var(--fg-muted)" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="3 6"/>

  <rect x="520" y="24" width="220" height="150" rx="12" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="630" y="56" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">product:release</text>
  <text x="630" y="96" text-anchor="middle" font-size="28" font-weight="700" fill="var(--fg-strong)">Publish</text>
  <text x="630" y="124" text-anchor="middle" font-size="13" fill="var(--fg-muted)">Bumps the version, tags it,</text>
  <text x="630" y="142" text-anchor="middle" font-size="13" fill="var(--fg-muted)">pushes to the forge, PyPI</text>
  <text x="630" y="160" text-anchor="middle" font-size="13" fill="var(--fg-muted)">and the image registries.</text>

  <path d="M 20 196 v 8 H 460 v -8" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <text x="240" y="230" text-anchor="middle" font-size="13" fill="var(--fg)">Nothing leaves this machine</text>
  <path d="M 520 196 v 8 H 740 v -8" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <text x="630" y="230" text-anchor="middle" font-size="13" fill="var(--fg)">The only one that publishes</text>
</svg>
<figcaption>Build and deploy stay on the machine that runs them. Release is the one that sends things out.</figcaption>
</figure>

**Build** reads the product and every feature it declares, merges their production environment and Compose definitions into the deploy bundle, `deploy/`, pins what the production image installs, and builds that image on the local Docker daemon. **Deploy** runs the bundle, fills in the secrets, and starts the production containers, on the same machine. **Release** bumps the version, writes the bundle for that version into the release commit, tags it, and pushes the product to the forge, to PyPI and to the image registries the product lists. It does not start anything. Build and then deploy is how a product goes live from a workspace. Release is how a version of the product gets a name that other machines and other people can refer to, and a clone of that version is all a host needs to run it (see [Deploying from a clone](#deploying-from-a-clone)).

---

## Side by side

| | `product:build` | `product:deploy` | `product:release` |
|---|---|---|---|
| In one word | Compile | Run | Publish |
| Reads | The product's `pyproject.toml`, its `docker/` directory and the `docker/` directory of every declared feature, at the releases the product pins | The bundle in `deploy/`, written by build, and the registry image it runs, when there is one | The product's git repository and `pyproject.toml`, and what build reads |
| Writes | The bundle `deploy/`, the runtime pins in `pyproject.toml`, `docker/requirements.lock`, `splent.contracts.json`, `docker/spl/`, and the image `<product>:<version>` on the local daemon | `deploy/.env`, then the containers of the `<product>_deploy` Compose project | A release commit with the version bump and the bundle and pins for that version, and a git tag |
| Sends outside the machine | Nothing | Nothing | The commit, the tag and a release page to the forge, the package to PyPI, the image to the image registries (the forge's container registry by default) |
| Needs | Every production feature pinned to a version that is on PyPI or tagged on the forge | A previous build, and the required values the first time | Every feature pinned and resolved, a product that validates, a framework and a CLI that PyPI serves, lint and tests passing, credentials for the three channels |
| Undo | Run it again | `product:deploy --down` | None. A PyPI version is permanent |
| Typical place | Your workspace | Your workspace, to rehearse, or a host with the CLI | Your workspace |

---

## The chain, build then deploy

<figure class="splent-figure">
<svg viewBox="0 0 760 470" role="img" aria-labelledby="bdr-fig2-title">
  <title id="bdr-fig2-title">What build reads and writes, and what deploy runs</title>
  <defs>
    <marker id="bdr-arrow-2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">BUILD READS</text>

  <rect x="20" y="36" width="230" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="58" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">&lt;product&gt;/pyproject.toml</text>
  <text x="36" y="78" font-size="11" fill="var(--fg-muted)">which features, at which versions</text>

  <rect x="265" y="36" width="230" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="281" y="58" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">&lt;product&gt;/docker/</text>
  <text x="281" y="78" font-size="11" fill="var(--fg-muted)">env, Compose and the prod Dockerfile</text>

  <rect x="510" y="36" width="230" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="526" y="58" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">&lt;feature&gt;/docker/</text>
  <text x="526" y="78" font-size="11" fill="var(--fg-muted)">env and Compose defaults, per feature</text>

  <path d="M 135 92 v 16 H 625 v -16 M 380 92 v 16" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <line x1="380" y1="108" x2="380" y2="178" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#bdr-arrow-2)"/>
  <rect x="300" y="128" width="160" height="30" rx="15" fill="var(--brand)"/>
  <text x="380" y="148" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="#ffffff">product:build</text>

  <text x="20" y="204" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">BUILD WRITES</text>

  <rect x="20" y="214" width="230" height="56" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="236" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">deploy/.env.example</text>
  <text x="36" y="256" font-size="11" fill="var(--fg-muted)">production env, secrets left empty</text>

  <rect x="265" y="214" width="230" height="56" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="281" y="236" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">deploy/docker-compose.yml</text>
  <text x="281" y="256" font-size="11" fill="var(--fg-muted)">every service, one self-contained stack</text>

  <rect x="510" y="214" width="230" height="56" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="526" y="236" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">image &lt;product&gt;:latest</text>
  <text x="526" y="256" font-size="11" fill="var(--fg-muted)">on this machine's Docker daemon</text>

  <path d="M 135 270 v 16 H 625 v -16 M 380 270 v 16" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <line x1="380" y1="286" x2="380" y2="356" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#bdr-arrow-2)"/>
  <rect x="300" y="306" width="160" height="30" rx="15" fill="var(--brand)"/>
  <text x="380" y="326" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="#ffffff">product:deploy</text>

  <text x="20" y="382" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">DEPLOY RUNS</text>

  <rect x="20" y="392" width="720" height="66" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="414" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">&lt;product&gt;_deploy</text>
  <text x="170" y="414" font-size="11" fill="var(--fg-muted)">Compose project, env from deploy/.env, your secrets kept across deploys</text>
  <rect x="36" y="426" width="250" height="22" rx="11" fill="var(--brand-soft)"/>
  <text x="161" y="441" text-anchor="middle" font-size="11" fill="var(--fg)">web, published or built image</text>
  <rect x="296" y="426" width="60" height="22" rx="11" fill="var(--brand-soft)"/>
  <text x="326" y="441" text-anchor="middle" font-size="11" fill="var(--fg)">db</text>
  <rect x="366" y="426" width="150" height="22" rx="11" fill="var(--brand-soft)"/>
  <text x="441" y="441" text-anchor="middle" font-size="11" fill="var(--fg)">feature services</text>
</svg>
<figcaption>Deploy consumes what build produced. The web container runs the image a release published when there is one, or the one build made from the repository, and <code>SPLENT_IMAGE</code> in <code>deploy/.env</code> names another.</figcaption>
</figure>

### product:build, compile

`product:build` turns the product and its features into something Docker can run without the workspace. It runs the pre-flight checks first (the feature selection is satisfiable, the contracts do not collide, every production feature is pinned and reachable) and then does four things.

1. Merges the production environment. Each feature's `.env.prod.example` and declared configuration, then the product's choices for those features, then the product's own `.env.prod.example`, into `deploy/.env.example`. The database names are filled in, every other secret is left empty and marked `# required`, and the optional operator settings (proxies, gunicorn workers, cookie security, the image to run, the host ports, upload size) are appended commented out with their explanation.
2. Merges the Compose definitions. The product's `docker-compose.prod.yml` and every feature's, with the feature Dockerfiles and files copied into `deploy/features/`, into `deploy/docker-compose.yml`. Every service that does not say otherwise gets `restart: unless-stopped`, and the web and database services get a healthcheck, so the deployment comes back by itself after a reboot or a crash. Then it makes the file run with Docker alone. It names its project `<product>_deploy`, drops the external network every development compose file joins so the services meet on the project's own network, reads every setting from `deploy/.env`, refuses to start while a required one is empty, and runs the image the product's releases publish, or builds it from the repository when no release publishes one. `deploy/README.md` tells whoever runs the server how to start it.
3. Pins what the image installs and reads. `[tool.splent.runtime]` in `pyproject.toml` names the framework and the CLI at the versions the workspace develops against, and gunicorn, next to the features `[tool.splent]` already pins. `docker/requirements.lock` holds every third-party package at the version the last image build installed. `splent.contracts.json` holds the features' refinement metadata, and `docker/spl/` the published UVL model the product pins, so the features load in the order its constraints give.
4. Builds the production image from `docker/Dockerfile.<product>.prod`, with the product's own repository as its only build context, and tags it `<product>:<version>` and `<product>:latest`. The version is the one in `pyproject.toml`. The image installs the framework and the CLI from PyPI at the versions `[tool.splent.runtime]` pins, and every feature from PyPI at its pinned version, or from its git tag when PyPI does not serve it. Nothing comes from your working copies or from a framework checkout. The image carries no environment file. `docker/Dockerfile.<product>.prod.dockerignore` keeps every `.env` and `.env.*` file except the `*.example` templates out of the build context, along with the deploy bundle, the development links in `features/`, logs and `.bak` copies, and the builder stage deletes any `docker/.env*` file that a builder without BuildKit still sends, so the running container gets its environment only from `deploy/.env`. `--no-image` skips this step.

Everything but the image is versioned with the product, so a clean clone carries the bundle and builds the same image. The image lives on the Docker daemon of the machine that ran the build. See [`product:build`](/cli/product/build) for every file and the merge rules, and [Env files](/foundations/sources-of-truth/env-files) for where each variable comes from.

### product:deploy, run

`product:deploy` starts the product in production mode on the machine where you run it, from the bundle, exactly as a host would. It refuses to start without `deploy/.env.example` and `deploy/docker-compose.yml`. It creates `deploy/.env` from `deploy/.env.example` the first time, asks for every required value still empty with a sensible suggestion, generates `SECRET_KEY`, and on later deploys merges the new template into the file while keeping what you filled in. It checks that no other container holds the ports, marks the product as deployed with `SPLENT_ENV=prod`, and runs

```
docker compose -p <product>_deploy --project-directory deploy -f deploy/docker-compose.yml --env-file deploy/.env up -d --build
```

The web service in that Compose file names `image: ${SPLENT_IMAGE:-<image>}`. When the product's releases publish an image, `<image>` is its `stable` tag, which deploy pulls first and runs, and the service has no `build:` entry. Otherwise `<image>` is `<product>:<version>` and the service builds it from the repository, which `--build` does. `SPLENT_IMAGE` in `deploy/.env` names another image, and `--image REF` runs one for a single deploy without touching the file (see [Running a published image](/cli/product/deploy#running-a-published-image)). `--build` also reaches the feature services that ship a Dockerfile, such as nginx, whose `build:` entries point at `deploy/features/`. Those are rebuilt on every deploy, which is why a deploy can spend a while building them. When the app answers, deploy prints its URL. `product:deploy --down` stops the same Compose project with the same env file. See [`product:deploy`](/cli/product/deploy) for the sync rules and for what the CLI does while production is deployed.

### Putting a change into production

To put a change into production, a new pinned feature version, a new environment variable, a change in the product itself, run build again and then deploy again. Build rewrites the bundle and the image. Deploy merges the new template into `deploy/.env`, keeping your secrets and every value you changed, and restarts the containers on the new image. [`product:derive --prod`](/cli/product/derive) runs the two in one command, and passes `--image <product>:latest` to the deploy, so it rehearses the image the build just made even when the bundle names a published one.

Commit what the build changed in the bundle and the pins. A host that deploys from a clone runs what the repository says, and [`product:release`](/cli/product/release) commits them for every version it releases.

---

## Deploying from a clone

<figure class="splent-figure">
<svg viewBox="0 0 760 300" role="img" aria-labelledby="bdr-fig4-title">
  <title id="bdr-fig4-title">A clone of the product runs with docker compose alone</title>
  <defs>
    <marker id="bdr-arrow-4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">A CLONE OF THE PRODUCT</text>
  <rect x="20" y="36" width="330" height="244" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="60" font-size="11" fill="var(--fg-muted)">deploy/, the bundle a host runs</text>
  <text x="36" y="82" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">docker-compose.yml</text>
  <text x="36" y="102" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">.env.example  →  .env</text>
  <text x="36" y="122" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">features/&lt;service&gt;/</text>
  <text x="36" y="142" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">README.md</text>
  <text x="36" y="176" font-size="11" fill="var(--fg-muted)">what the image is built from</text>
  <text x="36" y="198" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">docker/Dockerfile.&lt;product&gt;.prod</text>
  <text x="36" y="218" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">pyproject.toml</text>
  <text x="36" y="238" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent.contracts.json</text>
  <text x="36" y="258" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">docker/spl/&lt;spl&gt;/</text>

  <rect x="366" y="36" width="174" height="60" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="453" y="60" text-anchor="middle" font-size="12" font-weight="600" fill="var(--fg-strong)">Image registry</text>
  <text x="453" y="80" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">&lt;product&gt;:stable</text>

  <line x1="354" y1="158" x2="368" y2="158" stroke="var(--fg-muted)" stroke-width="2"/>
  <rect x="368" y="143" width="170" height="30" rx="15" fill="var(--brand)"/>
  <text x="453" y="163" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="#ffffff">docker compose up -d</text>
  <line x1="540" y1="158" x2="556" y2="158" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#bdr-arrow-4)"/>
  <path d="M 544 66 H 550 V 106 H 556" fill="none" stroke="var(--fg-muted)" stroke-width="1.5" stroke-dasharray="4 4" marker-end="url(#bdr-arrow-4)"/>
  <text x="453" y="210" text-anchor="middle" font-size="11" fill="var(--fg-muted)">refuses to start while a</text>
  <text x="453" y="226" text-anchor="middle" font-size="11" fill="var(--fg-muted)">required value is empty</text>

  <text x="560" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">THE HOST RUNS</text>
  <rect x="560" y="36" width="180" height="244" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="576" y="60" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">&lt;product&gt;_deploy</text>
  <text x="576" y="78" font-size="11" fill="var(--fg-muted)">Compose project</text>
  <rect x="576" y="94" width="148" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="650" y="110" text-anchor="middle" font-size="11" fill="var(--fg)">web, pulled or built</text>
  <rect x="576" y="126" width="148" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="650" y="142" text-anchor="middle" font-size="11" fill="var(--fg)">db</text>
  <rect x="576" y="158" width="148" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="650" y="174" text-anchor="middle" font-size="11" fill="var(--fg)">feature services</text>
  <text x="576" y="212" font-size="11" fill="var(--fg-muted)">on its own network</text>
  <text x="576" y="230" font-size="11" fill="var(--fg-muted)">settings from deploy/.env</text>
  <text x="576" y="248" font-size="11" fill="var(--fg-muted)">data on named volumes</text>
</svg>
<figcaption>A host needs Docker and a clone of the product, nothing else. The compose file names its project, owns its network, and pulls the image a release published, or builds it from the repository when no release publishes one.</figcaption>
</figure>

Build writes the bundle into the product's repository, so it travels with it. A machine that only runs the product needs Docker with the Compose plugin, and neither a SPLENT workspace, nor the CLI, nor a framework checkout, nor a network created beforehand.

```bash
git clone <the product's repository> && cd <product>/deploy
cp .env.example .env      # then fill in the required values
docker compose up -d
```

`.env.example` lists every production setting with a working default, except the secrets, and ends with the optional settings commented out and explained. Those (`SECRET_KEY`, the database passwords, a feature's own secret) are empty and marked `# required`, and `docker compose up` starts nothing until each one is set in `.env`, naming the one that is missing. Choose the database passwords before the first start, because MariaDB keeps the ones it starts with. `.env` stays on the host, since the product's `.gitignore` keeps every real env file out of git.

What the compose file runs depends on whether the product's releases publish an image.

| | The product's releases publish an image | They do not |
|---|---|---|
| The web service runs | The `stable` image of the product's registry, `<forge host>/<org>/<product>:stable` by default | `<product>:<version>` |
| The image is built | By the release, and the host pulls it | On the host, on the first `up`, installing the framework, the CLI and every feature from PyPI at the versions the repository pins |
| To build instead of pulling | `docker compose -f docker-compose.yml -f docker-compose.build.yml up -d --build` | Already the case |
| To upgrade | `git pull`, `docker compose pull`, `docker compose up -d` | `git pull`, `docker compose up -d --build` |

`docker compose` reads the settings from `.env` alone, so a setting a new version adds to `.env.example` reaches the containers once you copy it into `.env`, and a new required one stops `docker compose up` until you do. `SPLENT_IMAGE` in `.env` names another image in either case. The database and the uploaded files live on named volumes, so they survive an upgrade, and the app applies its migrations when it starts. The project is `<product>_deploy` whichever directory Compose runs from, its services meet on `<product>_deploy_default`, the network Compose creates for it, and the database port is published on loopback unless `SPLENT_DB_BIND_HOST` says otherwise. The host ports are settings too, `SPLENT_WEB_PORT` and `SPLENT_DB_PORT`.

[`product:release`](/cli/product/release) writes the bundle and the pins for the version it releases, commits them with it, and builds the image it pushes from that commit, so the image a registry serves and the image a clone of the tag builds come from the same files. The bundle names the `stable` tag rather than the version, so a host follows the channel, which only a release moves. To hold a host on one version, set `SPLENT_IMAGE` to `<image>:<version>` in `.env`. The [autodeploy](/foundations/continuous-delivery#automatic-deployment) feature keeps a host on the channel by itself.

`product:deploy` is this same `docker compose up` run from a workspace, plus the conveniences of the CLI. It creates and merges `deploy/.env`, fills in the secrets, checks the ports and waits for the app to answer. Use it where the workspace is. On a host without one, the three commands above are the whole deploy. The bundle is generated, so a change belongs in the product, followed by a new `splent product:build`.

---

## Release stands apart

<figure class="splent-figure">
<svg viewBox="0 0 760 300" role="img" aria-labelledby="bdr-fig3-title">
  <title id="bdr-fig3-title">Release publishes a version to three channels, in order</title>
  <defs>
    <marker id="bdr-arrow-3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="30" width="240" height="140" rx="12" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="36" y="54" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">YOUR WORKSPACE</text>
  <text x="36" y="84" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">&lt;product&gt;/ git repository</text>
  <text x="36" y="104" font-size="11" fill="var(--fg-muted)">every feature pinned, lint and tests green</text>
  <text x="36" y="132" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">pyproject.toml</text>
  <text x="36" y="152" font-size="11" fill="var(--fg-muted)">version 1.2.2 becomes 1.2.3</text>

  <line x1="264" y1="100" x2="300" y2="100" stroke="var(--fg-muted)" stroke-width="2"/>
  <rect x="300" y="85" width="140" height="30" rx="15" fill="var(--accent)"/>
  <text x="370" y="105" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="#0a0f1a">product:release</text>

  <path d="M 440 100 C 470 100, 470 52, 500 52" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#bdr-arrow-3)"/>
  <path d="M 440 100 L 500 100" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#bdr-arrow-3)"/>
  <path d="M 440 100 C 470 100, 470 148, 500 148" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#bdr-arrow-3)"/>

  <rect x="504" y="30" width="236" height="44" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <circle cx="526" cy="52" r="11" fill="var(--accent)"/>
  <text x="526" y="56" text-anchor="middle" font-size="11" font-weight="700" fill="#0a0f1a">1</text>
  <text x="546" y="48" font-size="12" font-weight="600" fill="var(--fg-strong)">PyPI</text>
  <text x="546" y="66" font-size="11" fill="var(--fg-muted)">&lt;product&gt; 1.2.3, permanent</text>

  <rect x="504" y="78" width="236" height="44" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <circle cx="526" cy="100" r="11" fill="var(--accent)"/>
  <text x="526" y="104" text-anchor="middle" font-size="11" font-weight="700" fill="#0a0f1a">2</text>
  <text x="546" y="96" font-size="12" font-weight="600" fill="var(--fg-strong)">The forge</text>
  <text x="546" y="114" font-size="11" fill="var(--fg-muted)">commit, tag v1.2.3, release page</text>

  <rect x="504" y="126" width="236" height="44" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <circle cx="526" cy="148" r="11" fill="var(--accent)"/>
  <text x="526" y="152" text-anchor="middle" font-size="11" font-weight="700" fill="#0a0f1a">3</text>
  <text x="546" y="144" font-size="12" font-weight="600" fill="var(--fg-strong)">Image registries</text>
  <text x="546" y="162" font-size="11" fill="var(--fg-muted)">&lt;org&gt;/&lt;product&gt;:1.2.3 and :stable</text>

  <rect x="20" y="200" width="720" height="76" rx="12" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.45" stroke-width="1.5" stroke-dasharray="3 6"/>
  <text x="36" y="224" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">BESIDES PUBLISHING</text>
  <text x="36" y="246" font-size="13" fill="var(--fg)">It commits the deploy bundle and the pins for the version, so a clone of the tag runs it.</text>
  <text x="36" y="266" font-size="13" fill="var(--fg)">It starts no container. A host runs a clone of the tag, or follows the stable tag.</text>
</svg>
<figcaption>PyPI goes first because a version there can never be replaced. The image registries go last because the image is the channel most able to diverge.</figcaption>
</figure>

`product:release` gives a version of the product a name and publishes it. It refuses to run while any feature is editable, because the feature set of a release must be reproducible from its pinned versions alone. Before anything changes it also refuses a release that a clone could not deploy. That is a product that does not validate (the checks `product:build` runs, every pinned feature published on PyPI or tagged on the forge included), a pinned feature this workspace has not resolved, a framework or a CLI version PyPI does not serve, and a `.gitignore` that would keep the bundle or the pins out of the commit. Then it verifies the three channels, runs lint and the product's tests, bumps the version in `pyproject.toml`, writes the bundle and the pins for that version as `product:build` does and commits them with the bump, uploads the package to PyPI, pushes the commit and the tag `v<version>` to the forge and creates the release page there, and finally builds the production image from what it committed and pushes it to the registries the product lists under `[tool.splent.release]`. By default that is the forge's own container registry, as `<forge host>/<org>/<product>:<version>` and `<forge host>/<org>/<product>:stable`, and Docker Hub can be added as a best effort mirror (see [Image registries](/cli/product/release#image-registries)). That image is the same build as `product:build` makes, the production Dockerfile with the product's repository as its only context, tagged for the registries instead of for the local daemon. The framework and the CLI are part of the release too, at the versions `[tool.splent.runtime]` of the committed `pyproject.toml` pins, so every build of the tag installs the same ones. The `stable` tag moves only when a release publishes, so a host that runs `<image>:stable` runs only what somebody released. The image carries no environment file, for the same reasons as the one build makes.

If a later step fails, [`release:resume`](/cli/release/resume) finishes the channels that are missing without bumping the version again. See [`product:release`](/cli/product/release) for the gates and the credentials.

**Release does not need a build to have happened, and build does not need a release.** Release writes the bundle itself, and build writes one whether or not the product was ever released. What ties them is the version in `pyproject.toml`. Release is what moves it and commits the bundle written for it, and build reads it to tag the local image. Whether the product's releases publish an image also decides what the bundle runs. Once they do, build writes a bundle that pulls the published `stable` image, and before that one that builds the image from the repository. Release runs from your workspace, where the git repository and the credentials are.

**Nothing in this chain is automatic.** A release does not deploy, and a deploy does not release. A host that should run a released version clones the product's repository at its tag, or pulls it, and runs `docker compose up -d` in `deploy/`, which pulls the image the release published (see [Deploying from a clone](#deploying-from-a-clone)). The exception is one a product opts into. Its [autodeploy](/foundations/continuous-delivery#automatic-deployment) feature follows the `stable` tag and deploys every release by itself.

---

## Which one do I run

| You want to | Run |
|---|---|
| Put the product, or a change to it, into production on this machine | `product:build`, then `product:deploy` |
| The same, in one command | `product:derive --prod` |
| Check that the production image builds, without deploying | `product:build` |
| Regenerate the deploy files without the slow image build | `product:build --no-image` |
| Stop production | `product:deploy --down` |
| Name a version of the product and publish it to the forge, PyPI and the image registries | `product:release` |
| Run a released version on a host without SPLENT | `git clone` (or `git pull`), then `docker compose up -d` in `deploy/` |
| Run another image than the one the bundle names | `SPLENT_IMAGE` in `deploy/.env`, or `product:deploy --image <ref>` for one deploy |
| Finish a release that stopped halfway | `release:resume product:<name>`, the command `product:release` prints |
| Release a feature, not the product | [`feature:release`](/cli/feature/release), see [Editable and pinned features](/foundations/editable-and-pinned) |

---

## See also

- [`product:build`](/cli/product/build), [`product:deploy`](/cli/product/deploy) and [`product:release`](/cli/product/release). The reference for each command
- [`product:derive`](/cli/product/derive). Build and deploy in one command with `--prod`
- [`release:resume`](/cli/release/resume). Finish an interrupted release, Docker image included
- [Editable and pinned features](/foundations/editable-and-pinned). Why production accepts pinned features only
- [Env files](/foundations/sources-of-truth/env-files). Where each variable of `deploy/.env.example` comes from
- [Features that run a server](/foundations/feature-docker-services). How a feature's own containers reach the deploy stack
- [Tutorial 5, Release and deploy](/tutorials/release-deploy). The whole flow, step by step
