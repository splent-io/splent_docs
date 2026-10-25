---
layout: default
title: Features Overview
parent: SPLENT CLI
permalink: /cli/feature
nav_order: 1
---

# Working with features
{: .no_toc }

A feature is a self-contained, independently versioned Python package that adds functionality to a product. It owns its routes, models, migrations, templates, assets, seeders and tests, and a product is a composition of features.
{: .fs-4 .fw-300 }

<figure class="splent-figure">
<svg viewBox="0 0 760 180" role="img" aria-labelledby="fov-fig-title">
  <title id="fov-fig-title">The lifecycle of a feature in a product</title>
  <defs>
    <marker id="fov-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="22" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">ON DISK</text>
  <rect x="20" y="36" width="122" height="54" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="81" y="59" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Cached</text>
  <text x="81" y="77" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">feature:clone</text>
  <rect x="20" y="104" width="122" height="54" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="81" y="127" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Editable</text>
  <text x="81" y="145" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">feature:create</text>

  <path d="M 144 63 H 168 V 131 H 144 M 168 97 H 176" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <line x1="176" y1="97" x2="192" y2="97" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fov-arrow)"/>

  <text x="196" y="22" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">IN THE PRODUCT</text>
  <g text-anchor="middle">
    <rect x="196" y="70" width="120" height="54" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="256" y="93" font-size="13" font-weight="600" fill="var(--fg-strong)">Declared</text>
    <text x="256" y="111" font-size="11" fill="var(--fg-muted)">pyproject and link</text>
    <rect x="336" y="70" width="120" height="54" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="396" y="93" font-size="13" font-weight="600" fill="var(--fg-strong)">Installed</text>
    <text x="396" y="111" font-size="11" fill="var(--fg-muted)">importable</text>
    <rect x="476" y="70" width="120" height="54" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
    <text x="536" y="93" font-size="13" font-weight="600" fill="var(--fg-strong)">Migrated</text>
    <text x="536" y="111" font-size="11" fill="var(--fg-muted)">tables exist</text>
    <rect x="616" y="70" width="124" height="54" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
    <text x="678" y="93" font-size="13" font-weight="600" fill="var(--fg-strong)">Active</text>
    <text x="678" y="111" font-size="11" fill="var(--fg-muted)">routes live</text>

    <g font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">
      <text x="256" y="146">feature:add</text>
      <text x="256" y="162">feature:attach</text>
      <text x="536" y="146">db:upgrade</text>
    </g>
    <text x="396" y="146" font-size="11" fill="var(--fg)">pip install</text>
    <text x="396" y="162" font-size="11" fill="var(--fg-muted)">at startup</text>
    <text x="678" y="146" font-size="11" fill="var(--fg)">app startup</text>
  </g>

  <line x1="318" y1="97" x2="332" y2="97" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fov-arrow)"/>
  <line x1="458" y1="97" x2="472" y2="97" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fov-arrow)"/>
  <line x1="598" y1="97" x2="612" y2="97" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fov-arrow)"/>
</svg>
<figcaption>Below each state, what moves a feature into it. <code>feature:status</code> shows where every feature of the product is.</figcaption>
</figure>

---

## Editable and pinned

| Kind | Where | Used for |
|------|-------|----------|
| **Editable** | A git working copy at the workspace root, `<workspace>/<feature_name>/`, with no version pin. Changes take effect at once | Development |
| **Pinned** | A shallow clone of a tag, `.splent_cache/features/<namespace>/<feature_name>@<version>/`, read-only | Stable and production products |

[Editable and pinned features](/foundations/editable-and-pinned) explains how each is declared, how to move a feature from one to the other, and why production accepts only pinned ones.

## Feature references

Most commands take a feature as `[namespace/]feature_name[@version]`.

| Example | Meaning |
|---------|---------|
| `splent_feature_notes` | Editable, default namespace (`splent_io`) |
| `splent-io/splent_feature_notes` | Editable, explicit namespace |
| `splent_feature_notes@v1.2.7` | Pinned, default namespace |
| `splent-io/splent_feature_notes v1.2.7` | Pinned, in two arguments, as `feature:attach` takes it |

Namespaces use `_` on the filesystem and `-` on the forge (`splent_io` and `splent-io`), and the CLI converts between them.

A bare name works for commands that act on a feature you already have, such as `feature:test` or `feature:hook:add`. `feature:create`, `feature:add` and `feature:clone` create, declare or download a feature, so they need the namespace and stop with `Invalid format` without it. `splent feature:create splent-io/splent_feature_notes` works, `splent feature:create splent_feature_notes` does not.

## Cache and links

```
<workspace>/
├── splent_feature_notes/              ← editable clone (workspace root)
└── .splent_cache/features/
    └── splent_io/
        ├── splent_feature_notes@v1.2.6/   ← versioned snapshot (read-only)
        ├── splent_feature_notes@v1.2.7/   ← versioned snapshot (read-only)
        └── splent_feature_cache@v1.2.7/   ← versioned snapshot (read-only)
```

A product reaches its features through relative links.

```
my_first_app/features/splent_io/splent_feature_notes@v1.2.7
  → ../../../.splent_cache/features/splent_io/splent_feature_notes@v1.2.7
my_first_app/features/splent_io/splent_feature_notes
  → ../../../splent_feature_notes
```

---

## Command sections

| Section | Commands to |
|---------|-------------|
| [Feature Discovery](/cli/feature/discovery) | Browse, list and understand features |
| [Feature Lifecycle](/cli/feature/lifecycle) | Create, fetch, link and remove features |
| [Feature Development](/cli/feature/development) | Work on a feature day to day |
| [Feature Contracts & Hooks](/cli/feature/contracts) | Contracts, extension points and template hooks |
| [Feature Release](/cli/feature/releasing) | Release and upgrade features |

The full state machine is in [Feature lifecycle](/foundations/feature-lifecycle), and [`feature:order`](/cli/feature/order) shows the order the product loads its features in.
