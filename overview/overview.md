---
layout: default
title: SPLENT overview
nav_order: 4
has_children: true
permalink: /overview
---

# SPLENT overview
{: .no_toc }

SPLENT is built in layers. A product line describes what can be combined, features are the pieces, a product is one combination, the framework assembles it, containers run it and releases ship it. Every file and every command belongs to one layer, so knowing the layers tells you where a change goes and what it touches.
{: .fs-4 .fw-300 }

<figure class="splent-figure">
<svg viewBox="0 0 760 500" role="img" aria-labelledby="ov-fig-title">
  <title id="ov-fig-title">The six layers of SPLENT and how each one leads to the next</title>
  <defs>
    <marker id="ov-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="24" width="72" height="458" rx="12" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35" stroke-dasharray="4 4"/>
  <text x="56" y="253" transform="rotate(-90 56 253)" text-anchor="middle" font-size="11" letter-spacing="1.5" fill="var(--fg-strong)">WORKSPACE AND CLI</text>
  <text x="56" y="271" transform="rotate(-90 56 253)" text-anchor="middle" font-size="12" fill="var(--fg-muted)">where you work on every layer</text>

  <rect x="668" y="24" width="72" height="458" rx="12" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35" stroke-dasharray="4 4"/>
  <text x="704" y="253" transform="rotate(-90 704 253)" text-anchor="middle" font-size="11" letter-spacing="1.5" fill="var(--fg-strong)">FORGE · PYPI · UVLHUB · MARKETPLACE</text>
  <text x="704" y="271" transform="rotate(-90 704 253)" text-anchor="middle" font-size="12" fill="var(--fg-muted)">where the layers are published</text>

  <rect x="110" y="24" width="540" height="58" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="134" cy="53" r="11" fill="var(--brand)"/>
  <text x="134" y="57" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">1</text>
  <text x="156" y="48" font-size="14" font-weight="600" fill="var(--fg-strong)">Product line</text>
  <text x="156" y="67" font-size="12" fill="var(--fg-muted)">the UVL model, features and constraints</text>
  <text x="636" y="48" text-anchor="end" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">splent_spl_&lt;name&gt;</text>
  <text x="636" y="67" text-anchor="end" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">spl:*</text>

  <line x1="380" y1="84" x2="380" y2="102" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ov-arrow)"/>
  <text x="392" y="97" font-size="11.5" fill="var(--fg-muted)">each feature of the model is a package</text>

  <rect x="110" y="104" width="540" height="58" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="134" cy="133" r="11" fill="var(--brand)"/>
  <text x="134" y="137" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">2</text>
  <text x="156" y="128" font-size="14" font-weight="600" fill="var(--fg-strong)">Features</text>
  <text x="156" y="147" font-size="12" fill="var(--fg-muted)">versioned packages, extended through contracts</text>
  <text x="636" y="128" text-anchor="end" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">splent_feature_&lt;name&gt;</text>
  <text x="636" y="147" text-anchor="end" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">feature:*</text>

  <line x1="380" y1="164" x2="380" y2="182" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ov-arrow)"/>
  <text x="392" y="177" font-size="11.5" fill="var(--fg-muted)">the product selects and pins them</text>

  <rect x="110" y="184" width="540" height="58" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <circle cx="134" cy="213" r="11" fill="var(--brand)"/>
  <text x="134" y="217" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">3</text>
  <text x="156" y="208" font-size="14" font-weight="600" fill="var(--fg-strong)">Product</text>
  <text x="156" y="227" font-size="12" fill="var(--fg-muted)">one configuration of the line, with its pins</text>
  <text x="636" y="208" text-anchor="end" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">&lt;product&gt;/pyproject.toml</text>
  <text x="636" y="227" text-anchor="end" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">product:configure</text>

  <line x1="380" y1="244" x2="380" y2="262" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ov-arrow)"/>
  <text x="392" y="257" font-size="11.5" fill="var(--fg-muted)">read at boot, in the model's order</text>

  <rect x="110" y="264" width="540" height="58" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <circle cx="134" cy="293" r="11" fill="var(--brand)"/>
  <text x="134" y="297" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">4</text>
  <text x="156" y="288" font-size="14" font-weight="600" fill="var(--fg-strong)">Framework</text>
  <text x="156" y="307" font-size="12" fill="var(--fg-muted)">builds the app from the features at boot</text>
  <text x="636" y="288" text-anchor="end" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">splent_framework</text>
  <text x="636" y="307" text-anchor="end" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">create_splent_app()</text>

  <line x1="380" y1="324" x2="380" y2="342" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ov-arrow)"/>
  <text x="392" y="337" font-size="11.5" fill="var(--fg-muted)">runs in a container</text>

  <rect x="110" y="344" width="540" height="58" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.45"/>
  <circle cx="134" cy="373" r="11" fill="var(--brand)"/>
  <text x="134" y="377" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">5</text>
  <text x="156" y="368" font-size="14" font-weight="600" fill="var(--fg-strong)">Infrastructure</text>
  <text x="156" y="387" font-size="12" fill="var(--fg-muted)">containers for development and production</text>
  <text x="636" y="368" text-anchor="end" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">docker/, deploy/</text>
  <text x="636" y="387" text-anchor="end" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">derive, build, deploy</text>

  <line x1="380" y1="404" x2="380" y2="422" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#ov-arrow)"/>
  <text x="392" y="417" font-size="11.5" fill="var(--fg-muted)">published, and followed by servers</text>

  <rect x="110" y="424" width="540" height="58" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <circle cx="134" cy="453" r="11" fill="var(--brand)"/>
  <text x="134" y="457" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">6</text>
  <text x="156" y="448" font-size="14" font-weight="600" fill="var(--fg-strong)">Delivery</text>
  <text x="156" y="467" font-size="12" fill="var(--fg-muted)">releases, the stable channel, autodeploy</text>
  <text x="636" y="448" text-anchor="end" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">feature:release</text>
  <text x="636" y="467" text-anchor="end" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">product:release</text>
