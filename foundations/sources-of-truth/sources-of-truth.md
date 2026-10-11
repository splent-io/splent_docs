---
layout: default
title: Sources of truth
parent: Foundations
has_children: true
permalink: /foundations/sources-of-truth
nav_order: 2
---

# Sources of truth

Four files define a product. Three say what it is, and the env files say how it runs. Every CLI command and every part of the framework reads one or more of them.

<figure class="splent-figure">
<svg viewBox="0 0 760 236" role="img" aria-labelledby="sot-fig-title">
  <title id="sot-fig-title">The four files that define a product</title>

  <rect x="20" y="20" width="167" height="150" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="103" y="48" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">pyproject.toml</text>
  <text x="103" y="80" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">What it is made of</text>
  <text x="103" y="102" text-anchor="middle" font-size="12" fill="var(--fg-muted)">features, versions,</text>
  <text x="103" y="118" text-anchor="middle" font-size="12" fill="var(--fg-muted)">model pin, runtime pins</text>
  <text x="103" y="152" text-anchor="middle" font-size="11" fill="var(--fg-muted)">one per product</text>

  <rect x="204" y="20" width="167" height="150" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="287" y="48" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">&lt;spl&gt;.uvl</text>
  <text x="287" y="80" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">What is valid</text>
  <text x="287" y="102" text-anchor="middle" font-size="12" fill="var(--fg-muted)">features of the line,</text>
  <text x="287" y="118" text-anchor="middle" font-size="12" fill="var(--fg-muted)">their constraints</text>
  <text x="287" y="152" text-anchor="middle" font-size="11" fill="var(--fg-muted)">shared by the line</text>

  <rect x="388" y="20" width="167" height="150" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="471" y="48" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">splent.manifest.json</text>
  <text x="471" y="80" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">Where it stands</text>
  <text x="471" y="102" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the lifecycle state</text>
  <text x="471" y="118" text-anchor="middle" font-size="12" fill="var(--fg-muted)">of each feature</text>
  <text x="471" y="152" text-anchor="middle" font-size="11" fill="var(--fg-muted)">kept by the CLI and the app</text>

  <rect x="573" y="20" width="167" height="150" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="656" y="48" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">.env files</text>
  <text x="656" y="80" text-anchor="middle" font-size="14" font-weight="600" fill="var(--fg-strong)">How it runs</text>
  <text x="656" y="102" text-anchor="middle" font-size="12" fill="var(--fg-muted)">hosts, ports,</text>
  <text x="656" y="118" text-anchor="middle" font-size="12" fill="var(--fg-muted)">credentials, flags</text>
  <text x="656" y="152" text-anchor="middle" font-size="11" fill="var(--fg-muted)">one per environment</text>

  <path d="M 20 188 v 8 H 555 v -8" fill="none" stroke="var(--fg-muted)" stroke-width="1.5"/>
  <text x="287" y="220" text-anchor="middle" font-size="13" fill="var(--fg)">What the product is</text>
  <path d="M 573 188 v 8 H 740 v -8" fill="none" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="656" y="220" text-anchor="middle" font-size="13" fill="var(--fg)">How it runs</text>
</svg>
<figcaption>The UVL model is shared by every product of the line. The other three belong to one product.</figcaption>
</figure>

| Source | File | What it governs |
|--------|------|-----------------|
| [pyproject.toml](/foundations/sources-of-truth/pyproject) | `<product>/pyproject.toml` | Identity, versions, the feature lists, contracts, the pin of the SPL model |
| [UVL feature model](/foundations/sources-of-truth/uvl) | `splent_spl_<core>/<spl>.uvl`, or `.splent_cache/spls/` when you only consume it | The features of the line, which are mandatory or optional, and the constraints between them |
| [Feature state](/foundations/sources-of-truth/feature-state) | `<product>/splent.manifest.json` | The lifecycle state of every feature (declared, installed, migrated, active) |
| [Environment files](/foundations/sources-of-truth/env-files) | `docker/.env*`, `deploy/.env*` | Runtime configuration such as hostnames, ports, credentials and service URLs |
