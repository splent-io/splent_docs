---
layout: default
title: Features that run a server
parent: Foundations
permalink: /foundations/feature-docker-services
nav_order: 9
---

# Features that run a server
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Introduction

Some features need more than Python. Search needs a search node, and a session backend needs Redis. Such a feature ships a `docker/` directory, and every product that installs it gets its own instance of that stack, so two products of a line run side by side on one machine.

```bash
splent feature:create splent-io/splent_feature_indexer --type service --docker
```

The scaffold follows the four rules below and marks every value to fill in with `CHANGEME`.

<figure class="splent-figure">
<svg viewBox="0 0 760 250" role="img" aria-labelledby="fds-fig-title">
  <title id="fds-fig-title">Two products running the same feature, each with its own stack</title>

  <rect x="20" y="20" width="350" height="210" rx="12" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="36" y="46" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">my_shop</text>
  <text x="354" y="46" text-anchor="end" font-size="11" fill="var(--fg-muted)">offset 702</text>
  <rect x="36" y="60" width="318" height="96" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5" stroke-dasharray="4 4"/>
  <text x="50" y="80" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">network my_shop_network</text>
  <rect x="50" y="90" width="140" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="120" y="106" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">my_shop_web</text>
  <rect x="200" y="90" width="140" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="270" y="106" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">my_shop_db</text>
  <rect x="50" y="122" width="290" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="195" y="138" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">splent_feature_indexer</text>
  <text x="36" y="184" font-size="12" fill="var(--fg)">Its own indexer_data volume</text>
  <text x="36" y="208" font-size="12" fill="var(--fg)">Host port <tspan font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">9201 + 702 = 9903</tspan></text>

  <rect x="390" y="20" width="350" height="210" rx="12" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="406" y="46" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">my_blog</text>
  <text x="724" y="46" text-anchor="end" font-size="11" fill="var(--fg-muted)">offset 543</text>
  <rect x="406" y="60" width="318" height="96" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5" stroke-dasharray="4 4"/>
  <text x="420" y="80" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">network my_blog_network</text>
  <rect x="420" y="90" width="140" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="490" y="106" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">my_blog_web</text>
  <rect x="570" y="90" width="140" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="640" y="106" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">my_blog_db</text>
  <rect x="420" y="122" width="290" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="565" y="138" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">splent_feature_indexer</text>
  <text x="406" y="184" font-size="12" fill="var(--fg)">Its own indexer_data volume</text>
  <text x="406" y="208" font-size="12" fill="var(--fg)">Host port <tspan font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">9201 + 543 = 9744</tspan></text>
</svg>
<figcaption>Both products reach their search node by the same name, <code>splent_feature_indexer</code>, and each name resolves only inside its own product's network.</figcaption>
</figure>

---

## What a feature ships

```
splent_feature_indexer/
└── docker/
    ├── docker-compose.dev.yml     the stack in development
    ├── docker-compose.prod.yml    the stack in production
    └── .env.example               its defaults
```

### Name the service after the package

```yaml
services:
  splent_feature_indexer:      # not "indexer", not "search"
```

The name is the hostname other containers use, as in `ELASTICSEARCH_URL=http://splent_feature_indexer:9200`.

### Leave out `container_name`

Compose prefixes the names it derives with the project name, which is per product. It does not prefix a `container_name` you write, so a second product would collide with the first.

### Publish ports from a `*_HOST_PORT` variable

```yaml
    ports:
      - "${INDEXER_HOST_PORT}:9200"
```

`product:env --merge` gives each product its own value through the [port offset](/foundations/port-offset). Give the variable a default in `docker/.env.example`, since Compose publishes an unset one on a random port without an error.

### Keep data in a named volume

```yaml
    volumes:
      - indexer_data:/usr/share/elasticsearch/data
volumes:
  indexer_data:
```

Compose prefixes a named volume with the project name, so each product keeps its own data. A writable host path would be shared. A read-only host path is fine for configuration files.

---

## What the CLI does for you
{: #what-the-cli-does }

### A project per product
{: #a-project-name-per-product }

`product:up` runs each feature's stack as a Compose project named after the product and the feature, without the version.

```
my_shop_splent_io_splent_feature_indexer_dev
```

A new release of the feature reuses the volume of the previous one. Every command that touches the stack (`product:down`, `product:restart`, `product:clean`, `product:containers`, `feature:install`) derives the same name.

In production, `product:build` merges every feature's compose file into `deploy/docker-compose.yml`, the project `<product>_deploy`. Build contexts and bind-mounted files are copied under `deploy/features/<service>/`, so the bundle needs nothing outside `deploy/`.

### A network per product
{: #a-network-per-product }

Compose gives every container a DNS alias equal to its service name. On a shared network, two products running the same feature would both answer to it. So each product gets its own network.

```yaml
networks:
  splent_network:
    external: true
    name: ${SPLENT_NETWORK:-splent_network}
```

`product:env --merge` writes `SPLENT_NETWORK=<product>_network`, and `product:up` creates it. The CLI's container joins the selected product's network while it builds that product's app. The deploy bundle drops external networks and uses the project's own, `<product>_deploy_default`.

### The env file it reads

A feature's compose file would read the feature's own `.env`. Every command passes `--env-file` with the merged file instead, `docker/.env` in development and `deploy/.env` in production.

### Restart and health in production
{: #restart-and-health-in-production }

`product:build` gives every deploy service without a restart policy `restart: unless-stopped`, so servers come back after a reboot. A job that runs once must say so, with the `"no"` quoted, since YAML reads a bare `no` as `false`.

```yaml
  splent_feature_indexer_init:
    image: CHANGEME:latest
    restart: "no"
```

The build adds healthchecks only to the web and database services. Declare your own in `docker-compose.prod.yml`, where the scaffold leaves one marked `CHANGEME`.

---

## Checking a feature
{: #checking-it }

```bash
splent check:infra
```

```
  Isolation
  [OK] 1 feature stack(s) isolate per product
```

[`check:infra`](/cli/check/infra) reads the compose files as written. None of these mistakes breaks a single product. They show up the first time two products run together, which is why they need a check.

To fix a feature it flags,

1. remove any `container_name`,
2. replace literal host ports with `${<FEATURE>_HOST_PORT}` and add the default to `docker/.env.example`,
3. add `name: ${SPLENT_NETWORK:-splent_network}` to the external network,
4. move writable host paths to named volumes,
5. run `splent check:infra` until Isolation is clean.

{: .note }
> A named volume starts empty. Rebuild a cache or an index with the command the feature ships for it, rather than copying the old host path.
