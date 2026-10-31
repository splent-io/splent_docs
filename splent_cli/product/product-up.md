---
layout: default
title: product:up
parent: Product Runtime
grand_parent: SPLENT CLI
permalink: /cli/product/up
nav_order: 1
---

# product:up
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`product:up` starts your product and the Docker stacks of its features. Each feature starts in load order and must be healthy before the next one, and the product starts last.

```bash
splent product:up --dev
```

```
    ⏳ splent_feature_cache@v1.5.6 waiting... ✓
    ⏳ splent_feature_proxy ✓
    ⏳ my_first_app ✓
```

A pinned feature shows its `@<version>`. `waiting...` appears for a feature with a health check, and `✓` means its stack started and is healthy.

---

## How the stacks start

<figure class="splent-figure">
<svg viewBox="0 0 760 206" role="img" aria-labelledby="pu-fig-title">
  <title id="pu-fig-title">product:up starts each feature stack in load order, then the product</title>
  <defs>
    <marker id="pu-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="30" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">ORDER</text>
  <text x="206" y="30" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">FEATURE STACKS, ONE AT A TIME</text>
  <text x="580" y="30" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">LAST</text>
  <g text-anchor="middle">
    <rect x="20" y="44" width="160" height="80" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="100" y="78" font-size="13" font-weight="600" fill="var(--fg-strong)">Load order</text>
    <text x="100" y="98" font-size="11.5" fill="var(--fg-muted)">UVL and refinements</text>
    <rect x="206" y="44" width="140" height="80" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="276" y="78" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">cache</text>
    <text x="276" y="98" font-size="11.5" fill="var(--fg-muted)">wait until healthy</text>
    <rect x="372" y="44" width="140" height="80" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="442" y="78" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">mailcatcher</text>
    <text x="442" y="98" font-size="11.5" fill="var(--fg-muted)">wait until healthy</text>
    <text x="546" y="89" font-size="16" fill="var(--fg-muted)">…</text>
    <rect x="580" y="44" width="160" height="80" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="660" y="78" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">my_first_app</text>
    <text x="660" y="98" font-size="11.5" fill="var(--fg-muted)">the product's stack</text>
  </g>
  <line x1="182" y1="84" x2="202" y2="84" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pu-arrow)"/>
  <line x1="348" y1="84" x2="368" y2="84" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pu-arrow)"/>
  <line x1="514" y1="84" x2="532" y2="84" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pu-arrow)"/>
  <line x1="558" y1="84" x2="576" y2="84" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pu-arrow)"/>

  <rect x="206" y="146" width="534" height="44" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="473" y="173" text-anchor="middle" font-size="12" fill="var(--fg)">Each stack has its own Compose project, the product's env file and its network</text>
</svg>
<figcaption>A feature that fails to start keeps the product from starting. The other features still start.</figcaption>
</figure>

The order is the one [`feature:order`](/cli/feature/order) shows, from the UVL constraints and the refinements. The command waits up to 60 seconds for each feature's health checks, then prints `timeout` and moves on. A feature without a compose file is skipped.

Each stack has its own Compose project, named after the product too, so two products of one line never share containers or volumes. Every stack reads the product's merged env file and joins the product's network, which is created when missing. See [Features that run a server](/foundations/feature-docker-services).

A pinned feature starts from its release in `.splent_cache/features/`, an editable one from its checkout at the workspace root.

---

## Starting in production mode

```bash
splent product:up --prod
```

This runs the production image as the Compose project `<product>_prod`, from `docker-compose.prod.yml`. It is not the deployment. [`product:deploy`](/cli/product/deploy) runs `<product>_deploy` from the bundle in `deploy/`. Both use the same container names, so only one can run at a time, and `splent product:down --prod` stops both.

Without `--dev` or `--prod`, the command uses `SPLENT_ENV`, which must be `dev` or `prod`.

---

## Before you start

The env file must exist, `docker/.env` in dev and `deploy/.env` in prod. When it is missing, the command says so before starting anything, and the stacks start without your product's values.

```
  docker/.env does not exist, so the product and its feature stacks start without this product's values: host ports fall back to whatever is free.
  Run: splent product:env --merge --dev
```

Once every feature is up, the command writes `SPLENT_ENV` into `docker/.env`. A failed run leaves it untouched.

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `--dev` | Start development, from `docker-compose.dev.yml` or `docker-compose.yml` |
| `--prod` | Start the production image as `<product>_prod`, from `docker-compose.prod.yml` or `docker-compose.yml` |

### Errors

| Message | What to do |
|---------|------------|
| `N service(s) failed to start: <names>` | The failing features show `✗` and the error. The other features started, the product did not. Fix them and run it again |
| `Could not resolve the feature load order:` | A warning. The stacks start in declared order |
| `<feature>@<version> is not in .splent_cache, ...` | The workspace checkout is used instead. Run `splent product:resolve` |
| `No Docker Compose file found for <product> (<env>).` | Add `docker/docker-compose.<env>.yml` or `docker/docker-compose.yml` |
| `Unknown environment '<env>'.` | Pass `--dev` or `--prod`, or set `SPLENT_ENV` to `dev` or `prod` |
| `pyproject.toml not found in product path.` | Run it on a product |

---

## Requirements

- A selected product (`SPLENT_APP`) with `pyproject.toml` and a compose file in `docker/`.
- Docker running.

---

## See also

- [`product:down`](/cli/product/down) stops what this starts.
- [`product:run`](/cli/product/run) runs the entrypoint once the stacks are up.
