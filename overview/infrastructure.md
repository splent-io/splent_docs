---
layout: default
title: Infrastructure
parent: SPLENT overview
permalink: /overview/infrastructure
nav_order: 5
---

# Infrastructure
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

The infrastructure layer is the containers the product runs in, a development stack on your machine or a production stack from its deploy bundle. The product's `docker/` files define them, and a feature with a server of its own, such as Redis, brings its Compose file.

## Development

[`product:derive --dev`](/cli/product/derive) builds and starts these containers.

- The web container, with your editable features mounted and Flask's development server.
- The database.
- A stack for each feature that ships a server.

Each product gets its own host ports, so two products run side by side.

## Production

[`product:build`](/cli/product/build) writes the deploy bundle `deploy/` and builds the production image, with every feature installed at its pinned version. [`product:deploy`](/cli/product/deploy) runs the bundle on this machine. A server needs only Git and Docker.

```bash
git clone <the product's repository> && cd <product>/deploy
cp .env.example .env      # then fill in the required values
docker compose up -d
```

## See also

- [Build, deploy and release](/foundations/build-deploy-release)
- [Features that run a server](/foundations/feature-docker-services)
