---
layout: default
title: Env placeholders
parent: Foundations
permalink: /foundations/env-placeholders
nav_order: 8
---

# Env placeholders
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A feature's `.env` files can hold two placeholders, for values it cannot know until a product uses it. [`product:env --merge`](/cli/product/env) fills them in.

| Placeholder | Development | Production |
|-------------|-------------|------------|
| `__PRODUCT___web` | `<product>_web` | `<product>_web_deploy` |
| `__PRODUCT__` elsewhere | `<product>` | `<product>` |
| `__FEATURE_HOST_DIR__` | The host path of the feature | Removed. Mounts point at `deploy/features/<service>/` |

Plain settings and their defaults go in the feature's `pyproject.toml`. See [Feature settings](/foundations/feature-settings).

---

## Naming the product with `__PRODUCT__`
{: #__product__ }

```env
# the feature's docker/.env.example
PROXY_UPSTREAM_HOST=__PRODUCT___web
```

In a product named `my_first_app`, this becomes `PROXY_UPSTREAM_HOST=my_first_app_web`.

```
  product  resolved __PRODUCT__ in 1 variable(s) → my_first_app
```

Only values are replaced, never keys. The [port offset](/foundations/port-offset) is applied first. When your product's own env file sets the variable, the feature's value is ignored.

---

## Mounting feature files with `__FEATURE_HOST_DIR__`
{: #__feature_host_dir__ }

Use it to mount the feature's own files. It becomes the absolute path of the feature's directory on the host, editable or pinned, because the Docker daemon mounts host paths.

```env
# the feature's docker/.env.example
PROXY_FEATURE_HOST_DIR=__FEATURE_HOST_DIR__
```

```yaml
# the feature's docker-compose.dev.yml
volumes:
  - ${PROXY_FEATURE_HOST_DIR}/docker/nginx/templates/default.dev.conf.template:/etc/nginx/templates/default.conf.template:ro
```

After the merge it reads `/Users/dev/splent_workspace/splent_feature_proxy`, or the snapshot's path under `.splent_cache/`. It is written into the feature's own `docker/.env` too, so `docker compose` sees it. `SPLENT_HOST_PROJECT_DIR` tells the CLI where the workspace is on the host.

In production, `product:build` drops these variables, copies the feature's files into `deploy/features/<service>/`, and rewrites each mount to `${SPLENT_HOST_DEPLOY_DIR:-.}/features/<service>/<path>`.
