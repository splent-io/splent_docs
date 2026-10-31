---
layout: default
title: product:derive
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/derive
nav_order: 7
---

# product:derive
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`product:derive` takes your product from its configuration to a running app in one command. It checks that the configuration is valid, then resolves, configures, builds and starts it, in development or in production. A product that fails the checks is never derived.

```bash
splent product:derive --dev
```

```
  Deriving my_first_app (dev)

  validate UVL configuration is satisfiable
  contract no conflicts detected
  refiners no collisions detected (0 refiners)
  ports    no conflicts detected

  sync     resolving feature symlinks...
  ...
  env      generating .env files
  env      merging .env files
  up       starting containers
  run      launching application
  ...

  Product:  my_first_app
  Env:      dev
  Port:     5591 -> 5000

  URL: http://localhost:5591

  my_first_app (dev) derived successfully.
```

The first run takes several minutes, since it builds the web image, pulls MariaDB, installs every feature and runs the migrations. Later runs reuse Docker's cache.

---

## How a derivation runs

<figure class="splent-figure">
<svg viewBox="0 0 760 282" role="img" aria-labelledby="pdv-fig-title">
  <title id="pdv-fig-title">The pre-flight checks, then the dev or the prod pipeline</title>
  <defs>
    <marker id="pdv-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PRE-FLIGHT</text>
  <rect x="20" y="38" width="165" height="230" rx="12" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <g font-size="12.5" fill="var(--fg-strong)">
    <text x="34" y="66">pyproject sanity</text>
    <text x="34" y="96">SAT on the model</text>
    <text x="34" y="126">contracts, refiners</text>
    <text x="34" y="156">params, frontend</text>
    <text x="34" y="192">feature readiness</text>
    <text x="34" y="246">ports</text>
  </g>
  <text x="34" y="209" font-size="11" fill="var(--fg-muted)">with --prod only</text>

  <path d="M 187 153 H 199 V 70 H 211" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>
  <path d="M 187 153 H 199 V 220 H 211" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>

  <text x="215" y="26" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">WITH --dev</text>
  <g text-anchor="middle">
    <rect x="215" y="38" width="95" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="262" y="66" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">resolve</text>
    <text x="262" y="86" font-size="11" fill="var(--fg-muted)">link features</text>
    <rect x="324" y="38" width="95" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="371" y="66" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">env</text>
    <text x="371" y="86" font-size="11" fill="var(--fg-muted)">write the .env</text>
    <rect x="433" y="38" width="95" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="480" y="66" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">up</text>
    <text x="480" y="86" font-size="11" fill="var(--fg-muted)">start stacks</text>
    <rect x="542" y="38" width="95" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="589" y="66" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">run</text>
    <text x="589" y="86" font-size="11" fill="var(--fg-muted)">entrypoint</text>
    <rect x="651" y="38" width="95" height="64" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="698" y="66" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">port</text>
    <text x="698" y="86" font-size="11" fill="var(--fg-muted)">print the URL</text>
  </g>
  <line x1="312" y1="70" x2="321" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>
  <line x1="421" y1="70" x2="430" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>
  <line x1="530" y1="70" x2="539" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>
  <line x1="639" y1="70" x2="648" y2="70" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>

  <text x="215" y="176" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">WITH --prod</text>
  <g text-anchor="middle">
    <rect x="215" y="188" width="168" height="64" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="299" y="216" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">resolve --prod</text>
    <text x="299" y="236" font-size="11" fill="var(--fg-muted)">the pinned releases</text>
    <rect x="397" y="188" width="168" height="64" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="481" y="216" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">build</text>
    <text x="481" y="236" font-size="11" fill="var(--fg-muted)">bundle and image</text>
    <rect x="579" y="188" width="168" height="64" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="663" y="216" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">deploy</text>
    <text x="663" y="236" font-size="11" fill="var(--fg-muted)">the image just built</text>
  </g>
  <line x1="385" y1="220" x2="393" y2="220" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>
  <line x1="567" y1="220" x2="575" y2="220" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#pdv-arrow)"/>
</svg>
<figcaption>Each box on the right is a product command. A failed check or step stops the derivation.</figcaption>
</figure>

| Step | `--dev` | `--prod` |
|------|---------|----------|
| 1 | `product:resolve --dev --strict` links the base and `features_dev` features | `product:resolve --prod --strict` clones the pinned releases into the cache and links them |
| 2 | `product:env --generate --all --dev` writes the `.env` files | [`product:build`](/cli/product/build) writes the bundle and builds the image |
| 3 | `product:env --merge --dev` merges them into the product's `.env` | [`product:deploy --image <product>:latest`](/cli/product/deploy#running-a-published-image) starts production on that image |
| 4 | `product:up --dev` starts every stack | |
| 5 | `product:run --dev` runs the entrypoint | |
| 6 | `product:port` prints the URL | |

