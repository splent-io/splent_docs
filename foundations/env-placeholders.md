---
layout: default
title: Env placeholders
parent: Foundations
permalink: /foundations/env-placeholders
nav_order: 8
---

# Env placeholders
{: .no_toc }

A feature's `.env` files can hold two placeholders that the CLI fills in when it merges them, `__PRODUCT__` and `__FEATURE_HOST_DIR__`. They cover values a feature cannot know until a product uses it, such as a container name or a host path. Plain settings and their defaults go in the feature's `pyproject.toml` instead, see [Feature settings](/foundations/feature-settings).
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Summary

| Placeholder | Development (`product:env --merge`) | Production (`product:build`, `product:env --merge --prod`) |
|-------------|-------------------------------------|------------------------------------------------------------|
| `__PRODUCT___web` | `<product>_web` | `<product>_web_deploy` |
| `__PRODUCT__` elsewhere | `<product>` | `<product>` |
| `__FEATURE_HOST_DIR__` | The host path of the feature's directory | Removed. Its bind mounts point at the copy in `deploy/features/<service>/` |

---

## `__PRODUCT__`

Replaced with the product's name (`SPLENT_APP`). A reverse-proxy feature, for instance, points at the product's web container.

```env
# Feature .env.example
PROXY_UPSTREAM_HOST=__PRODUCT___web
```

In a product named `my_first_app`, `product:env --merge` writes this.

```env
PROXY_UPSTREAM_HOST=my_first_app_web
```

- Only values are replaced, never keys.
- The [port offset](/foundations/port-offset) is applied first, then the placeholders.
- When the product's own env file sets the variable, the feature's value and its placeholder are ignored.
- The production web container is `<product>_web_deploy`, so in production `__PRODUCT___web` becomes `<product>_web_deploy` and any other `__PRODUCT__` the product name. `product:build` (for `deploy/.env.example`) and `product:env --merge --prod` (for `deploy/.env`) write through the same function.

The merge reports what it resolved.

```
  product  resolved __PRODUCT__ in 1 variable(s) → my_first_app
  ports    adjusted 4 feature port(s) (+591)
  merged   4 feature .env file(s) into product .env
```

---

## `__FEATURE_HOST_DIR__`

Replaced with the **host-side absolute path** of the feature's root directory. Compose runs in the CLI container, where paths start with `/workspace/`, but the Docker daemon runs on the host and mounts host paths. The placeholder resolves for editable features (workspace root) and pinned ones (`.splent_cache/`).

```env
# Feature .env.example
PROXY_FEATURE_HOST_DIR=__FEATURE_HOST_DIR__
```

After `product:env --merge` it reads like this.

```env
# Editable feature
PROXY_FEATURE_HOST_DIR=/Users/dev/splent_workspace/splent_feature_proxy

# Pinned feature
PROXY_FEATURE_HOST_DIR=/Users/dev/splent_workspace/.splent_cache/features/splent_io/splent_feature_proxy@v1.0.0
```

The feature's `docker-compose.dev.yml` mounts from it, so you can edit config templates live.

```yaml
volumes:
  - ${PROXY_FEATURE_HOST_DIR}/docker/nginx/templates/default.dev.conf.template:/etc/nginx/templates/default.conf.template:ro
```

- It is resolved per feature, and written into the feature's own `docker/.env` as well as the merged file, so `docker compose` reads it when it starts the feature's containers.
- `SPLENT_HOST_PROJECT_DIR` turns container paths into host paths. Without it the workspace path is used, which is right outside Docker.

In production, `product:build` removes every variable containing `FEATURE_HOST_DIR` from `deploy/.env.example`, copies the feature's files into `deploy/features/<service>/` and rewrites each mount to `${SPLENT_HOST_DEPLOY_DIR:-.}/features/<service>/<path>`, so the bundle never carries the absolute path of the machine that built it. Unset, `.` resolves against the compose file, which is `deploy/` on any host that runs Compose natively. Only `product:deploy` and `product:down`, run from the CLI container, set `SPLENT_HOST_DEPLOY_DIR` to the host path of `<product>/deploy`. A feature that ships a `Dockerfile.prod` can bake its files into the image and mount nothing.

---

## Related

- [`product:env --merge`](/cli/product/env). The command that resolves placeholders
- [Port offset](/foundations/port-offset). The other adjustment made during the merge
