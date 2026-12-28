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

`product:up` starts your product and the Docker stacks of its features.

```bash
splent product:up --dev
```

```
    ⏳ splent_feature_cache@v1.5.6 waiting... ✓
    ⏳ splent_feature_proxy ✓
    ⏳ my_first_app ✓
```

`waiting...` appears for a feature with a health check. A pinned feature shows its `@<version>` and starts from `.splent_cache/features/`. An editable one starts from its checkout at the workspace root.

---

## The order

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

The dependencies are the UVL constraints and the refinements, as in [`feature:order`](/cli/feature/order). A feature starts once the ones it depends on are up, and healthy when they have a health check. It waits up to 60 seconds for each, then prints `timeout` and moves on. A feature without a compose file is skipped.

Each stack has its own Compose project, named after the product, so two products never share containers or volumes. The stacks share the product's env file and network. See [Features that run a server](/foundations/feature-docker-services).

---

## Before you start
{: #before-you-start }

The env file must exist, `docker/.env` in dev and `deploy/.env` in prod. Without it the stacks start without your product's values, and the command warns you.

```
  docker/.env does not exist, so the product and its feature stacks start without this product's values: host ports fall back to whatever is free.
  Run: splent product:env --merge --dev
```

In dev, when you change `[tool.splent.config]`, the command merges `docker/.env` again before starting and names the keys.

```
  env      docker/.env predates [tool.splent.config] (THEME_TOKENS): merging it again
```

It does not when the template sets the key, or when `docker/.env` has no `.env.dev.example` or `.env.example` beside it.

Once every feature is up, the command writes `SPLENT_ENV` into `docker/.env`.

---

## Reference

| Option | Description |
|--------|-------------|
| `--dev` | Start development, from `docker-compose.dev.yml` or `docker-compose.yml` |
| `--prod` | Start the production image as `<product>_prod`, from `docker-compose.prod.yml` or `docker-compose.yml` |

Without either, it uses `SPLENT_ENV`, which must be `dev` or `prod`. It needs a selected product (`SPLENT_APP`) with `pyproject.toml` and a compose file in `docker/`, and Docker running.

`--prod` is not the deployment, which [`product:deploy`](/cli/product/deploy) runs as `<product>_deploy`. Both use the same container names, so only one can run at a time. `splent product:down --prod` stops both.

| Message | What to do |
|---------|------------|
| `N service(s) failed to start: <names>` | The failing features show `✗` and the error. The other features started, the product did not. Fix them and run it again |
| `Could not resolve the feature load order:` | A warning. The stacks start in declared order |
| `<feature>@<version> is not in .splent_cache, ...` | The workspace checkout is used instead. Run `splent product:resolve` |
| `No Docker Compose file found for <product> (<env>).` | Add `docker/docker-compose.<env>.yml` or `docker/docker-compose.yml` |
| `Unknown environment '<env>'.` | Pass `--dev` or `--prod`, or set `SPLENT_ENV` to `dev` or `prod` |
| `pyproject.toml not found in product path.` | Run it on a product |

[`product:run`](/cli/product/run) runs the entrypoint once the stacks are up, and [`product:down`](/cli/product/down) stops them.
