---
layout: default
title: Product Release & Deploy
parent: SPLENT CLI
has_children: true
permalink: /cli/product/releasing
nav_order: 11
---

# Product Release & Deploy

`product:build` prepares a product for production, `product:deploy` runs it, and `product:release` publishes a version to the forge, PyPI and the image registries. [Build, deploy and release](/foundations/build-deploy-release) explains how the three fit together.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`product:build`](/cli/product/build) | Write the deploy bundle and build the production image |
| [`product:deploy`](/cli/product/deploy) | Run the deploy bundle on this machine |
| [`product:release`](/cli/product/release) | Bump the version, tag, and publish to the forge, PyPI and the image registries |

{: .note }
> `product:release` refuses a product with an editable feature in `features`, `features_dev` or `features_prod`. Pin each one first with `feature:release` and `feature:attach`.
