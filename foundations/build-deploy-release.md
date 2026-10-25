---
layout: default
title: Build, deploy and release
parent: Foundations
permalink: /foundations/build-deploy-release
nav_order: 6
---

# Build, deploy and release
{: .no_toc }

A product reaches production through three commands. `product:build` compiles it into a deploy bundle and an image, `product:deploy` runs that bundle on the machine you are on, and `product:release` publishes a version for everyone else. A server that only runs the product needs none of them, since a clone of the repository deploys with `docker compose` alone.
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

Build and deploy never leave your machine. Release is the only one that sends anything out, and the only one you cannot undo.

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

## Build, then deploy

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

Build checks the product, writes the bundle `deploy/` and the pins the image is built from, and builds the image. Deploy runs the bundle. It writes `deploy/.env`, asks for the secrets and starts the containers of the `<product>_deploy` project.

To put a change into production, run both again, or [`product:derive --prod`](/cli/product/derive), which runs them in one command. Commit what the build changed, since a server deploys what the repository says. Every file and rule is in [`product:build`](/cli/product/build) and [`product:deploy`](/cli/product/deploy).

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

```bash
git clone <the product's repository> && cd <product>/deploy
cp .env.example .env      # then fill in the required values
docker compose up -d
```

`.env.example` has every setting with a working default except the secrets, which are empty and marked `# required`. `docker compose up` starts nothing until each one is set. Choose the database passwords before the first start, since MariaDB keeps the ones it starts with.

| | The product's releases publish an image | They do not |
|---|---|---|
| The web service runs | The `stable` image of the product's registry, `<forge host>/<org>/<product>:stable` by default | `<product>:<version>` |
| The image is built | By the release, and the host pulls it | On the host, on the first `up`, installing the framework, the CLI and every feature from PyPI at the versions the repository pins |
| To build instead of pulling | `docker compose -f docker-compose.yml -f docker-compose.build.yml up -d --build` | Already the case |
| To upgrade | `git pull`, `docker compose pull`, `docker compose up -d` | `git pull`, `docker compose up -d --build` |

The database and the uploads live on named volumes, so they survive upgrades, and the app applies its migrations when it starts. The bundle names the `stable` tag, which only a release moves. To hold a server on one version, set `SPLENT_IMAGE=<image>:<version>` in `.env`. A feature that [deploys the product](/foundations/continuous-delivery#automatic-deployment) can keep a server on `stable` by itself.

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

`product:release` names a version and publishes it. Before changing anything it refuses a release that a clone could not deploy, such as a product that does not validate, a pin nobody published or a `.gitignore` that leaves out the bundle. Then it runs lint and tests, bumps the version, commits the bundle for that version, and publishes the package to PyPI, the tag to the forge and the image to the registries, `<forge host>/<org>/<product>:<version>` and `:stable` by default. If a step fails, [`release:resume`](/cli/release/resume) finishes the rest without bumping the version again.

Build and release do not depend on each other, and nothing here is automatic. A release does not deploy anything, unless the product includes a feature that [deploys it](/foundations/continuous-delivery#automatic-deployment) by following `stable`. See [`product:release`](/cli/product/release) for the checks, the channels and the credentials.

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
