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

**SPLENT** (**S**oftware **P**roduct **L**ine **En**gineering **T**oolkit) builds families of Flask applications in Python. You pick features from a variability model, derive a running product with one command and release it.

Each feature is a versioned Python package with its routes, models, migrations, templates and tests. The products of a line share the same released features, so a fix to one reaches every product that uses it.

New to SPLENT? Read the [SPLENT overview](/overview).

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
</figure>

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

| Command | What it does |
|---------|--------------|
| `product:configure` | Checks your selection against the model before it writes anything |
| `product:derive` | Checks it again with the feature contracts, resolves the features, applies migrations in the model's order and starts the product |
| `product:release` | Publishes the tag, the package and the image. A server that [deploys the product](/foundations/continuous-delivery#automatic-deployment) picks it up |

The [Tutorials](/tutorials) go through these commands. See also [Build, deploy and release](/foundations/build-deploy-release).

---

## What is checked before anything runs

`product:derive` and `product:build` run these checks before Docker starts.

| Check | What it catches |
|-------|-----------------|
| pyproject sanity | Duplicate features, inconsistent namespaces, an SPL model that cannot be found |
| UVL satisfiability | Missing mandatory features, unsatisfied constraints, invalid combinations |
| Contract compatibility | Route collisions, blueprint name conflicts, missing dependencies |
| Feature availability (build only) | Unpinned features, versions neither on PyPI nor tagged on the forge |

---

## The pieces

| Piece | What it is |
|-------|------------|
| [SPLENT Framework](/framework) | The runtime that builds a Flask application from the features |
| [SPLENT CLI](/cli) | The commands that create, configure, derive, test, release and deploy |
| [SPLENT Marketplace](/marketplace) | Where features and product lines are published and found, with a configurator for each line |
| [Product lines](/foundations/sources-of-truth/uvl) | UVL models published on UVLHub, each version with its DOI |

A product's state lives in `pyproject.toml`, the UVL model, `splent.manifest.json` and the env files. See [Sources of truth](/foundations/sources-of-truth).

---

## Where to start

| You want to | Read |
|-------------|------|
| Install the environment | [Getting started](/getting-started) |
| Derive, extend and release a product step by step | [Tutorials](/tutorials) |
| Understand features, refinement and delivery | [Foundations](/foundations) |
| Look up a command | [Command index](/cli/commands) |
| Let Claude Code drive the CLI | [Claude Code](/claude-code) |
| Find or publish a feature | [SPLENT Marketplace](/marketplace) |

---

## License

The framework, the CLI and the features of the catalog are free software under the GNU Lesser General Public License, version 3 or later (LGPL-3.0-or-later). A product built with them can carry any license, including a closed one, and what the CLI generates for it belongs to the product. Changes to SPLENT itself stay under the LGPL.

---

## Project

SPLENT is developed by [DiversoLab](https://diverso-lab.github.io) at the University of Seville. The code lives in [splent_cli](https://git.splent.io/splent-io/splent_cli), [splent_framework](https://git.splent.io/splent-io/splent_framework) and [splent_docs](https://git.splent.io/splent-io/splent_docs). The public repositories are also copied, read-only, to [github.com/splent-io](https://github.com/splent-io).

[getting-started]: {% link getting-started.md %}
