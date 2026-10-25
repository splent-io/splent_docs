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

Starts the active product and the Docker stacks of its features, each feature in load order and healthy before the next, and the product last.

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

---

## Example

```bash
splent product:up --dev
```

```
    ⏳ splent_feature_cache@v1.5.6 waiting... ✓
    ⏳ splent_feature_proxy ✓
    ⏳ my_first_app ✓
```

A feature shows by its package name, with `@<version>` when pinned. `waiting...` appears for a feature with a health check. `✓` means the stack started, and is healthy if it has a health check.

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Start development, from `docker-compose.dev.yml`, or `docker-compose.yml`. |
| `--prod` | Start the production image as the Compose project `<product>_prod`, from `docker-compose.prod.yml`, or `docker-compose.yml`. |

Without either it uses `SPLENT_ENV`, which must be `dev` or `prod` (`production` counts as `prod`). Otherwise it exits 1 with `Unknown environment '<env>'. Use --dev or --prod, or set SPLENT_ENV to dev or prod.`

`--prod` is not the deployment. [`product:deploy`](/cli/product/deploy) runs `<product>_deploy` from the bundle in `deploy/`. Both use the same container names (`<product>_web_deploy`, `<product>_db_deploy`), so only one can run at a time, and `splent product:down --prod` stops both.

---

## What it does

1. Checks Docker and the product's compose file.
2. Reads the features of the environment from `pyproject.toml` (`features` plus `features_<env>`).
3. Resolves their load order from the UVL constraints and the refinements, a refiner after its base, the order [`feature:order`](/cli/feature/order) shows. Without a UVL model the refinements still order them.
4. Starts each feature's stack in that order, from its `docker/` directory, and waits up to 60 seconds for its health checks before the next. Past that it prints `timeout` and moves on. A service without a health check is ready once created. A feature without a compose file is skipped.
5. Writes `SPLENT_ENV` into `<product>/docker/.env`, when that file exists, atomically. A run that failed earlier leaves it untouched.
6. Starts the product's stack from `<product>/docker/`.

| Feature | Its `docker/` directory |
|---------|-------------------------|
| Editable | `<workspace>/<feature>/docker/` |
| Pinned (`name@version`) | `<workspace>/.splent_cache/features/<org>/<feature>@<version>/docker/`, even when a checkout of the feature sits at the workspace root |

### Stacks, env file and network

Each stack starts with `docker compose up -d` under its own project name. A feature's carries the product too, so two products of one line get their own containers and volumes. Every stack gets the product's merged env file, `docker/.env` in dev and `deploy/.env` in prod (or `docker/.env.deploy` when that exists and `deploy/.env` does not), which is how Compose interpolates the bind hosts and paths of `deploy/.env`. Each feature stack joins the product's network, which is created when missing. See [Features that run a server](/foundations/feature-docker-services).

The env file is not created. When it is missing, the command says so before starting anything, and the stacks start without the product's values. In prod the notice names `deploy/.env` and suggests `--merge --prod`.

```
  docker/.env does not exist, so the product and its feature stacks start without this product's values: host ports fall back to whatever is free.
  Run: splent product:env --merge --dev
```

---

## Special cases

- **A feature fails to start.** It is marked `✗` with the error under it. The other features still start, but the product does not, and the command prints `N service(s) failed to start: <names>` with `The product was not launched. Fix the failing services and retry.` and exits 1.
- **The load order cannot be resolved.** It prints `Could not resolve the feature load order:` (or `Could not resolve UVL load order from <uvl>:`) with the reason, and starts the stacks in declared order.
- **A pinned feature missing from the cache.** It uses the workspace checkout, with `<feature>@<version> is not in .splent_cache, so the workspace checkout <feature> is used instead and may not match that version.` and `Run: splent product:resolve`.
- **No compose file.** `No Docker Compose file found for <product> (<env>). Expected <product>/docker/docker-compose.<env>.yml or <product>/docker/docker-compose.yml.`, exit 1.
- **No `pyproject.toml`.** `pyproject.toml not found in product path.`

## Requirements

- A selected product (`SPLENT_APP`) with `pyproject.toml` and a compose file in `docker/`.
- Docker running.
