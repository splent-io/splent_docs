---
layout: default
title: Feature anatomy
parent: Foundations
has_children: true
permalink: /foundations/feature-anatomy
nav_order: 2
---

# Feature anatomy

A feature is an **independent Python package** that adds one capability to a product. It ships its own models, routes, templates, migrations, assets, tests and configuration, and it is a unit of variability in the SPL, with declared dependencies, a versioned contract and an observable [lifecycle](/foundations/feature-lifecycle).

<figure class="splent-figure">
<svg viewBox="0 0 760 232" role="img" aria-labelledby="fa-fig-title">
  <title id="fa-fig-title">The parts of a feature package</title>

  <rect x="20" y="16" width="720" height="200" rx="12" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="36" y="42" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">splent_feature_events</text>

  <rect x="36" y="56" width="130" height="108" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="50" y="78" font-size="13" font-weight="600" fill="var(--fg-strong)">Contract</text>
  <text x="50" y="100" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">pyproject.toml</text>
  <text x="50" y="118" font-size="11" fill="var(--fg-muted)">provides, requires</text>
  <text x="50" y="136" font-size="11" fill="var(--fg-muted)">extension points</text>

  <rect x="176" y="56" width="130" height="108" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="190" y="78" font-size="13" font-weight="600" fill="var(--fg-strong)">Code</text>
  <text x="190" y="100" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">models.py</text>
  <text x="190" y="118" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">services.py</text>
  <text x="190" y="136" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">routes.py</text>
  <text x="190" y="154" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">hooks.py</text>

  <rect x="316" y="56" width="130" height="108" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="330" y="78" font-size="13" font-weight="600" fill="var(--fg-strong)">Interface</text>
  <text x="330" y="100" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">templates/</text>
  <text x="330" y="118" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">assets/</text>
  <text x="330" y="136" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">translations/</text>

  <rect x="456" y="56" width="130" height="108" rx="8" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="470" y="78" font-size="13" font-weight="600" fill="var(--fg-strong)">Data</text>
  <text x="470" y="100" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">migrations/</text>
  <text x="470" y="118" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">seeders.py</text>
  <text x="470" y="136" font-size="11" fill="var(--fg-muted)">its own tables</text>

  <rect x="596" y="56" width="130" height="108" rx="8" fill="none" stroke="var(--fg-muted)" stroke-opacity="0.6" stroke-dasharray="4 4"/>
  <text x="610" y="78" font-size="13" font-weight="600" fill="var(--fg-strong)">Server</text>
  <text x="610" y="100" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">docker/</text>
  <text x="610" y="118" font-size="11" fill="var(--fg-muted)">optional, its own</text>
  <text x="610" y="136" font-size="11" fill="var(--fg-muted)">containers</text>

  <rect x="36" y="176" width="690" height="26" rx="6" fill="var(--fg-muted)" fill-opacity="0.12"/>
  <text x="50" y="193" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">tests/</text>
  <text x="104" y="193" font-size="11" fill="var(--fg-muted)">unit, integration, functional, e2e and load, run by feature:test</text>
</svg>
<figcaption>Everything a capability needs travels in one package. Which parts a feature has depends on its archetype.</figcaption>
</figure>

- [Archetypes](/foundations/feature-anatomy/archetypes). The four feature types, full, light, config and service
- [Directory structure](/foundations/feature-anatomy/directory-structure). Files, folders, Docker infrastructure and where features live
- [Key files](/foundations/feature-anatomy/key-files). What each file does, with real code
- [Contract and dependencies](/foundations/feature-anatomy/contract). The contract, extension points, dependency rules and naming
- [Content features](/foundations/feature-anatomy/content-features). A feature that owns a content type and its public pages
- [Settings](/foundations/feature-settings). Where a feature declares what it reads, and how a product overrides it
