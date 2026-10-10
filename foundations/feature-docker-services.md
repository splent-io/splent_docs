---
layout: default
title: Features that run a server
parent: Foundations
permalink: /foundations/feature-docker-services
nav_order: 9
---

# Features that run a server
{: .no_toc }

Some features need more than Python. A search feature needs a search node, a
session feature needs Redis, a reverse proxy feature needs nginx. A feature
says so by shipping a top-level `docker/` directory, and from then on every
product that installs it gets **its own instance** of that stack.

{: .fs-6 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## The rule

> One product, one instance. Two products of the same line must be able to run
> at the same time, on the same machine, without knowing about each other.

That is not a nicety. A product line exists to produce several products from
one set of features, so two of them running side by side is the ordinary case,
not an exotic one. Everything below is what it takes for that to hold.

The CLI does its half automatically. What a feature has to do is keep four
rules in its compose files, and `check:infra` reports every one of them.

---

## What a feature ships

```
splent_feature_elasticsearch/
└── docker/
    ├── docker-compose.dev.yml     the stack in development
    ├── docker-compose.prod.yml    the stack in production
    └── .env.example               its defaults, per variable
```

`splent feature:create <org>/<name> --docker` scaffolds all three with the
rules already applied and every value to fill in marked `CHANGEME`.

### 1. The service is named after the package

```yaml
services:
  splent_feature_elasticsearch:      # not "elasticsearch", not "es"
```

On the network this name is the hostname other containers reach the service
by, and it is what the feature's own configuration points at
(`ELASTICSEARCH_URL=http://splent_feature_elasticsearch:9200`). Shortening it
means every product has to know the short name too.

### 2. No `container_name`

Compose prefixes the names it derives with the project name, which is per
product. It does **not** prefix a `container_name` you write yourself, so the
second product to start collides with the first and Docker refuses.

### 3. Every published port comes from a `*_HOST_PORT` variable

```yaml
    ports:
      - "${ELASTICSEARCH_HOST_PORT}:9200"
```

`product:env --merge` gives each product a different value for it, offsetting
the feature's default by `zlib.crc32(<product>) % 1000`. See
[Port offset]({{ site.baseurl }}/foundations/port-offset). A literal number
defeats that and the second product dies with *port is already allocated*.

The container side stays fixed, since nothing outside the network reaches it.

The variable **must** have a default in `docker/.env.example`. Compose does
not treat an unset variable in a port mapping as an error; it publishes on a
random host port instead. The stack comes up, reports success, and listens
where nobody can predict, which is the exact failure the offset exists to
prevent, arrived at silently.

### 4. Data goes in a named volume

```yaml
    volumes:
      - elasticsearch_data:/usr/share/elasticsearch/data
volumes:
  elasticsearch_data:
```

Compose prefixes a named volume with the project name, so each product keeps
its own data. A host path is not prefixed, and every product would write into
the same directory. Mounting a host path **read-only** is fine, and is how a
feature ships configuration files.

---

## What the CLI does

### A project name per product

`product:up` runs each feature's stack as a Compose project named after the
product and the feature.

```
egc_wiki_splent_io_splent_feature_elasticsearch_dev
```

The pinned version is deliberately not part of the name. It was at first, and
Compose derives volume names from the project name, so every bump of a feature
started a fresh stack with an empty volume and left the old data stranded under
the previous name. Releasing elasticsearch v0.1.1, whose only change was a
comment, wiped a search index of 1246 documents. A version that genuinely
cannot reuse its predecessor's volume, such as a major engine upgrade with an
incompatible on-disk format, is a migration the feature has to describe, not
something a patch release should cause by accident. `product:down`,
`product:restart`, `product:clean`, `product:containers` and `feature:install`
all derive the same name, so no command can address a stack another one
started.

In production there is no separate stack. `product:build` merges every
feature's compose fragment into the product's deploy bundle,
`deploy/docker-compose.yml`, which names its project `<product>_deploy`.
`product:deploy` runs it, and so does `docker compose up -d` on a host that
only cloned the product. `product:down --prod` stops that same project. A
feature service that builds its own image gets its build context copied to
`deploy/features/<service>/`, and a file it bind-mounts is copied there too
and mounted from `${SPLENT_HOST_DEPLOY_DIR:-.}/features/<service>/`, so the
bundle needs nothing outside `deploy/`.

Port checks know their own stacks. `product:derive` and `check:infra` look
for running containers that already hold a declared host port, and leave out
the containers of the product's own projects (its main stack and each
feature stack), since those are exactly the containers meant to hold them.

