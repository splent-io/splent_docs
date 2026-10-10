---
layout: default
title: Build, deploy and release
parent: Foundations
permalink: /foundations/build-deploy-release
nav_order: 6
---

# Build, deploy and release
{: .no_toc }

A product reaches production through three commands that do three different jobs. `product:build` compiles the product into deployable artifacts, `product:deploy` runs those artifacts on the machine you are on, and `product:release` publishes a version of the product to the outside world. Two of them form a chain. The third stands on its own.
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
  <text x="120" y="128" text-anchor="middle" font-size="13" fill="var(--fg-muted)">Merges env and Compose files,</text>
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

**Build** reads the product and every feature it declares, merges their production environment and Compose definitions into two files under `docker/`, and builds the production image on the local Docker daemon. **Deploy** takes those two files, fills in the secrets, and starts the production containers from that image, on the same machine. **Release** bumps the version, tags the commit, and pushes the product to the forge, to PyPI and to the image registries the product lists. It does not start anything. Build and then deploy is how a product goes live on a host. Release is how a version of the product gets a name that other machines and other people can refer to.

---

## Side by side

| | `product:build` | `product:deploy` | `product:release` |
|---|---|---|---|
| In one word | Compile | Run | Publish |
| Reads | The product's `pyproject.toml`, its `docker/` directory and the `docker/` directory of every declared feature | `docker/.env.deploy.example` and `docker/docker-compose.deploy.yml`, both written by build, and the registry image `SPLENT_IMAGE` names, when it is set | The product's git repository and `pyproject.toml` |
| Writes | `docker/.env.deploy.example`, `docker/docker-compose.deploy.yml`, `docker/features/`, and the image `<product>:<version>` on the local daemon | `docker/.env.deploy`, then the containers of the `<product>_deploy` Compose project | A version bump committed in `pyproject.toml`, and a git tag |
| Sends outside the machine | Nothing | Nothing | The commit, the tag and a release page to the forge, the package to PyPI, the image to the image registries (the forge's container registry by default) |
| Needs | Every production feature pinned to a version that is on PyPI or tagged on the forge | A previous build, and the `<SET>` values the first time | Every feature pinned, lint and tests passing, credentials for the three channels |
| Undo | Run it again | `product:deploy --down` | None. A PyPI version is permanent |
| Typical place | The production host, or your workspace to check that the image builds | The production host | Your workspace |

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
  <text x="36" y="236" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">docker/.env.deploy.example</text>
  <text x="36" y="256" font-size="11" fill="var(--fg-muted)">production env, secrets left as &lt;SET&gt;</text>

  <rect x="265" y="214" width="230" height="56" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="281" y="236" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">docker-compose.deploy.yml</text>
  <text x="281" y="256" font-size="11" fill="var(--fg-muted)">product and feature services, one stack</text>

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
  <text x="170" y="414" font-size="11" fill="var(--fg-muted)">Compose project, env from docker/.env.deploy, your secrets kept across deploys</text>
  <rect x="36" y="426" width="250" height="22" rx="11" fill="var(--brand-soft)"/>
  <text x="161" y="441" text-anchor="middle" font-size="11" fill="var(--fg)">web, from image &lt;product&gt;:latest</text>
  <rect x="296" y="426" width="60" height="22" rx="11" fill="var(--brand-soft)"/>
  <text x="326" y="441" text-anchor="middle" font-size="11" fill="var(--fg)">db</text>
  <rect x="366" y="426" width="150" height="22" rx="11" fill="var(--brand-soft)"/>
  <text x="441" y="441" text-anchor="middle" font-size="11" fill="var(--fg)">feature services</text>
</svg>
<figcaption>Deploy consumes what build produced. The web container runs the image build tagged <code>latest</code>, unless <code>SPLENT_IMAGE</code> in <code>.env.deploy</code> names one a release published.</figcaption>
</figure>

### product:build, compile

`product:build` turns the product and its features into something Docker can run without the workspace. It runs the pre-flight checks first (the feature selection is satisfiable, the contracts do not collide, every production feature is pinned and reachable) and then does three things.

1. Merges the production environment. Each feature's `.env.prod.example` and declared configuration, then the product's choices for those features, then the product's own `.env.prod.example`, into `docker/.env.deploy.example`. Secrets stay as `<SET>` placeholders, and the optional operator settings (proxies, gunicorn workers, cookie security, the image to run, upload size) are appended commented out with their explanation.
2. Merges the Compose definitions. The product's `docker-compose.prod.yml` and every feature's, with the feature Dockerfiles and assets copied into `docker/features/`, into `docker/docker-compose.deploy.yml`. Every service that does not say otherwise gets `restart: unless-stopped`, and the web and database services get a healthcheck, so the deployment comes back by itself after a reboot or a crash.
3. Builds the production image from `docker/Dockerfile.<product>.prod`, with the workspace as build context, and tags it `<product>:<version>` and `<product>:latest`. The version is the one in `pyproject.toml`. The image installs every feature from PyPI at its pinned version, or from its git tag when PyPI does not serve it, and never from your working copies. Two parts are not pinned. The framework is installed from the `splent_framework/` checkout in your workspace, as it stands, and the CLI is the newest `splent_cli` on PyPI at build time. The SPL's UVL model goes in too, the published model the product pins, staged in `docker/spl/`, so the features load in the order its constraints give. The image carries no environment file. `docker/Dockerfile.<product>.prod.dockerignore` keeps `docker/.env`, `docker/.env.deploy` and every other `docker/.env.*` except the `*.example` templates out of the build context, and the builder stage deletes any that a builder without BuildKit still sends, so the running container gets its environment only from `.env.deploy` through the deploy Compose file. Logs and `.bak` copies anywhere in the workspace stay out of the context as well. `--no-image` skips this step.

The two files are deployment artifacts and are versioned with the product, so a clean clone carries them. The image lives on the Docker daemon of the machine that ran the build. See [`product:build`](/cli/product/build) for the merge rules and [Env files](/foundations/sources-of-truth/env-files) for where each variable comes from.

### product:deploy, run

`product:deploy` starts the product in production mode on the machine where you run it. It refuses to start without the two files from build. It creates `docker/.env.deploy` from the template the first time, asks for every `<SET>` value with a sensible suggestion, generates `SECRET_KEY`, and on later deploys syncs the file with the template while keeping what you filled in. It checks that no other container holds the ports, marks the product as deployed with `SPLENT_ENV=prod`, and runs

```
docker compose -p <product>_deploy -f docker-compose.deploy.yml --env-file .env.deploy up -d --build
```

The web service in that Compose file names `image: ${SPLENT_IMAGE:-<product>:latest}` and has no `build:` entry. With `SPLENT_IMAGE` unset, deploy runs exactly the image that build made and never rebuilds it on its own. With `SPLENT_IMAGE` set in `.env.deploy` to an image a release published, deploy pulls that image first and runs it (see [Running a published image](/cli/product/deploy#running-a-published-image)). `--build` only reaches the feature services that ship a Dockerfile, such as nginx, whose `build:` entries point at `docker/features/`. Those are rebuilt on every deploy, which is why a deploy can spend a while building them. When the app answers, deploy prints its URL. `product:deploy --down` stops the same Compose project with the same env file. See [`product:deploy`](/cli/product/deploy) for the sync rules and for what the CLI does while production is deployed.

### Putting a change into production

To put a change into production, a new pinned feature version, a new environment variable, a change in the product itself, run build again and then deploy again. Build rewrites the template and the image. Deploy merges the new template into `.env.deploy`, keeping your secrets and every value you changed, and restarts the containers on the new image. [`product:derive --prod`](/cli/product/derive) runs the two in one command.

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
  <text x="36" y="224" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">WHAT RELEASE DOES NOT DO</text>
  <text x="36" y="246" font-size="13" fill="var(--fg)">It does not read what build wrote, and it does not start a container.</text>
  <text x="36" y="266" font-size="13" fill="var(--fg)">The version it bumps is the one the next build, on any host, tags its image with.</text>
</svg>
<figcaption>PyPI goes first because a version there can never be replaced. The image registries go last because the image is the channel most able to diverge.</figcaption>
</figure>

`product:release` gives a version of the product a name and publishes it. It refuses to run while any feature is editable, because the feature set of a release must be reproducible from its pinned versions alone. The framework and the CLI are not part of that promise. The image takes the framework from your workspace checkout and the newest CLI from PyPI, so two builds of the same tag can differ there. Then it verifies the three channels, runs lint and the product's tests, bumps the version in `pyproject.toml`, commits, uploads the package to PyPI, pushes the commit and the tag `v<version>` to the forge and creates the release page there, and finally builds the production image and pushes it to the registries the product lists under `[tool.splent.release]`. By default that is the forge's own container registry, as `<forge host>/<org>/<product>:<version>` and `<forge host>/<org>/<product>:stable`, and Docker Hub can be added as a best effort mirror (see [Image registries](/cli/product/release#image-registries)). That image is the same build as `product:build` makes, the production Dockerfile with the workspace as context, tagged for the registries instead of for the local daemon. The `stable` tag moves only when a release publishes, so a host that runs `<image>:stable` runs only what somebody released. The image carries no environment file. `docker/Dockerfile.<product>.prod.dockerignore` keeps `docker/.env`, `docker/.env.deploy` and every other `docker/.env.*` except the `*.example` templates out of the build context, and the builder stage deletes any that a builder without BuildKit still sends, so the running container gets its environment only from `.env.deploy` through the deploy Compose file.

If a later step fails, [`release:resume`](/cli/release/resume) finishes the channels that are missing without bumping the version again. See [`product:release`](/cli/product/release) for the gates and the credentials.

**Release does not need a build to have happened, and build does not need a release.** What ties them is the version in `pyproject.toml`. Release is what moves it, and build reads it to tag the local image, so a host that builds after a release gets an image tagged with the released version. Release also runs from your workspace, where the git repository and the credentials are, while build and deploy run wherever the product is served.

**Nothing in this chain is automatic.** A release does not deploy, and a deploy does not release. A host that should run a released version either clones the product repository at its tag, builds and deploys, or sets `SPLENT_IMAGE` in `docker/.env.deploy` to the image the release published and deploys, which pulls that image instead of building one.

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
| Run a released image on a host without building it there | `SPLENT_IMAGE` in `docker/.env.deploy`, then `product:deploy` |
| Finish a release that stopped halfway | `release:resume product:<name>`, the command `product:release` prints |
| Release a feature, not the product | [`feature:release`](/cli/feature/release), see [Editable and pinned features](/foundations/editable-and-pinned) |

---

## See also

- [`product:build`](/cli/product/build), [`product:deploy`](/cli/product/deploy) and [`product:release`](/cli/product/release). The reference for each command
- [`product:derive`](/cli/product/derive). Build and deploy in one command with `--prod`
- [`release:resume`](/cli/release/resume). Finish an interrupted release, Docker image included
- [Editable and pinned features](/foundations/editable-and-pinned). Why production accepts pinned features only
- [Env files](/foundations/sources-of-truth/env-files). Where each variable of `.env.deploy.example` comes from
- [Features that run a server](/foundations/feature-docker-services). How a feature's own containers reach the deploy stack
- [Tutorial 5, Release and deploy](/tutorials/release-deploy). The whole flow, step by step
