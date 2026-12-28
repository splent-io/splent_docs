---
layout: default
title: feature:attach
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/attach
nav_order: 6
---

# feature:attach
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`feature:attach` pins a released version of a feature in the selected product and installs it in the running app. If the release is not in the cache, it is cloned first.

```bash
splent feature:attach splent-io/splent_feature_notes v1.2.0
```

```
  notes@v1.2.0 attached
    reinstalling in web container...
  done.
```

<figure class="splent-figure">
<svg viewBox="0 0 760 300" role="img" aria-labelledby="fatt-fig-title">
  <title id="fatt-fig-title">What feature:attach fetches and what it changes in the product</title>
  <defs>
    <marker id="fatt-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">SOURCE</text>
  <text x="260" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PRODUCT</text>
  <text x="590" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">RUNNING APP</text>

  <rect x="20" y="40" width="200" height="56" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="120" y="63" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Forge</text>
  <text x="120" y="82" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the release tag</text>
  <line x1="120" y1="98" x2="120" y2="124" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fatt-arrow)"/>
  <text x="130" y="116" font-size="11.5" fill="var(--fg-muted)">cloned if missing</text>

  <rect x="20" y="128" width="200" height="96" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="120" y="152" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Feature cache</text>
  <text x="120" y="176" text-anchor="middle" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">.splent_cache/features/</text>
  <text x="120" y="194" text-anchor="middle" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">&lt;ns&gt;/&lt;feature&gt;@&lt;version&gt;/</text>
  <text x="120" y="214" text-anchor="middle" font-size="12" fill="var(--fg-muted)">read-only</text>

  <rect x="260" y="40" width="290" height="244" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="278" y="64" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">&lt;product&gt;/</text>
  <rect x="276" y="80" width="258" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="290" y="103" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">pyproject.toml</text>
  <text x="290" y="122" font-size="12" fill="var(--fg-muted)">the entry, pinned to the version</text>
  <rect x="276" y="148" width="258" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="290" y="171" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">features/&lt;ns&gt;/&lt;feature&gt;@&lt;version&gt;</text>
  <text x="290" y="190" font-size="12" fill="var(--fg-muted)">a symlink to the cached copy</text>
  <rect x="276" y="216" width="258" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="290" y="239" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent.manifest.json</text>
  <text x="290" y="258" font-size="12" fill="var(--fg-muted)">declared, mode pinned</text>

  <line x1="274" y1="176" x2="224" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fatt-arrow)"/>
  <line x1="552" y1="176" x2="586" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fatt-arrow)"/>

  <rect x="590" y="128" width="150" height="96" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="665" y="156" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Web container</text>
  <text x="665" y="180" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">pip install -e</text>
  <text x="665" y="202" text-anchor="middle" font-size="12" fill="var(--fg-muted)">then Flask reloads</text>
</svg>
<figcaption>The product links to a read-only copy of the release in the cache.</figcaption>
</figure>

Flask reloads by itself, with no `product:derive`. Comments, blank lines, key order and quote style stay as they were in `pyproject.toml`.

---

## Moving a pin to a new release

```bash
splent feature:attach splent-io/splent_feature_notes v1.3.0
```

```
  replacing splent-io/splent_feature_notes@v1.2.0 in features
  notes@v1.3.0 attached
```

The new version takes the old one's place in the list. The old symlink and manifest entry are removed.

{: .note }
> If the product has a deploy bundle, it is written again for the new pin. See [After a pin changes](/cli/product/build#after-a-pin-changes).

---

## Which list it goes to

| You pass | It is declared in |
|----------|-------------------|
| `--dev` | `features_dev` |
| `--prod` | `features_prod` |
| Neither | The list of the `env` in the release's contract. With no `env`, the lists it is already in, or `features` if it is new |

---

## A release with a PyPI name of its own

If the release was published under a [PyPI name of its own](/cli/feature/release#a-pypi-name-of-your-own), the pin keeps the import name and the PyPI name is recorded for the production image. [`feature:detach`](/cli/feature/detach) removes it.

```toml
[tool.splent.distributions]
splent_feature_notes = "splent-feature-notes-alice"
```

---

## Reference

It needs a selected product (`SPLENT_APP`), and the version in `.splent_cache` or tagged on the forge.

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_IDENTIFIER` | `<namespace>/<feature>`, or `<feature>` for `splent-io` |
| `VERSION` | The release tag, such as `v1.2.0` |
| `--dev`, `--prod` | See [Which list it goes to](#which-list-it-goes-to) |

| Message | Exit | What to do |
|---------|------|------------|
| `<feature> has no version <version> on the forge` | 1 | Run `splent feature:versions <feature>` |
| `<path> was left as it was, because <reason>` | 1 | Make the edit by hand. Nothing was written |
| `web container ... is not running; skipping hot reinstall.` | 0 | Start the product with `product:up` |

---

## See also

- [`feature:add`](/cli/feature/add) adds the editable copy instead.
- [`feature:detach`](/cli/feature/detach) unpins the version.
- [`feature:versions`](/cli/feature/versions) lists the releases you can attach.
