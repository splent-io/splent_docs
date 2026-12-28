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

`check:images` lists the images your selected product would deploy by a tag or `latest` instead of a digest. A tag can be moved by its publisher, so the same commit may deploy a different image next month. A digest (`@sha256:...`) always names the same one.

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

With nothing floating it ends with `Every image is pinned by digest`. It exits 0, or 1 with `--strict` when any image floats.

---

## Pinning an image

Write the version and its digest.

```yaml
services:
  redis:
    image: redis:7.4.12@sha256:<digest>
```

- Pin the `FROM` lines of a Dockerfile the same way.
- A service that builds its own image and also names it needs `pull_policy: build`, or Compose may pull that name from a registry.
- For an image of a feature, a newer release often pins it already. [`feature:outdated`](/cli/feature/outdated) shows it and [`product:upgrade`](/cli/product/upgrade) takes it.

---

## In releases and CI

[`feature:release`](/cli/feature/release) and [`product:release`](/cli/product/release) print the same warning and go on. The validate job of `splent-validate.yml` runs `splent check:images --strict` with `continue-on-error`, so the step is marked failed and the job goes on. Add the step to an existing workflow with [`product:sync-template --ci`](/cli/product/sync-template#continuous-integration).

---

## Reference

It needs a selected product (`SPLENT_APP`).

| Option | Description |
|--------|-------------|
| `--env prod\|dev` | The build whose compose files are read, `prod` by default |
| `--strict` | Exit 1 when any image floats |

### Where it looks

| Place | What is read |
|-------|--------------|
| The product | `docker/docker-compose.<env>.yml`, else `docker/docker-compose.yml`. Its own web image is left out |
| Each feature declared for that environment | The same file in the `docker/` of the copy the product runs, pinned or editable |

- A service that builds its image is judged by the `FROM` and `COPY --from` images of its Dockerfile.
- A reference with a variable (`${...}`) is not judged.
- A feature with no local copy is not read, and the output says so. Run [`splent product:resolve`](/cli/product/resolve) first.
