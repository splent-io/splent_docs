---
layout: default
title: Port offset
parent: Foundations
permalink: /foundations/port-offset
nav_order: 7
---

# Port offset
{: .no_toc }

SPLENT automatically adjusts feature port numbers per product so you can run multiple products on the same host without collisions.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Why it exists

Every infrastructure feature declares host ports in its `.env.example` (e.g. `REDIS_HOST_PORT=6380`, `PMA_HOST_PORT=8081`). If two products use the same features, their ports would collide. The port offset solves this by shifting every feature port by a deterministic, product-specific amount.

---

## How it works

Two commands apply the offset, and they share the code that does it. `product:env --merge` applies it when it writes the product's `docker/.env` (or `docker/.env.deploy` with `--prod`), and `product:build` applies it when it writes `docker/.env.deploy.example`. Each does the following.

1. Scans the features' defaults, collected from every feature's env file and every feature's `[tool.splent.config]`, for variables that look like port declarations (a numeric value and a name ending in `_HOST_PORT` or containing `_PORT_ONE` or `_PORT_TWO`).
2. Computes a **deterministic offset** from the product name.

   ```python
   offset = crc32(product_name.encode("utf-8")) % 1000
   ```

3. Adds the offset to each detected port value.
4. Lays the product's own values on top. A key the product sets itself keeps the product's value, which never gets the offset.
5. Writes the result, `docker/.env` for the merge in development or `docker/.env.deploy.example` for the build.

The offset is stable. The same product name always produces the same offset, so ports don't change between runs.

---

## Example

For a product named `my_first_app` (offset `591`), the adjustments look like this.

| Feature | Variable | Base port | Adjusted port |
|---------|----------|-----------|---------------|
| Redis | `REDIS_HOST_PORT` | 6380 | 6971 |
| phpMyAdmin | `PMA_HOST_PORT` | 8081 | 8672 |
| Mailhog SMTP | `MAILHOG_SMTP_HOST_PORT` | 1025 | 1616 |
| Mailhog UI | `MAILHOG_UI_HOST_PORT` | 8025 | 8616 |

The merge output confirms adjustments.

```
  ports    adjusted 4 feature port(s) (+591)
  merged   4 feature .env file(s) into product .env
```

---

## What is and isn't adjusted

{: .important }
> Only **feature** port variables are adjusted. Product-level ports (like the web server port in `docker-compose.dev.yml`) are never touched.

Three rules apply.
- Variables with a numeric value whose name ends in `_HOST_PORT` or contains `_PORT_ONE` or `_PORT_TWO` are adjusted.
- A port the product sets itself, in its env file or in its `[tool.splent.config]`, is used as written and never offset. Product values take precedence.
- The offset applies in `product:env --merge` and in `product:build`, to the output they write. Base values in each feature's `.env.example` are never modified.

---

## Implications for feature authors

When creating a new infrastructure feature with Docker services, follow these steps.

1. Use an `_HOST_PORT` suffix for your port variable (e.g. `NGINX_HTTP_HOST_PORT=80`).
2. Pick a sensible base value that doesn't overlap with common system ports.
3. Reference the variable in your `docker-compose.yml`.

   ```yaml
   ports:
     - "${NGINX_HTTP_HOST_PORT}:80"
   ```

4. The offset mechanism handles the rest, with no extra code needed.

The offset only means anything because each product runs its own instance of
the feature's stack, since a port of one's own presupposes a container of one's own
to publish it. That is the other half of the same rule, and it comes with
three more conditions on the compose file.

---

## Related

- [Features that run a server](/foundations/feature-docker-services). The rest of the rule this offset is part of
- [`product:env --merge`](/cli/product/env). The CLI command that triggers port adjustment
- [`product:build`](/cli/product/build). Applies the same offset to the deploy template
- [Feature anatomy](/foundations/feature-anatomy). How features declare Docker infrastructure
