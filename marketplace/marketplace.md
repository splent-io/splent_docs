---
layout: default
title: SPLENT Marketplace
has_children: true
permalink: /marketplace
nav_order: 7
---

# SPLENT Marketplace

The SPLENT Marketplace is where features and product lines are found. It is a public catalog at [marketplace.splent.io](https://marketplace.splent.io) with a UVL configurator that turns a feature selection into the `splent` commands that build the product. The same index feeds [`feature:search`](/cli/feature/search) and [`feature:info`](/cli/feature/info) in the CLI.

<figure class="splent-figure">
<svg viewBox="0 0 760 344" role="img" aria-labelledby="mkt-fig-title">
  <title id="mkt-fig-title">How features and models reach the index and a product</title>
  <defs>
    <marker id="mkt-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">FEATURES GO OUT THROUGH THE FORGE AND PYPI</text>

  <rect x="20" y="34" width="160" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="100" y="60" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Feature repository</text>
  <text x="100" y="80" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">[tool.splent.contract]</text>

  <line x1="182" y1="66" x2="298" y2="66" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mkt-arrow)"/>
  <text x="240" y="58" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">feature:release</text>

  <rect x="300" y="34" width="160" height="64" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="380" y="60" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Forge and PyPI</text>
  <text x="380" y="80" text-anchor="middle" font-size="11.5" fill="var(--fg-muted)">a tag and a package</text>

  <line x1="462" y1="66" x2="578" y2="66" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mkt-arrow)"/>
  <text x="520" y="58" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">feature:install</text>

  <rect x="580" y="34" width="160" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="660" y="60" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Your product</text>
  <text x="660" y="80" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">pyproject.toml</text>

  <line x1="380" y1="100" x2="380" y2="148" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mkt-arrow)"/>
  <text x="390" y="128" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">marketplace:index</text>

  <rect x="20" y="150" width="160" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="100" y="176" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Catalog and CLI</text>
  <text x="100" y="196" text-anchor="middle" font-size="11.5" fill="var(--fg-muted)">web, configurator, search</text>

  <line x1="298" y1="182" x2="182" y2="182" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mkt-arrow)"/>
  <text x="240" y="174" text-anchor="middle" font-size="11"  fill="var(--fg-muted)">read by</text>

  <rect x="300" y="150" width="160" height="64" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="380" y="176" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">index.json</text>
  <text x="380" y="196" text-anchor="middle" font-size="11.5" fill="var(--fg-muted)">static, in splent_index</text>

  <line x1="660" y1="260" x2="660" y2="100" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mkt-arrow)"/>
  <text x="650" y="176" text-anchor="end" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">spl:fetch</text>
  <text x="650" y="194" text-anchor="end" font-size="11" fill="var(--fg-muted)">by DOI, no account</text>

  <text x="20" y="246" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">MODELS GO OUT THROUGH THE MARKETPLACE</text>

  <line x1="380" y1="260" x2="380" y2="216" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mkt-arrow)"/>
  <text x="390" y="242" font-size="11" fill="var(--fg-muted)">its lines</text>

  <rect x="20" y="262" width="160" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="100" y="288" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Model working copy</text>
  <text x="100" y="308" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">splent_spl_&lt;name&gt;/</text>

  <line x1="182" y1="294" x2="298" y2="294" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mkt-arrow)"/>
  <text x="240" y="286" text-anchor="middle" font-size="11" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">spl:publish</text>

  <rect x="300" y="262" width="160" height="64" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="380" y="288" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Marketplace</text>
  <text x="380" y="308" text-anchor="middle" font-size="11.5" fill="var(--fg-muted)">holds the UVLHub key</text>

  <line x1="462" y1="294" x2="578" y2="294" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#mkt-arrow)"/>
  <text x="520" y="286" text-anchor="middle" font-size="11"  fill="var(--fg-muted)">relays</text>

  <rect x="580" y="262" width="160" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="660" y="288" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">UVLHub</text>
  <text x="660" y="308" text-anchor="middle" font-size="11.5" fill="var(--fg-muted)">mints the DOI</text>
</svg>
<figcaption>The index reads features at their released tags and product lines from the marketplace. A product installs features from the forge and fetches its model from UVLHub by DOI.</figcaption>
</figure>

---

## The rule

**The index is a cache you can rebuild, never a second source of truth.**

- **Everything is derived.** What the marketplace knows about a feature comes from the feature's generated [`[tool.splent.contract]`](/foundations/sources-of-truth/pyproject) in `pyproject.toml`, read at its **latest released tag**. What it knows about product lines comes from their [UVL models](/foundations/sources-of-truth/uvl). Nothing is typed in by hand.
- **Releasing a feature publishes it.** [`feature:release`](/cli/feature/release) bumps the version, regenerates the contract, uploads the package to PyPI and then pushes the tag and the release to the forge (`git.splent.io` by default). There is no upload form, account or publish API for features.
- **Publishing a model goes through the marketplace.** [`spl:publish`](/cli/spl/publish) sends the `.uvl` to the marketplace, which relays it to UVLHub on its own key and returns the DOI. You log in to the marketplace with [`splent login`](/cli/marketplace/login) and never touch UVLHub yourself.
- **A stale or lost index is rebuilt.** [`marketplace:index`](/cli/marketplace/index) regenerates the whole `index.json` from the sources. Nothing is edited in place.
- **No data server.** The published index is a static `index.json` that CI builds in [`splent-io/splent_index`](https://git.splent.io/splent-io/splent_index) and serves as a raw file from the repository. The web catalog reads it by default, and the CLI reads the workspace copy first. The [architecture page](/marketplace/architecture#local-first-resolution) gives each consumer's order.

[`spl:fetch`](/cli/spl/fetch) reads models from UVLHub by DOI and needs no account. The DOI travels in the product's `pyproject.toml`, so a clone resolves its model from its own repository and UVLHub alone.

## In this section

| Page | What it covers |
|------|----------------|
| [Browsing the catalog](/marketplace/browsing) | Search, filters, feature sheets and product lines |
| [The configurator](/marketplace/configurator) | Pick a line, select features with live UVL validation, copy the commands |
| [Installing features](/marketplace/installing) | Using the marketplace from the CLI |
| [Publishing your feature](/marketplace/publishing) | Releasing, getting listed and publishing a UVL model |
| [Architecture](/marketplace/architecture) | The index schema, the CI pipeline and the dependency kinds, for contributors |

The commands are in the [Marketplace](/cli/marketplace) section of the CLI reference.
