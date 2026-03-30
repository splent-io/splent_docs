---
layout: default
title: Product Release & Deploy
parent: SPLENT CLI
has_children: true
permalink: /cli/product/releasing
nav_order: 11
---

# Product Release & Deploy

These commands handle building, deploying, and releasing products. Use them to generate production Docker images, deploy with the production Compose file, and publish versioned releases to GitHub, PyPI, or DockerHub.

---

## Command reference

| Command | Description |
|---------|-------------|
| [`product:build`](/cli/product/build) | Build deployment configuration |
| [`product:deploy`](/cli/product/deploy) | Deploy using the production Compose file |
| [`product:release`](/cli/product/release) | Bump version, tag, publish to GitHub/PyPI/DockerHub |
