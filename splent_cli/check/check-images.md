---
layout: default
title: check:images
parent: Check
grand_parent: SPLENT CLI
permalink: /cli/check/images
nav_order: 13
---

# check:images
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`check:images` lists the images your selected product would deploy by a tag or `latest` instead of a digest. A tag is a name its publisher can move, so `redis:7.4` or `nginx:latest` can be other bytes next month, from the same commit. Only a digest (`@sha256:...`) names fixed bytes.

```bash
splent check:images
```

```
  check:images  my_first_app (prod)
  ------------------------------------------------------------
  splent_feature_cache@v1.5.7
    splent_feature_cache: redis:7.4 (tag 7.4 without a digest)
  splent_feature_proxy@v1.2.0
    splent_feature_proxy: builds splent/splent_feature_proxy:latest here but Compose may pull that name from a registry first (add pull_policy: build)
    splent_feature_proxy: Dockerfile.prod pulls nginx:1.27 (tag 1.27 without a digest)

  3 image(s) can be different bytes on every pull
    Pin each one by version and digest (name:1.2.3@sha256:...). For an
    image of a feature, run splent feature:outdated first: a newer
    release may pin it already.
```

Each image is listed under the product or the feature it comes from. When a feature's is the one floating, a newer release of the feature often pins it already: [`feature:outdated`](/cli/feature/outdated) shows it and [`product:upgrade`](/cli/product/upgrade) takes it. With nothing floating it ends with `Every image is pinned by digest`.

It exits 0. With `--strict` it exits 1 when any image floats.

---

## Pinning an image

Write the version and its digest, both:

```yaml
services:
  redis:
    image: redis:7.4.12@sha256:<digest>
```

The tag stays for whoever reads the file, the digest is what Docker pulls. A service that builds its own image and also names it needs `pull_policy: build`, so Compose builds it instead of pulling that name from a registry. The `FROM` lines of its Dockerfile are pinned the same way.

---

## In releases and CI

[`feature:release`](/cli/feature/release) and [`product:release`](/cli/product/release) say the same before they change anything, and go on. The validate job of `splent-validate.yml` runs `splent check:images --strict` with `continue-on-error`, so the step is marked failed and the job goes on (see [Continuous integration](/foundations/continuous-delivery#continuous-integration)). An existing workflow gets the step with [`product:sync-template --ci`](/cli/product/sync-template#continuous-integration).

---

## Reference

| Option | Description |
|--------|-------------|
| `--env prod\|dev` | The build whose compose files are read, `prod` by default |
| `--strict` | Exit 1 when any image floats |

### Where it looks

| Place | What is read |
|-------|--------------|
| The product | `docker/docker-compose.<env>.yml`, else `docker/docker-compose.yml`. Its own web image is left out, the deploy bundle runs `${SPLENT_IMAGE:-...}` in its place |
| Each feature the product declares for that environment | The same file in the `docker/` of the copy the product runs, the release it pins or the working copy of an editable one |

Files are read as written, before Compose substitutes variables, and a reference that still has one (`${...}`) is not judged. A service that builds its image is judged by the `FROM` and `COPY --from` images of its Dockerfile. A feature with no local copy is not read and the output says so. Run [`splent product:resolve`](/cli/product/resolve) first.

It needs a selected product (`SPLENT_APP`).
