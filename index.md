---
layout: default
title: Home
nav_order: 1
description: "SPLENT is a modular ecosystem for Software Product Line development, deployment, and automation in Python."
permalink: /
---

# SPLENT
{: .fs-9 }

From feature model to production.
{: .fs-5 .fw-300 }

[Get started](getting-started){: .btn .btn-primary .fs-5 .mb-4 .mb-md-0 .mr-2 }
[Marketplace](https://marketplace.splent.io){: .btn .fs-5 .mb-4 .mb-md-0 .mr-2 }
[Source](https://git.splent.io/splent-io){: .btn .fs-5 .mb-4 .mb-md-0 }

---

## What is SPLENT

**SPLENT** (**S**oftware **P**roduct **L**ine **En**gineering **T**oolkit) is a Software Product Line toolkit for Python. You pick features from a validated variability model, derive a running product with one command, and release it to a server that deploys itself.

A product is a thin Flask shell that declares its features. Each feature is a versioned Python package with its routes, models, migrations, templates, assets and tests, and its own services such as Redis or Nginx when it needs them. The products of a line share the same released features, so a fix to one feature reaches every product that uses it.

New to SPLENT? The [SPLENT overview](/overview) shows its layers and how they fit together, the quickest way to the big picture.

---

## From model to production

<figure class="splent-figure">
<svg viewBox="0 0 760 236" role="img" aria-labelledby="home-fig-title">
  <title id="home-fig-title">A product line becomes a product, then a running server</title>
  <defs>
    <marker id="home-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="24" width="165" height="146" rx="12" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="102.5" cy="50" r="12" fill="var(--brand)"/>
  <text x="102.5" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">1</text>
  <text x="102.5" y="88" text-anchor="middle" font-size="15" font-weight="600" fill="var(--fg-strong)">Model</text>
  <text x="102.5" y="110" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">UVL on UVLHub</text>
  <text x="102.5" y="134" text-anchor="middle" font-size="12" fill="var(--fg-muted)">features and their</text>
  <text x="102.5" y="152" text-anchor="middle" font-size="12" fill="var(--fg-muted)">constraints, by DOI</text>

  <line x1="187" y1="97" x2="203" y2="97" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#home-arrow)"/>

  <rect x="205" y="24" width="165" height="146" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="287.5" cy="50" r="12" fill="var(--brand)"/>
  <text x="287.5" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">2</text>
  <text x="287.5" y="88" text-anchor="middle" font-size="15" font-weight="600" fill="var(--fg-strong)">Configure</text>
  <text x="287.5" y="110" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">product:configure</text>
  <text x="287.5" y="134" text-anchor="middle" font-size="12" fill="var(--fg-muted)">pick what the model</text>
  <text x="287.5" y="152" text-anchor="middle" font-size="12" fill="var(--fg-muted)">leaves open</text>

  <line x1="372" y1="97" x2="388" y2="97" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#home-arrow)"/>

  <rect x="390" y="24" width="165" height="146" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <circle cx="472.5" cy="50" r="12" fill="var(--brand)"/>
  <text x="472.5" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">3</text>
  <text x="472.5" y="88" text-anchor="middle" font-size="15" font-weight="600" fill="var(--fg-strong)">Derive</text>
  <text x="472.5" y="110" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">product:derive</text>
  <text x="472.5" y="134" text-anchor="middle" font-size="12" fill="var(--fg-muted)">resolve, compose,</text>
  <text x="472.5" y="152" text-anchor="middle" font-size="12" fill="var(--fg-muted)">migrate and start</text>

  <line x1="557" y1="97" x2="573" y2="97" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#home-arrow)"/>

  <rect x="575" y="24" width="165" height="146" rx="12" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <circle cx="657.5" cy="50" r="12" fill="var(--brand)"/>
  <text x="657.5" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">4</text>
  <text x="657.5" y="88" text-anchor="middle" font-size="15" font-weight="600" fill="var(--fg-strong)">Release</text>
  <text x="657.5" y="110" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">product:release</text>
  <text x="657.5" y="134" text-anchor="middle" font-size="12" fill="var(--fg-muted)">tag, package and</text>
  <text x="657.5" y="152" text-anchor="middle" font-size="12" fill="var(--fg-muted)">image on stable</text>

  <path d="M 20 186 v 8 H 185 v -8" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <text x="102.5" y="218" text-anchor="middle" font-size="12" fill="var(--fg)">Shared by every product</text>
  <path d="M 205 186 v 8 H 555 v -8" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <text x="380" y="218" text-anchor="middle" font-size="12" fill="var(--fg)">Checked against the model and the contracts</text>
  <path d="M 575 186 v 8 H 740 v -8" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <text x="657.5" y="218" text-anchor="middle" font-size="12" fill="var(--fg)">A server follows stable</text>
</svg>
<figcaption>A product line is a UVL model. A product is one configuration of it, derived on your machine and released to a server.</figcaption>
</figure>

These are the commands of the tutorials.

```
# 1. Choose a product line
splent spl:list

# 2. Create a product and configure it
splent product:create my_first_app
splent product:select my_first_app
splent product:configure

# 3. Derive it
splent product:derive --dev

# 4. Release it
splent product:release 1.0.0
```

`product:configure` checks the selection against the UVL model before it writes anything. `product:derive` checks it again with the feature contracts, then resolves the pinned features, merges their Compose files and settings, applies migrations in the order the model gives and starts the product. `product:release` publishes the tag, the package and the image, and a server with the [autodeploy](/foundations/continuous-delivery#automatic-deployment) feature picks the release up. [Build, deploy and release](/foundations/build-deploy-release) covers the way to production.

---

## What is checked before anything runs

| Check | What it catches |
|-------|-----------------|
| pyproject sanity | Duplicate features, inconsistent namespaces, an SPL model that cannot be found |
| UVL satisfiability | Missing mandatory features, unsatisfied constraints, invalid combinations |
| Contract compatibility | Route collisions, blueprint name conflicts, missing dependencies |
| Feature availability (build only) | Unpinned features, versions neither on PyPI nor tagged on the forge |

`product:derive` and `product:build` run these checks before Docker starts.

---

## The pieces

| Piece | What it is |
|-------|------------|
| [SPLENT Framework](/framework) | The runtime. Discovers and composes features inside a Flask application, with configuration layering, template hooks, per-feature migrations and refinement between features |
| [SPLENT CLI](/cli) | The command line you and your CI drive the line from. Creates, configures, derives, tests, releases and deploys |
| [Product lines](/foundations/sources-of-truth/uvl) | UVL models published on UVLHub, each version with its DOI, so a clone of any product resolves the line it derives from |
| [Marketplace](/marketplace) | Where features and product lines are published and found, with a configurator for every line |
| [Feature catalog](/catalog) | The features SPLENT publishes, grouped as the OpenHubs line of research data hubs uses them |

A product's state lives in four places, `pyproject.toml`, the UVL model, `splent.manifest.json` and the env files. See [Sources of truth](/foundations/sources-of-truth).

---

## Where to start

| You want to | Read |
|-------------|------|
| Install the environment | [Getting started](/getting-started) |
| Derive, extend and release a product step by step | [Tutorials](/tutorials) |
| Understand features, refinement and delivery | [Foundations](/foundations) |
| Look up a command | [Command index](/cli/commands) |
| Let Claude Code drive the CLI | [Claude Code](/claude-code) |
| Find or publish a feature | [Marketplace](/marketplace), [Feature catalog](/catalog) |

---

## License

The framework, the CLI and the features of the catalog are free software under the GNU Lesser General Public License, version 3 or later (LGPL-3.0-or-later). A product built with them can carry any license, a closed one included, and what the CLI generates for it belongs to the product. Changes to SPLENT itself stay under the LGPL.

---

## Project

SPLENT is developed by [DiversoLab](https://diverso-lab.github.io) at the University of Seville. The code lives in [splent_cli](https://git.splent.io/splent-io/splent_cli), [splent_framework](https://git.splent.io/splent-io/splent_framework) and [splent_docs](https://git.splent.io/splent-io/splent_docs).

[getting-started]: {% link getting-started.md %}