### A network per product

A project name of its own gives each product its own containers. It does not
give them their own **names**. Compose puts every container on the network
under a DNS alias equal to its service name, so on one shared network two
products running the same feature publish the same alias, and Docker's
resolver answers with both addresses in arbitrary order.

This was measured on two wikis of one line, from one product's web container.

```
$ for i in 1 2 3 4 5 6; do getent ahostsv4 splent_feature_elasticsearch; done
172.18.0.4   ← this product's node
172.18.0.5   ← the other product's node
172.18.0.4
172.18.0.4
172.18.0.4
172.18.0.5
```

Two lookups in six went to the wrong node, which has none of this product's
indices. So each product gets a network of its own, named after it.

```yaml
networks:
  splent_network:
    external: true
    name: ${SPLENT_NETWORK:-splent_network}
```

The key stays `splent_network`, so nothing that references it changes. What
changes is the network it resolves to. `product:env --merge` writes
`SPLENT_NETWORK=<product>_network` into the product's merged env, and
`product:up` creates the network before the first container starts. The
fallback keeps a product written before this rule working unchanged.

It also ends an access nobody intended. Every product's database used to sit
on the shared network under a name any other product's code could resolve.

The deploy bundle goes one step further. It drops every network a compose file
declares `external`, this one included, and its services meet on the
network Compose creates for the `<product>_deploy` project,
`<product>_deploy_default`. A host creates nothing beforehand, and a
production deployment never shares a network with the development stack of
the same product on the same machine. The CLI joins that network when it
builds the production app.

### The env file it reads

A feature's compose file sits in the feature's directory, so Compose would
read the **feature's** `.env` and never see the product's values. Every
command therefore passes `--env-file` explicitly, pointing at the merged file
for the environment in play, `docker/.env` in development and
`deploy/.env` in production. In the deploy bundle every service's
`env_file` is that same `deploy/.env`.

### Restart and health in production

In production, `product:build` gives every service of the merged deploy
compose that does not say how it restarts `restart: unless-stopped`, so a
feature's server comes back after a reboot or a crash like the app does. The
scaffolded `docker-compose.prod.yml` of a feature says `restart: always`,
which it keeps.

A service that runs once and exits, an init or migration job, has to say so.

```yaml
  splent_feature_search_init:
    image: CHANGEME:latest
    restart: "no"
```

Quote the `"no"`. YAML reads a bare `no` as `false`, which Compose rejects.
The build writes a `false` back as `"no"`, so the job still does not restart,
but the quoted form is the one that means what it says everywhere. A job with
no `restart` at all would get `unless-stopped` and run again after every exit.
A service that declares a `deploy.restart_policy` keeps it.

The build adds healthchecks only to the product's web and database services.
A feature declares its own in its `docker-compose.prod.yml`, where the
scaffold leaves a `healthcheck` with its command marked `CHANGEME`. See
[`product:build`](/cli/product/build) for the merge rules.

---

## Checking it

```bash
splent check:infra
```

```
  Isolation
  [OK] 1 feature stack(s) isolate per product
```

Every rule above is reported here, against the compose file **as written**.
`docker compose config` resolves `${ELASTICSEARCH_HOST_PORT}` to a number,
which is indistinguishable from a hardcoded one, so the check that matters
most can only be made before substitution.

None of these break a single product, which is why they need a check rather
than a test run. They break the first time two products of one line come up
together, and by then the symptom is a random port or an intermittently wrong
answer rather than an error.

---

## Migrating a feature that predates the rule

1. Remove any `container_name`.
2. Replace literal host ports with `${<FEATURE>_HOST_PORT}` and add the
   default to `docker/.env.example`.
3. Add `name: ${SPLENT_NETWORK:-splent_network}` to the external network.
4. Move writable host paths to named volumes.
5. `splent check:infra` until the Isolation section is clean.

The first `product:up` afterwards creates a **new, empty** volume, because the
volume name now carries the product's name. The old shared volume is left
untouched; nothing deletes it. For a feature holding a cache or an index, such
as elasticsearch, rebuild it rather than migrate it. The `search` feature
ships the command.

```bash
splent feature:search reindex
```

Containers left running under the old shared project keep the ports and the
service alias the new stack wants. `product:up`, `product:down` and
`product:containers` report them with the command that removes them.
