---
layout: default
title: Product Release & Deploy
parent: SPLENT CLI
has_children: true
permalink: /cli/product/releasing
nav_order: 11
---

# Product Release & Deploy

These commands handle building, deploying, and releasing products. Use them to generate production Docker images, deploy with the production Compose file, and publish versioned releases to the forge (git.splent.io by default), PyPI, and the image registries the product lists (the forge's container registry by default).

Build compiles, deploy runs, release publishes. [Build, deploy and release](/foundations/build-deploy-release) explains the three with diagrams before you reach the reference below.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`product:build`](/cli/product/build) | Build deployment configuration |
| [`product:deploy`](/cli/product/deploy) | Deploy using the production Compose file |
| [`product:release`](/cli/product/release) | Bump version, tag, publish to the forge, PyPI and the image registries |

{: .note }
> `product:release` will refuse to proceed if any feature is in editable mode, in any of the three lists (`features`, `features_dev`, `features_prod`). All features must be pinned to a released version before releasing the product. Use `feature:release` followed by `feature:attach` to pin editable features first.
