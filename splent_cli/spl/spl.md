---
layout: default
title: SPL
parent: SPLENT CLI
permalink: /cli/spl
has_children: true
nav_order: 13
---

# SPL commands
{: .no_toc }

Commands to create, query and maintain Software Product Line definitions and the UVL variability model each one carries.

| Command | Description |
|---------|-------------|
| [spl:create](/cli/spl/create) | Start a new SPL model at `splent_spl_<name>/` |
| [spl:list](/cli/spl/list) | List the models this workspace knows |
| [spl:info](/cli/spl/info) | Show where one model lives and what points at it |
| [spl:features](/cli/spl/features) | List features in an SPL |
| [spl:add-feature](/cli/spl/add-feature) | Add a feature with auto-detected constraints |
| [spl:remove-feature](/cli/spl/remove-feature) | Remove a feature and the constraints naming it |
| [spl:add-constraints](/cli/spl/add-constraints) | Add missing constraints interactively |
| [spl:deps](/cli/spl/deps) | Show feature dependencies |
| [spl:configurations](/cli/spl/configurations) | Enumerate and count valid configurations |
| [spl:compare](/cli/spl/compare) | Compare two products by feature set |
| [spl:fetch](/cli/spl/fetch) | Download a model from UVLHub by DOI |
| [spl:publish](/cli/spl/publish) | Publish a model through the marketplace |
| [spl:pin](/cli/spl/pin) | Record the model DOI in the active product |
| [spl:outdated](/cli/spl/outdated) | Report products pinned to an older model |

---

## Where a model lives

<figure class="splent-figure">
<svg viewBox="0 0 760 196" role="img" aria-labelledby="spl-fig-title">
  <title id="spl-fig-title">The three places a model is looked for, in order</title>
  <defs>
    <marker id="spl-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="28" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">FIRST</text>
  <rect x="20" y="40" width="220" height="72" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="130" y="70" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Working copy</text>
  <text x="130" y="92" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">splent_spl_&lt;name&gt;/</text>

  <text x="270" y="28" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">THEN</text>
  <rect x="270" y="40" width="220" height="72" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="380" y="70" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Cache</text>
  <text x="380" y="92" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">.splent_cache/spls/</text>

  <text x="520" y="28" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">LAST</text>
  <rect x="520" y="40" width="220" height="72" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="630" y="70" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">UVLHub, by DOI</text>
  <text x="630" y="92" text-anchor="middle" font-size="12" fill="var(--fg-muted)">no account needed</text>

  <line x1="242" y1="76" x2="266" y2="76" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#spl-arrow)"/>
  <line x1="492" y1="76" x2="516" y2="76" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#spl-arrow)"/>

  <path d="M 630 114 V 140 H 380 V 118" fill="none" stroke="var(--fg-muted)" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#spl-arrow)"/>
  <text x="505" y="158" text-anchor="middle" font-size="12" fill="var(--fg)">every download is cached</text>
  <text x="380" y="186" text-anchor="middle" font-size="12" fill="var(--fg-muted)">The product's pin gives the DOI, so a name alone can be downloaded.</text>
</svg>
<figcaption>The working copy always wins. The cache and UVLHub serve the published versions products pin.</figcaption>
</figure>

1. **The working copy**, `splent_spl_<name>/`, your own repository, like `splent_feature_<name>/` for a feature. You edit the model here, and a model never published lives only here. Nothing overwrites it.
2. **The cache**, `.splent_cache/spls/<name>@<version or DOI>/`, like `.splent_cache/features/<org>/<feature>@<version>`. Deleting it costs one download. The leaf is keyed on the version when the pin records one, on the DOI when it records only that, and on the bare name (`.splent_cache/spls/<name>/`) when neither is known, so two products pinning two versions never share a directory.
3. **UVLHub, by DOI.** What comes down is written into the cache, so every later resolution works offline.

A name alone cannot be downloaded, so the product records the DOI in its `pyproject.toml` under `[tool.splent.spl_model]` (see [`spl:pin`](/cli/spl/pin)). Deriving a product then needs its own repository and UVLHub, never the marketplace.

The CLI ships one pin of its own, for `sample_splent_spl`, the line every tutorial derives from. That is why a fresh workspace's [`spl:list`](/cli/spl/list) shows it as `not fetched` and why `splent spl:fetch sample_splent_spl` works at once. Any product, working copy or cache entry that records something else for that name wins over it.

---

## Reading and writing

| Direction | Goes through | You need |
|-----------|--------------|----------|
| Reading, [`spl:fetch`](/cli/spl/fetch) | UVLHub directly, by DOI | Nothing, no account |
| Writing, [`spl:publish`](/cli/spl/publish) | The marketplace, which holds the only UVLHub key | [`splent login`](/cli/marketplace/login) |

You never generate a UVLHub API key.
