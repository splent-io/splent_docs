---
layout: default
title: SPLENT Marketplace
has_children: true
permalink: /marketplace
nav_order: 7
---

# SPLENT Marketplace
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

The marketplace is the public catalog of features and product lines, at [marketplace.splent.io](https://marketplace.splent.io). Its configurator turns a feature selection into a product you download or into the `splent` commands that build it. The CLI searches the same index.

```bash
splent marketplace:search --category content
```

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
</figure>

---

## Where the data comes from
{: #the-rule }

| What | Comes from | Published with |
|------|------------|----------------|
| A feature | Its generated [contract](/foundations/feature-anatomy/contract), at its latest released tag | [`feature:release`](/cli/feature/release), which pushes the tag and the package |
| A product line | Its [UVL model](/foundations/sources-of-truth/uvl) | [`spl:publish`](/cli/spl/publish). The marketplace relays the model to UVLHub and returns the DOI. Sign in first with [`splent login`](/cli/marketplace/login) |

Both end up in `index.json`, a static file that CI builds in [`splent-io/splent_index`](https://git.splent.io/splent-io/splent_index). Never edit it by hand. Rebuild it with [`marketplace:index`](/cli/marketplace/index). See [which copy each reader uses](/marketplace/architecture#local-first-resolution).

[`spl:fetch`](/cli/spl/fetch) reads models from UVLHub by DOI, with no account.

## In this section

| Page | What it covers |
|------|----------------|
| [Browsing the catalog](/marketplace/browsing) | Search, filters, feature sheets, products and product lines |
| [The configurator](/marketplace/configurator) | Pick a line, select features, download the product or copy the commands |
| [Installing features](/marketplace/installing) | Using the marketplace from the CLI |
| [Publishing your feature](/marketplace/publishing) | Releasing, getting listed and publishing a UVL model |
| [Architecture](/marketplace/architecture) | The index schema, the CI pipeline and the dependency kinds, for contributors |

The commands [`marketplace:search`](/cli/marketplace/search), [`feature:info`](/cli/feature/info) and the rest are in the [Marketplace](/cli/marketplace) section of the CLI reference.
