---
layout: default
title: Features that run a server
parent: Foundations
permalink: /foundations/feature-docker-services
nav_order: 9
---

# Features that run a server
{: .no_toc }

Some features need more than Python. Search needs a search node, a session backend needs Redis, a reverse proxy needs nginx. Such a feature ships a top-level `docker/` directory, and every product that installs it gets **its own instance** of that stack, so two products of one line run side by side on one machine without knowing about each other.

{: .fs-6 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## One product, one instance

<figure class="splent-figure">
<svg viewBox="0 0 760 250" role="img" aria-labelledby="fds-fig-title">
  <title id="fds-fig-title">Two products running the same feature, each with its own stack</title>

  <rect x="20" y="20" width="350" height="210" rx="12" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="36" y="46" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">egc_wiki</text>
  <text x="354" y="46" text-anchor="end" font-size="11" fill="var(--fg-muted)">offset 281</text>
  <rect x="36" y="60" width="318" height="96" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5" stroke-dasharray="4 4"/>
  <text x="50" y="80" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">network egc_wiki_network</text>
  <rect x="50" y="90" width="140" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="120" y="106" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">egc_wiki_web</text>
  <rect x="200" y="90" width="140" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="270" y="106" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">egc_wiki_db</text>
  <rect x="50" y="122" width="290" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="195" y="138" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">splent_feature_elasticsearch</text>
  <text x="36" y="184" font-size="12" fill="var(--fg)">Its own elasticsearch_data volume</text>
  <text x="36" y="208" font-size="12" fill="var(--fg)">Host port <tspan font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">9201 + 281 = 9482</tspan></text>

  <rect x="390" y="20" width="350" height="210" rx="12" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="406" y="46" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">isia_wiki</text>
  <text x="724" y="46" text-anchor="end" font-size="11" fill="var(--fg-muted)">offset 859</text>
  <rect x="406" y="60" width="318" height="96" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.5" stroke-dasharray="4 4"/>
  <text x="420" y="80" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">network isia_wiki_network</text>
  <rect x="420" y="90" width="140" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="490" y="106" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">isia_wiki_web</text>
  <rect x="570" y="90" width="140" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="640" y="106" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">isia_wiki_db</text>
  <rect x="420" y="122" width="290" height="24" rx="12" fill="var(--bg-panel)"/>
  <text x="565" y="138" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">splent_feature_elasticsearch</text>
  <text x="406" y="184" font-size="12" fill="var(--fg)">Its own elasticsearch_data volume</text>
  <text x="406" y="208" font-size="12" fill="var(--fg)">Host port <tspan font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">9201 + 859 = 10060</tspan></text>
</svg>
<figcaption>Both products reach their search node by the same name, <code>splent_feature_elasticsearch</code>, and each name resolves only inside its own product's network.</figcaption>
</figure>

The CLI does its half automatically. The feature keeps four rules in its compose files, and [`check:infra`](/cli/check/infra) reports each one.

---

## What a feature ships

```
splent_feature_elasticsearch/
└── docker/
    ├── docker-compose.dev.yml     the stack in development
    ├── docker-compose.prod.yml    the stack in production
    └── .env.example               its defaults, per variable
```

`splent feature:create <org>/<name> --docker` scaffolds all three with the rules applied and every value to fill in marked `CHANGEME`.

### 1. The service is named after the package

```yaml
services:
  splent_feature_elasticsearch:      # not "elasticsearch", not "es"
```

The name is the hostname other containers use, and what the feature's own configuration points at (`ELASTICSEARCH_URL=http://splent_feature_elasticsearch:9200`). A short name would have to be known by every product.

### 2. No `container_name`

Compose prefixes the names it derives with the project name, which is per product. It does **not** prefix a `container_name` you write, so the second product to start collides with the first and Docker refuses.

### 3. Every published port comes from a `*_HOST_PORT` variable

```yaml
    ports:
      - "${ELASTICSEARCH_HOST_PORT}:9200"
```

`product:env --merge` gives each product its own value through the [port offset](/foundations/port-offset). A literal number defeats it, and the second product fails with *port is already allocated*. The container side stays fixed.

The variable **must** have a default in `docker/.env.example`. Compose publishes an unset variable in a port mapping on a random host port, without an error, so the stack reports success and listens where nobody can predict.

### 4. Data goes in a named volume

```yaml
    volumes:
      - elasticsearch_data:/usr/share/elasticsearch/data
volumes:
  elasticsearch_data:
```

Compose prefixes a named volume with the project name, so each product keeps its own data. A host path is not prefixed, and every product would write into the same directory. Mounting a host path **read-only** is fine, and is how a feature ships configuration files.

---

## What the CLI does

### A project name per product

`product:up` runs each feature's stack as a Compose project named after the product and the feature.

```
egc_wiki_splent_io_splent_feature_elasticsearch_dev
```

The version is not part of the name, so a new release of the feature reuses the volume of the previous one. A release that cannot reuse it, such as an engine upgrade with an incompatible on-disk format, needs a migration the feature describes. `product:down`, `product:restart`, `product:clean`, `product:containers` and `feature:install` derive the same name, so every command addresses the same stack.

In production there is no separate stack. `product:build` merges every feature's compose fragment into the deploy bundle, `deploy/docker-compose.yml`, whose project is `<product>_deploy`. `product:deploy` runs it, and so does `docker compose up -d` on a host that only cloned the product. `product:down --prod` stops it. A feature service that builds its own image gets its build context copied to `deploy/features/<service>/`, and a file it bind-mounts is copied there too and mounted from `${SPLENT_HOST_DEPLOY_DIR:-.}/features/<service>/`, so the bundle needs nothing outside `deploy/`.

`product:derive` and `check:infra` look for running containers that already hold a declared host port, leaving out the product's own projects, its main stack and each feature stack.

### A network per product

Compose gives every container a DNS alias equal to its service name. On a network shared by two products running the same feature, the resolver would answer with both containers, in any order. So each product gets a network of its own.

```yaml
networks:
  splent_network:
    external: true
    name: ${SPLENT_NETWORK:-splent_network}
```

The key stays `splent_network`, so nothing that references it changes. `product:env --merge` writes `SPLENT_NETWORK=<product>_network` into the merged env, and `product:up` creates the network before the first container starts. The product's database is reachable only from its own network too.

The CLI's container joins the selected product's network whenever it builds that product's app, and leaves the other products' networks. A command for another product than the selected one ([`SPLENT_APP=<product> splent ...`](/cli/product/select#another-product-for-one-command)) leaves it where it is, and the commands of that product that need its services run in its web container.

The deploy bundle drops every network a compose file declares `external`, this one included. Its services meet on the network Compose creates for the project, `<product>_deploy_default`, so a host creates nothing beforehand and production never shares a network with the development stack of the same product. The CLI joins that network when it builds the production app.

### The env file it reads

A feature's compose file sits in the feature's directory, so Compose would read the **feature's** `.env` and never see the product's values. Every command passes `--env-file` with the merged file for the environment, `docker/.env` in development and `deploy/.env` in production. In the deploy bundle every service's `env_file` is that same `deploy/.env`.

### Restart and health in production

`product:build` gives every service of the deploy compose that does not say how it restarts `restart: unless-stopped`, so a feature's server comes back after a reboot or a crash like the app. The scaffolded `docker-compose.prod.yml` of a feature says `restart: always`, which it keeps. A service that declares a `deploy.restart_policy` keeps it too.

A service that runs once and exits, an init or migration job, must say so.

```yaml
  splent_feature_search_init:
    image: CHANGEME:latest
    restart: "no"
```

Quote the `"no"`. YAML reads a bare `no` as `false`, which Compose rejects. The build writes a `false` back as `"no"`, but the quoted form means what it says everywhere. A job with no `restart` gets `unless-stopped` and runs again after every exit.

The build adds healthchecks only to the product's web and database services. A feature declares its own in `docker-compose.prod.yml`, where the scaffold leaves a `healthcheck` with its command marked `CHANGEME`. See [`product:build`](/cli/product/build) for the merge rules.

---

## Checking it

```bash
splent check:infra
```

```
  Isolation
  [OK] 1 feature stack(s) isolate per product
```

Every rule above is checked against the compose file **as written**, because `docker compose config` resolves `${ELASTICSEARCH_HOST_PORT}` to a number that looks hardcoded. None of these mistakes breaks a single product. They show up the first time two products of one line run together, as a random port or an intermittently wrong answer, which is why they need a check.

---

## Fixing a feature the check flags

1. Remove any `container_name`.
2. Replace literal host ports with `${<FEATURE>_HOST_PORT}` and add the default to `docker/.env.example`.
3. Add `name: ${SPLENT_NETWORK:-splent_network}` to the external network.
4. Move writable host paths to named volumes.
5. Run `splent check:infra` until the Isolation section is clean.

A named volume starts empty, and the old host path is left untouched. For a cache or an index, such as elasticsearch's, rebuild it rather than copy it. The `search` feature ships the command.

```bash
splent feature:search reindex
```
