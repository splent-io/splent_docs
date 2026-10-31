---
layout: default
title: Port offset
parent: Foundations
permalink: /foundations/port-offset
nav_order: 7
---

# Port offset
{: .no_toc }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Introduction

Every product shifts the host ports of its features by an amount derived from its name, so several products run on one machine without collisions. The shift is the same on every run, so your ports never move.

```
  ports    adjusted 4 feature port(s) (+591)
```

That is `product:env --merge` in `my_first_app`, whose offset is 591.

---

## How the offset is applied
{: #how-it-works }

<figure class="splent-figure">
<svg viewBox="0 0 760 212" role="img" aria-labelledby="po-fig-title">
  <title id="po-fig-title">One feature default, a different host port per product</title>
  <defs>
    <marker id="po-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="56" width="230" height="100" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <text x="36" y="82" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">splent_feature_cache</text>
  <text x="36" y="112" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">REDIS_HOST_PORT=6380</text>
  <text x="36" y="138" font-size="12" fill="var(--fg-muted)">the feature's default</text>

  <path d="M 252 96 C 330 96, 380 58, 476 58" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#po-arrow)"/>
  <path d="M 252 116 C 330 116, 380 154, 476 154" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#po-arrow)"/>
  <text x="364" y="110" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">+ crc32(product) % 1000</text>

  <rect x="480" y="16" width="260" height="84" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="496" y="42" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">my_first_app</text>
  <text x="496" y="76" font-size="14" fill="var(--fg)">6380 + 591 = <tspan font-weight="700" fill="var(--fg-strong)">6971</tspan></text>

  <rect x="480" y="112" width="260" height="84" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="496" y="138" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">my_shop</text>
  <text x="496" y="172" font-size="14" fill="var(--fg)">6380 + 702 = <tspan font-weight="700" fill="var(--fg-strong)">7082</tspan></text>
</svg>
<figcaption>Both products run Redis at once, each on its own host port. A port the product sets itself is used as written.</figcaption>
</figure>

```python
offset = crc32(product_name.encode("utf-8")) % 1000
```

`product:env --merge` and `product:build` add the offset to every feature port, a numeric variable whose name ends in `_HOST_PORT` or contains `_PORT_ONE` or `_PORT_TWO`. A port your product sets itself, in its env file or its `[tool.splent.config]`, is used as written. The features' own files and your product's ports, such as the web server's, are never touched.

| Server | Variable | Base port | In `my_first_app` |
|--------|----------|-----------|-------------------|
| A cache | `REDIS_HOST_PORT` | 6380 | 6971 |
| A database UI | `DBUI_HOST_PORT` | 8081 | 8672 |
| A mail catcher, SMTP | `MAILCATCHER_SMTP_HOST_PORT` | 1025 | 1616 |
| A mail catcher, web UI | `MAILCATCHER_UI_HOST_PORT` | 8025 | 8616 |

---

## Declaring a port in your feature
{: #for-feature-authors }

Name the variable with a `_HOST_PORT` suffix, give it a base value away from common system ports in `docker/.env.example`, and use it in the compose file.

```env
PROXY_HTTP_HOST_PORT=8088
```

```yaml
ports:
  - "${PROXY_HTTP_HOST_PORT}:80"
```

[Features that run a server](/foundations/feature-docker-services) has the rest of the rules.

---

## See also

- [`product:env --merge`](/cli/product/env) and [`product:build`](/cli/product/build), which apply the offset
