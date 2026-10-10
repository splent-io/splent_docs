---
layout: default
title: Env placeholders
parent: Foundations
permalink: /foundations/env-placeholders
nav_order: 8
---

# Env placeholders
{: .no_toc }

Features can use placeholders in their `.env` files that get resolved automatically during `product:env --merge`. This keeps features generic and decoupled from any specific product.
{: .fs-4 .fw-300 }

{: .note }
> Placeholders are for values a feature cannot know until a product uses it, like a container name. For plain settings and their defaults, see [feature settings](/foundations/feature-settings). A feature declares those in its `pyproject.toml`, whether or not it ships a `docker/` directory.

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## `__PRODUCT__`

Replaced with the active product name (`SPLENT_APP`).

### Use case

A feature that needs to reference a product-specific Docker service name. For example, an nginx reverse proxy that must point to the product's web container.

```env
# Feature .env.example
NGINX_UPSTREAM_HOST=__PRODUCT___web
```

This is the result after `product:env --merge` in a product named `my_first_app`.

```env
NGINX_UPSTREAM_HOST=my_first_app_web
```

### Rules

- The replacement happens during `product:env --merge`, after feature `.env` files are loaded but before the final merged `.env` is written.
- It applies to **values only**, not keys.
- It works in combination with [port offset](/foundations/port-offset). Ports are adjusted first, then placeholders are resolved.
- If the product `.env` already defines the variable, the feature value (and its placeholder) is ignored. Product values always take precedence.
- In production (`product:build` and `product:env --merge --prod`) the replacement happens too, with one difference. The dev web container is `<product>_web` and the production one is `<product>_web_deploy`, so `__PRODUCT___web` becomes `<product>_web_deploy` and any other `__PRODUCT__` becomes the product name. Both commands write the production env file (`deploy/.env.example` for the build, `deploy/.env` for the merge) through the same function. Before CLI 1.29.0 the `--prod` merge replaced the plain name only and wrote the development container's name.

### Merge output

The CLI reports resolved placeholders.

```
  product  resolved __PRODUCT__ in 1 variable(s) → my_first_app
  ports    adjusted 4 feature port(s) (+591)
  merged   4 feature .env file(s) into product .env
```

---

## `__FEATURE_HOST_DIR__`

Replaced with the **host-side absolute path** to the feature's root directory.

### Why it exists

Docker Compose runs inside the CLI container where paths start with `/workspace/...`. But the Docker daemon runs on the host, so volume mounts need host paths. `__FEATURE_HOST_DIR__` bridges this gap and resolves correctly for both editable features (workspace root) and pinned features (`.splent_cache/`).

### Use case

A feature that needs to mount local files into its Docker container. For example, nginx mounting its config templates.

```env
# Feature .env.example
NGINX_FEATURE_HOST_DIR=__FEATURE_HOST_DIR__
```

This is the result after `product:env --merge`.

```env
# Editable feature
NGINX_FEATURE_HOST_DIR=/Users/dev/splent_workspace/splent_feature_nginx

# Pinned feature
NGINX_FEATURE_HOST_DIR=/Users/dev/splent_workspace/.splent_cache/features/splent_io/splent_feature_nginx@v1.0.0
```

Then the variable is used in the feature's `docker-compose.dev.yml`.

```yaml
volumes:
  - ${NGINX_FEATURE_HOST_DIR}/docker/nginx/templates/default.dev.conf.template:/etc/nginx/templates/default.conf.template:ro
```

### Rules

- Resolved **per feature** during merge. Each feature's `.env` gets its own correct path. The placeholder is replaced directly in the feature's `docker/.env` file (not just the merged output) so that `docker compose` can read it when launching the feature's containers.
- Uses `SPLENT_HOST_PROJECT_DIR` to convert container paths to host paths.
- If `SPLENT_HOST_PROJECT_DIR` is not set, falls back to the workspace path (works when running outside Docker).

### Dev vs Prod

- **Dev** (`product:env --merge`). Resolved to the host-side feature path. Used for bind mounts so you can edit config templates live.
- **Prod** (`product:build`). Variables containing `FEATURE_HOST_DIR` are **removed** from `deploy/.env.example`. The bind mounts that used them do not disappear. `product:build` copies the feature's supporting files into the deploy bundle, `deploy/features/<service>/`, and rewrites each mount to `${SPLENT_HOST_DEPLOY_DIR:-.}/features/<service>/<path>`, so the versioned bundle never carries the absolute path of the machine that built it. With the variable unset, Compose resolves `.` against the compose file, which is `deploy/` on any host that runs Compose natively. Only `product:deploy` and `product:down`, run from inside the CLI container, set `SPLENT_HOST_DEPLOY_DIR`, to the host path of `<product>/deploy`, because there the compose file lives under `/workspace/` while the daemon mounts host paths. A feature that ships a `Dockerfile.prod` can bake its files into the image instead and mount nothing.

---

## Related

- [`product:env --merge`](/cli/product/env). The CLI command that resolves placeholders
- [Port offset](/foundations/port-offset). The other automatic adjustment during merge
