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

## Introduction

`feature:attach` pins a released version of a feature in the selected product. It fetches the release into the cache when it is not there, declares `<feature>@<version>` and installs it in the running app. Use it to adopt a release, or to move a pin to a newer one.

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
<figcaption>The product links to a read-only snapshot of the release in the cache, fetched from the forge the first time.</figcaption>
</figure>

A release that is not in the cache yet is cloned from its tag first, after the line `splent_feature_notes@v1.2.0 is not in the cache yet, fetching it.`

The app picks the feature up without a restart or a `product:derive`. Only the entries this command writes change in `pyproject.toml`. Comments, blank lines, key order and quote style stay as they were.

The namespace is optional. `splent feature:attach splent_feature_notes v1.2.0` means `splent-io`.

---

## Moving a pin to a new release

```bash
splent feature:attach splent-io/splent_feature_notes v1.3.0
```

The new version takes the old one's place in the same list, next to its neighbours and the comment above them. The old symlink and manifest entry go.

```
  replacing splent-io/splent_feature_notes@v1.2.0 in features
  notes@v1.3.0 attached
```

A feature already in `features_dev` or `features_prod` stays there, and the line ends with `(kept in features_dev)`.

---

## Attaching for one environment

```bash
splent feature:attach splent-io/splent_feature_fake_users v0.3.1 --dev
```

`--dev` declares it in `features_dev` and `--prod` in `features_prod`. Without either, the `env` of the release's contract decides, and says so.

```
  scope    contract declares env=dev → features_dev
  fake_users@v0.3.1 attached (dev only)
```

---

## Attaching a release with a PyPI name of its own

A release published under a [PyPI name of its own](/cli/feature/release#a-pypi-name-of-your-own) keeps its import name in the pin. The PyPI name goes to `[tool.splent.distributions]`, so the production image knows what to install.

```toml
[tool.splent.distributions]
splent_feature_notes = "splent-feature-notes-alice"
```

```
  pypi     notes is published on PyPI as splent-feature-notes-alice
```

[`feature:detach`](/cli/feature/detach) and [`feature:remove`](/cli/feature/remove) drop the entry again.

---

## Advanced

{: .note }
> A product that keeps a deploy bundle gets it written again for the new pin. See [After a pin changes](/cli/product/build#after-a-pin-changes).

{: .note }
> `feature:release --attach` and `feature:install --pinned` attach the same way.

---

## Reference

### Arguments and options

| Argument or option | Description |
|--------------------|-------------|
| `FEATURE_IDENTIFIER` | `<namespace>/<feature>`, or `<feature>` for `splent-io` |
| `VERSION` | The release tag, such as `v1.2.0` |
| `--dev` | Declare it in `features_dev` |
| `--prod` | Declare it in `features_prod` |

### What changes

| Where | Change |
|-------|--------|
| `.splent_cache/features/<ns>/<feature>@<version>/` | The release, cloned from its tag when missing |
| `pyproject.toml` | `<namespace>/<feature>@<version>`, in the namespace spelling the product already uses |
| `[tool.splent.distributions]` | The PyPI name, only when it differs from the feature's |
| `features/<ns>/<feature>@<version>` | A relative symlink to the cached copy |
| `splent.manifest.json` | The feature as `declared`, mode `pinned` |
| Web container | `pip install -e` from the snapshot, then Flask reloads |
| `.forgejo/workflows/` | Rewritten for the new pin, when SPLENT wrote it and nobody edited it |

### Messages

| Message | Exit | What to do |
|---------|------|------------|
| `<feature> has no version <version> on the forge` | 1 | Run `splent feature:versions <feature>` to see the tags |
| `<feature>@<version> could not be fetched` | 1 | Check your access to the forge |
| `<short>@<version> already in <list>.` | 0 | Nothing to do |
| `<path> was left as it was, because <reason>` | 1 | Make the edit by hand. Nothing was written |
| `web container ... is not running; skipping hot reinstall.` | 0 | Start the product with `product:up` |
| `pip install of '<feature>' failed in web container` | 1 | Read pip's error printed under it |

---

## Requirements

- A selected product (`SPLENT_APP`, see [`product:select`](/cli/product/select)).
- The version in `.splent_cache`, or tagged on the forge.

---

## See also

- [`feature:add`](/cli/feature/add) adds the editable copy instead.
- [`feature:detach`](/cli/feature/detach) undoes this command.
- [`feature:versions`](/cli/feature/versions) lists the releases you can attach.
- [`product:resolve`](/cli/product/resolve) installs every declared feature.