</svg>
<figcaption>You decide the top three layers, the next two run what you decided, and the last one ships it. The CLI works on all six, and the ecosystem is where they are published.</figcaption>
</figure>

---

## The layers

| Layer | What it is | Where it lives |
|---|---|---|
| [Product line](/overview/product-line) | The UVL model, its features and their constraints | `splent_spl_<name>/`, published on UVLHub |
| [Features](/overview/features) | Versioned Python packages, one capability each | `splent_feature_<name>/` |
| [Product](/overview/product) | One configuration of the line, with the versions it pins | `<product>/` |
| [Framework](/overview/framework) | The runtime that builds the app from the product's features | `splent_framework` |
| [Infrastructure](/overview/infrastructure) | The containers the product runs in, in development and in production | `<product>/docker/`, `<product>/deploy/` |
| [Delivery](/overview/delivery) | Releases, the `stable` channel and the servers that follow it | the forge, PyPI, image registries |

Two things span all six. The [workspace and the CLI](/overview/workspace-and-cli) are where you work on every layer, and [the ecosystem](/overview/ecosystem) is where the layers are published and found.

## How they relate

1. **The line names the features.** Each feature of the UVL model points at a package. The model's constraints decide which features need which, and so the order they load and migrate in.
2. **Features extend each other through contracts.** A feature declares the hooks, services and models others may extend, and nothing else crosses from one feature to another. The contracts are checked before anything runs.
3. **A product is a configuration.** It selects features from the line and pins a version of each, and of the model. The selection is checked against the model before it is applied.
4. **The framework assembles the product at boot.** It reads the product's selection, loads each feature in the model's order and wires its routes, models, templates and extensions into one Flask app.
5. **The same app runs in two kinds of containers.** In development the features are your checkouts and the cache's snapshots. In production they are the pinned releases, installed in an image.
6. **A release ships a layer.** A feature release publishes its package, a product release its image, and a server that follows the `stable` channel deploys it.

## Where a change goes

| You want to | Layer | Start with |
|---|---|---|
| Allow or forbid a combination of features | Product line | Edit the model, then [`spl:publish`](/cli/spl/publish) |
| Add a capability several products can use | Features | [`feature:create`](/cli/feature/create) |
| Change what another feature does | Features | [`feature:refine`](/cli/feature/refine) |
| Choose the features of one product | Product | [`product:configure`](/cli/product/configure) |
| Change a setting of one product | Product | `[tool.splent.config]`, then [`product:env`](/cli/product/env) |
| Run the product on your machine | Infrastructure | [`product:derive --dev`](/cli/product/derive) |
| Put it in production | Delivery | [`product:release`](/cli/product/release) |

## Development and production

The layers are the same in both. What changes is where the features come from and how the product runs.

| | Development | Production |
|---|---|---|
| Features | Editable checkouts at the workspace root, pinned snapshots from the cache | Pinned releases, installed from PyPI or their tag |
| Product | The same `pyproject.toml` | The same `pyproject.toml` |
| Framework | Flask's development server | gunicorn, inside the image |
| Infrastructure | The dev stack, with each feature's own services | The deploy bundle `deploy/` and the image |
| Delivery | Nothing leaves your machine | A release, and servers that follow `stable` |
