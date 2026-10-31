---
layout: default
title: feature:add
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/add
nav_order: 4
---

# feature:add
{: .no_toc }

## Introduction

`feature:add` puts a feature you are developing into the selected product. The product links to the editable copy at the workspace root, so every edit you make there is what the app runs. Use it right after [`feature:create`](/cli/feature/create).

```bash
splent feature:add splent-io/splent_feature_notes
```

```
  notes added to features
    reinstalling in web container...
  done.
```

<figure class="splent-figure">
<svg viewBox="0 0 760 300" role="img" aria-labelledby="fadd-fig-title">
  <title id="fadd-fig-title">What feature:add changes in the product</title>
  <defs>
    <marker id="fadd-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <text x="20" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">SOURCE</text>
  <text x="260" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">PRODUCT</text>
  <text x="590" y="24" font-size="11" letter-spacing="1.5" fill="var(--fg-muted)">RUNNING APP</text>

  <rect x="20" y="128" width="200" height="96" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="120" y="156" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Workspace root</text>
  <text x="120" y="180" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">&lt;feature&gt;/</text>
  <text x="120" y="202" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the copy you edit</text>

  <rect x="260" y="40" width="290" height="244" rx="12" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="278" y="64" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">&lt;product&gt;/</text>
  <rect x="276" y="80" width="258" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="290" y="103" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">pyproject.toml</text>
  <text x="290" y="122" font-size="12" fill="var(--fg-muted)">the entry, in a features list</text>
  <rect x="276" y="148" width="258" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="290" y="171" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">features/&lt;ns&gt;/&lt;feature&gt;</text>
  <text x="290" y="190" font-size="12" fill="var(--fg-muted)">a symlink to the copy</text>
  <rect x="276" y="216" width="258" height="56" rx="8" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.35"/>
  <text x="290" y="239" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">splent.manifest.json</text>
  <text x="290" y="258" font-size="12" fill="var(--fg-muted)">declared, mode editable</text>

  <line x1="274" y1="176" x2="224" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fadd-arrow)"/>
  <line x1="552" y1="176" x2="586" y2="176" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#fadd-arrow)"/>

  <rect x="590" y="128" width="150" height="96" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="665" y="156" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Web container</text>
  <text x="665" y="180" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg)">pip install -e</text>
  <text x="665" y="202" text-anchor="middle" font-size="12" fill="var(--fg-muted)">then Flask reloads</text>
</svg>
<figcaption>The product links to the copy at the workspace root, so every edit you make there is what the app runs.</figcaption>
</figure>

The feature is declared in the product's `pyproject.toml`, linked under `features/` and reinstalled in the running web container. Flask reloads, so you need no restart and no `product:derive`.

Only the entry this command writes changes in `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were.

---

## Adding a feature for one environment

```bash
splent feature:add splent-io/splent_feature_notes --dev
```

`--dev` declares it in `features_dev` and `--prod` in `features_prod`.

Without either, the `env` of the feature's contract decides, and says so.

```
  scope    contract declares env=dev → features_dev
  fake_users added to features_dev (dev only)
```

A feature whose contract sets no `env` keeps the lists it is already in. A new one goes to `features`, for every environment.

---

## Turning a pinned feature into an editable one

```bash
splent feature:add splent-io/splent_feature_notes
```

When the product pins a release, such as `splent-io/splent_feature_notes@v1.2.0`, the pin is replaced by the editable entry. Its symlink and manifest entry go with it.

```
  replacing splent-io/splent_feature_notes@v1.2.0 in features
  notes added to features
```

[`feature:unlock`](/cli/feature/unlock) does the same, and makes the working copy for you from the pinned release.

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `--dev` | Declare it in `features_dev` |
| `--prod` | Declare it in `features_prod` |

### What changes

| Where | Change |
|-------|--------|
| `pyproject.toml` | `<namespace>/<feature>` in the chosen list, in the namespace spelling the product already uses (`splent-io` or `splent_io`) |
| `features/<namespace>/<feature>` | A relative symlink to `<workspace>/<feature>/` |
| `splent.manifest.json` | The feature as `declared`, mode `editable` |
| Web container | `pip install -e`, then a touch of the app's `__init__.py` so Flask reloads |
| `.forgejo/workflows/` | Rewritten for the new feature, when SPLENT wrote it and nobody edited it |

### Messages

| Message | Exit | What to do |
|---------|------|------------|
| `Invalid format. Use: <namespace>/<feature_name>` | 1 | Pass the namespace too |
| `<feature> not found at workspace root.` | 1 | Create it with `feature:create`, or clone it with `feature:clone` |
| `<short> already in <list>.` | 0 | Nothing to do |
| `<path> was left as it was, because <reason>` | 1 | Make the edit by hand. Nothing was written |
| `web container ... is not running; skipping hot reinstall.` | 0 | Start the product with `product:up` |
| `pip install of '<feature>' failed in web container` | 1 | Read pip's error printed under it |

---

## Requirements

- A selected product (`SPLENT_APP`, see [`product:select`](/cli/product/select)).
- The feature at the workspace root, `<workspace>/<feature>/`.

---

## See also

- [`feature:attach`](/cli/feature/attach) adds a released version instead.
- [`feature:remove`](/cli/feature/remove) undoes this command.
- [`feature:install`](/cli/feature/install) finds the feature, adds it and migrates in one step.
- [`product:resolve`](/cli/product/resolve) recreates every symlink of the product.
