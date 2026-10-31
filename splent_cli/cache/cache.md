---
layout: default
title: Cache
parent: SPLENT CLI
has_children: true
permalink: /cli/cache
nav_order: 14
---

# Cache
{: .no_toc }

## Introduction

Every feature version a product pins lives in `.splent_cache/features/` as a read-only snapshot. The cache commands show what is there, which products use it, and delete what you no longer need. [SPLENT Cache](/cache) explains how products link to it.

```bash
splent cache:status
```

<figure class="splent-figure">
<svg viewBox="0 0 760 316" role="img" aria-labelledby="cc-fig-title">
  <title id="cc-fig-title">Products pin cache entries, and an entry nobody pins is an orphan</title>
  <defs>
    <marker id="cc-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PRODUCTS</text>
  <rect x="20" y="36" width="200" height="264" rx="12" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="36" y="62" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">&lt;product&gt;/</text>
  <rect x="36" y="84" width="168" height="80" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="52" y="118" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">pyproject.toml</text>
  <text x="52" y="140" font-size="12" fill="var(--fg-muted)">pins the versions</text>
  <rect x="36" y="204" width="168" height="80" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="52" y="238" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">features/</text>
  <text x="52" y="260" font-size="12" fill="var(--fg-muted)">a link per feature</text>

  <line x1="206" y1="118" x2="304" y2="118" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cc-arrow)"/>
  <text x="262" y="110" text-anchor="middle" font-size="11.5" fill="var(--fg-muted)">pins</text>
  <path d="M 206 244 H 250 V 146 H 304" fill="none" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#cc-arrow)"/>
  <text x="256" y="200" font-size="11.5" fill="var(--fg-muted)">links</text>

  <text x="290" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">THE CACHE</text>
  <rect x="290" y="36" width="240" height="264" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="306" y="62" font-size="12.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">.splent_cache/features/</text>
  <rect x="306" y="84" width="208" height="80" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="320" y="118" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_notes@v1.2.7</text>
  <text x="320" y="140" font-size="12" fill="var(--fg-muted)">in use, cache:prune keeps it</text>
  <rect x="306" y="204" width="208" height="80" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7" stroke-dasharray="5 4"/>
  <text x="320" y="238" font-size="11.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent_feature_notes@v1.0.0</text>
  <text x="320" y="260" font-size="12" fill="var(--fg-muted)">orphan, no product pins it</text>

  <text x="560" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">COMMANDS</text>
  <rect x="560" y="36" width="180" height="80" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="576" y="58" font-size="13" font-weight="600" fill="var(--fg-strong)">Look</text>
  <rect x="560" y="128" width="180" height="80" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="576" y="150" font-size="13" font-weight="600" fill="var(--fg-strong)">Compare with products</text>
  <rect x="560" y="220" width="180" height="80" rx="10" fill="var(--bg-panel)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="576" y="242" font-size="13" font-weight="600" fill="var(--fg-strong)">Delete</text>
  <g font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">
    <text x="576" y="78">cache:status</text>
    <text x="576" y="94">cache:size</text>
    <text x="576" y="110">cache:versions</text>
    <text x="576" y="170">cache:usage</text>
    <text x="576" y="186">cache:orphans</text>
    <text x="576" y="202">cache:outdated</text>
    <text x="576" y="264">cache:prune</text>
    <text x="576" y="282">cache:clear</text>
  </g>
  <text x="728" y="264" text-anchor="end" font-size="11.5" fill="var(--fg-muted)">orphans</text>
  <text x="728" y="282" text-anchor="end" font-size="11.5" fill="var(--fg-muted)">any scope</text>
</svg>
<figcaption>A product pins a version and links to its snapshot. An entry no product pins is an orphan, the only kind cache:prune deletes.</figcaption>
</figure>

| Command | What it does |
|---------|--------------|
| [`cache:status`](/cli/cache/status) | Every entry, pinned in the cache or editable at the workspace root |
| [`cache:orphans`](/cli/cache/orphans) | Entries no product references |
| [`cache:versions`](/cli/cache/versions) | Every cached version of one feature |
| [`cache:usage`](/cli/cache/usage) | Which products declare each feature |
| [`cache:size`](/cli/cache/size) | Disk usage per namespace and entry |
| [`cache:outdated`](/cli/cache/outdated) | Products on an older version than one in the cache |
| [`cache:prune`](/cli/cache/prune) | Deletes the orphans and the broken links |
| [`cache:clear`](/cli/cache/clear) | Deletes the whole cache, one namespace or one feature |

---

## Pruning or clearing

`cache:prune` deletes only what no product pins. `cache:clear` deletes whatever you name, in use or not.

Both work on `features/` only. They never touch `.splent_cache/spls/` or `.splent_cache/marketplace/`.
