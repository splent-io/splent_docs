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

`product:up` starts your product and the Docker stacks of its features. A feature starts once the features it depends on are healthy, unrelated features start together, and the product starts last.

```bash
splent product:up --dev
```

```
    ⏳ splent_feature_cache@v1.5.6 waiting... ✓
    ⏳ splent_feature_proxy ✓
    ⏳ my_first_app ✓
```

A pinned feature shows its `@<version>`. `waiting...` appears for a feature with a health check, and `✓` means its stack started and is healthy. Lines appear as each stack finishes.

---

## How the stacks start

<figure class="splent-figure">
<svg viewBox="0 0 760 280" role="img" aria-labelledby="pu-fig-title">
  <title id="pu-fig-title">product:up starts unrelated feature stacks together, a stack after the ones it requires, then the product</title>
  <defs>
    <marker id="pu-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="30" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">ORDER</text>
  <text x="206" y="30" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">FEATURE STACKS</text>
  <text x="580" y="30" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">LAST</text>
  <g text-anchor="middle">
    <rect x="20" y="80" width="160" height="80" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
    <text x="100" y="114" font-size="13" font-weight="600" fill="var(--fg-strong)">Dependencies</text>
    <text x="100" y="134" font-size="11.5" fill="var(--fg-muted)">UVL and refinements</text>
    <rect x="206" y="44" width="140" height="68" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="276" y="74" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">cache</text>
    <text x="276" y="94" font-size="11.5" fill="var(--fg-muted)">wait until healthy</text>
    <rect x="372" y="44" width="140" height="68" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="442" y="74" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">worker</text>
    <text x="442" y="94" font-size="11.5" fill="var(--fg-muted)">requires cache</text>
    <rect x="206" y="128" width="140" height="68" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="276" y="158" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">mailcatcher</text>
    <text x="276" y="178" font-size="11.5" fill="var(--fg-muted)">starts with cache</text>
    <rect x="580" y="80" width="160" height="80" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="660" y="114" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">my_first_app</text>
    <text x="660" y="134" font-size="11.5" fill="var(--fg-muted)">the product's stack</text>
  </g>
  <line x1="182" y1="112" x2="202" y2="82" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pu-arrow)"/>
  <line x1="182" y1="128" x2="202" y2="158" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pu-arrow)"/>
  <line x1="348" y1="78" x2="368" y2="78" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pu-arrow)"/>
  <line x1="514" y1="78" x2="576" y2="108" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pu-arrow)"/>
  <line x1="348" y1="162" x2="576" y2="132" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pu-arrow)"/>

  <rect x="206" y="218" width="534" height="44" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="473" y="245" text-anchor="middle" font-size="12" fill="var(--fg)">Meanwhile the product's image builds and its database starts</text>
</svg>
<figcaption>A feature that fails to start keeps the product from starting. The other features still start.</figcaption>
</figure>

The dependencies are the ones behind [`feature:order`](/cli/feature/order), from the UVL constraints and the refinements. A feature starts once the features it depends on are up, and healthy when they have a health check. Features with no path between them start at the same time.

While the stacks start, the product's image builds, and the product's services that need nothing else start too, such as its database. The product's own stack starts once every feature is up.

The command runs each health check itself every half second, so a stack counts as healthy as soon as it answers, without waiting for Docker's next check. It waits up to 60 seconds per feature, then prints `timeout` and moves on. A feature without a compose file is skipped.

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

In dev, `docker/.env` must also say what the product's `[tool.splent.config]` says now. When a value there changed after the last merge, the command merges `docker/.env` again before anything starts, and names the keys:

```
  env      docker/.env predates [tool.splent.config] (THEME_TOKENS): merging it again
```

A `docker/.env` that has no `.env.dev.example` or `.env.example` beside it is the product's own file, and is left as it is. A key that the template sets is the template's value, and does not count as changed.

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