A failed step prints `Derivation stopped: <command> failed.` and exits with that step's code. You can also run each step on its own.

---

## Deriving for production

```bash
splent product:derive --prod
```

This rehearses a production deployment on your machine. It deploys the image the build just made, even when `deploy/.env` names a published one.

---

## Pre-flight checks
{: #pre-flight-checks }

| Check | What it checks | Runs |
|-------|----------------|------|
| pyproject sanity | No feature twice across `features`, `features_dev` and `features_prod`, and an SPL model that can be found. A failure skips the other checks | Always |
| SAT | The selection of the mode satisfies the UVL model | Always |
| Contracts and refiners | No error-level collision between the features' contracts, and the product part of the [refinement phase](/cli/product/validate#phase-4-refinement) | Always |
| Parameters and frontend | The errors of phases 6 and 7 of `product:validate` | Always |
| Feature readiness | Every prod feature is versioned, and on PyPI or tagged on the forge | `--prod` |

Errors stop the derivation. Warnings do not. Run [`product:validate`](/cli/product/validate) to see the same checks in full without deriving.

```
  validate UVL configuration is NOT satisfiable
           run 'splent product:validate' to inspect

  Pre-flight checks failed. Fix the issues above before deriving.
```

---

## Deriving past a failed pre-flight
{: #deriving-past-a-failed-pre-flight }

```bash
splent product:derive --dev --skip-validate
```

Use it to try a selection your line's model does not allow yet, before you publish the new model. The checks still run and print their findings, then a warning says the product is not valid as it stands, and the pipeline goes on.

```
  WARNING  --skip-validate: the checks above failed and the derivation goes on.
           my_product is NOT a valid product of its line as it stands. Development only:
           fix the selection or publish the model before any release, as its CI will refuse it.
```

The port check still stops it. `--prod --skip-validate` is refused, since a production derivation is always a valid product. Check the new model with [`product:validate --model`](/cli/product/validate#a-candidate-pyproject-or-model) and publish it before any release.

---

## Freeing a busy port
{: #port-check }

When a port is taken by another container, the command lists the containers that block it, tags each as `dev` or `prod`, and offers to stop and remove them. Declining stops the derivation.

```
  ports    1 conflict(s) found:
           port  5591 <- my_first_app/my_first_app_web  (blocked by: my_first_app_web_deploy (prod))
           run 'splent product:down --prod' to stop the production deployment first

  Stop and remove the conflicting containers? [y/N]:
```

Your product's own containers never count as a conflict, so you can derive again a product that is running or was derived halfway.

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `--dev` | Derive for development |
| `--prod` | Derive for production |
| `--skip-validate` | With `--dev` only, derive although the pre-flight checks fail |

`--dev` or `--prod` is required.

### Ports checked

| Mode | Ports read from | Not a conflict |
|------|-----------------|----------------|
| `--dev` | The compose files of the product and its features, with the product's `.env` | The product's `<product>_dev` project and its feature projects |
| `--prod` | `deploy/docker-compose.yml` with `deploy/.env`, or `docker/docker-compose.prod.yml` before the bundle exists | The product's `<product>_deploy` project |

With neither compose file, the check prints `ports    no compose file yet, product:build will generate it` and moves on.

### Pre-flight messages

| Message | Meaning |
|---------|---------|
| `pyproject duplicate '<feature>': ...` | A feature is listed twice |
| `pyproject SPL '<name>' has no model available` | The model is not on disk and cannot be fetched. See [`spl:pin`](/cli/spl/pin) |
| `contract [<field>] <message>` | Two features' contracts collide |
| `refiners [<code>] <message>` | Two refiners collide, with what to do |
| `params   <error>` | A value does not fit its feature's schema |
| `frontend [<code>] <message>` | A bundle does not fit the page |
| `refiners not checked, no local copy of <names>` | A warning. The derivation goes on |
| `<check> crashed: <error>` | The checker failed, and the derivation stops |

---

## Requirements

- A selected product (`SPLENT_APP`) with `pyproject.toml` and a `docker/` directory.
- Docker.
- The product's SPL model, in a working copy, in the cache, or pinned by DOI in `[tool.splent.spl_model]` so the pre-flight can download it.

---

## See also

- [`product:validate`](/cli/product/validate) runs the checks without deriving.
- [`product:build`](/cli/product/build) and [`product:deploy`](/cli/product/deploy) are the production steps.
