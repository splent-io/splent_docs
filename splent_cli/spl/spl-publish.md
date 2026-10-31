---
layout: default
title: "spl:publish"
parent: SPL
grand_parent: SPLENT CLI
permalink: /cli/spl/publish
nav_order: 11
---

# spl:publish
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

`spl:publish` publishes your product line's model through the marketplace and records the DOI it gets. The marketplace holds one UVLHub key for everybody, so all you need is [`splent login`](/cli/marketplace/login).

```bash
splent spl:publish my_spl
```

```
  Release 3 accepted. Minting its DOI, which usually takes a minute or two.
  DOI        10.5281/zenodo.10000003
  Version    3
  File       my_spl.uvl
  Checked    the published file matches the model that was sent
  Recorded   /workspace/splent_spl_my/metadata.toml

  Products pinning this model, none of them updated here:
    my_product  2
  Move one forward with: SPLENT_APP=<product> splent spl:pin my_spl

  'my_spl' published (DOI 10.5281/zenodo.10000003).
```

<figure class="splent-figure">
<svg viewBox="0 0 760 250" role="img" aria-labelledby="sp-fig-title">
  <title id="sp-fig-title">How spl:publish reaches UVLHub and what it writes</title>
  <defs>
    <marker id="sp-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fg-muted)"/>
    </marker>
  </defs>

  <rect x="20" y="36" width="130" height="76" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="85" y="66" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Your model</text>
  <text x="85" y="88" text-anchor="middle" font-size="12" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">&lt;spl&gt;.uvl</text>

  <rect x="174" y="36" width="150" height="76" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="249" y="66" text-anchor="middle" font-size="13" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--brand-strong)">spl:publish</text>
  <text x="249" y="88" text-anchor="middle" font-size="12" fill="var(--fg-muted)">your login token</text>

  <rect x="420" y="36" width="150" height="76" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="495" y="66" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Marketplace</text>
  <text x="495" y="88" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the one UVLHub key</text>

  <rect x="594" y="36" width="146" height="76" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="667" y="66" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">UVLHub</text>
  <text x="667" y="88" text-anchor="middle" font-size="12" fill="var(--fg-muted)">mints the DOI</text>

  <line x1="152" y1="74" x2="170" y2="74" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#sp-arrow)"/>
  <line x1="572" y1="74" x2="590" y2="74" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#sp-arrow)"/>
  <line x1="326" y1="62" x2="416" y2="62" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#sp-arrow)"/>
  <text x="372" y="52" text-anchor="middle" font-size="12" fill="var(--fg)">sends .uvl</text>
  <line x1="418" y1="88" x2="328" y2="88" stroke="var(--fg-muted)" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#sp-arrow)"/>
  <text x="372" y="108" text-anchor="middle" font-size="12" fill="var(--fg)">polls for DOI</text>

  <path d="M 249 114 V 146" fill="none" stroke="var(--fg-muted)" stroke-width="2"/>
  <path d="M 130 146 H 622" fill="none" stroke="var(--fg-muted)" stroke-width="2"/>
  <line x1="130" y1="146" x2="130" y2="166" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#sp-arrow)"/>
  <line x1="372" y1="146" x2="372" y2="166" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#sp-arrow)"/>
  <line x1="622" y1="146" x2="622" y2="166" stroke="var(--fg-muted)" stroke-width="2" marker-end="url(#sp-arrow)"/>

  <rect x="20" y="170" width="220" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.4"/>
  <text x="130" y="196" text-anchor="middle" font-size="12.5" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">metadata.toml</text>
  <text x="130" y="216" text-anchor="middle" font-size="12" fill="var(--fg-muted)">the DOI, in the working copy</text>

  <rect x="262" y="170" width="220" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.5" stroke-dasharray="4 4"/>
  <text x="372" y="196" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Products</text>
  <text x="372" y="216" text-anchor="middle" font-size="12" fill="var(--fg-muted)">keep their pin, listed</text>

  <rect x="504" y="170" width="236" height="64" rx="10" fill="var(--bg-panel)" stroke="var(--fg-muted)" stroke-opacity="0.35"/>
  <text x="622" y="196" text-anchor="middle" font-size="13" font-weight="600" fill="var(--fg-strong)">Index rebuild</text>
  <text x="622" y="216" text-anchor="middle" font-size="12" fill="var(--fg-muted)">requested, best effort</text>
</svg>
<figcaption>The command sends the model with your login token, the marketplace publishes it with its own key, and the DOI it reports is written to the working copy.</figcaption>
</figure>

A new line gets a DOI, a known line a new version of it. No product moves. Move each one with [`spl:pin`](/cli/spl/pin) when you are ready. `SPLENT_APP=<product>` names it for [one command](/cli/product/select#another-product-for-one-command) and keeps your selection.

---

## Checking before you publish

```bash
splent spl:publish my_spl --dry-run
```

```
  Local UVL  /workspace/splent_spl_my/my_spl.uvl
  Registry   https://marketplace.splent.io (default)
  Token      file /workspace/.splent/credentials.json
  ...
  Dry run: nothing was changed.
```

It shows the model, marketplace and token it would use, without touching the network or `metadata.toml`.

---

## Waiting for the DOI
{: #waiting-for-the-doi }

Minting can take minutes. The command asks every five seconds and prints `Still minting` every 30.

| The release | What the command does |
|-------------|-----------------------|
| Is published | Prints the DOI and records it |
| Is refused | Prints the reason and exits 1. Nothing was minted |
| Is still minting after 20 minutes | Exits 1. The marketplace carries on |
| Lost track of its mint for 5 minutes | Exits 1. The marketplace keeps looking for the DOI |

Nothing local is written before the release is published, so stopping early, Ctrl+C included, loses nothing. **Running it again is always safe.** The marketplace never mints two DOIs for the same model.

---

## What it reads and records

The working copy's `<spl>.uvl` is published whenever the working copy exists, else the cached model. The file must be named exactly `<spl>.uvl`, or it is refused before any network call.

The DOI goes to the working copy's `metadata.toml`, created if missing, under `[spl.uvl]`, as `doi`, `file`, and `concept_doi` and `version` when reported. The cache is never written, so without a working copy nothing local records the DOI.

{: .warning }
> If the DOI cannot be recorded, it is still minted. The command prints the lines to add by hand under `[spl.uvl]` and exits 0.

---

## Publishing quotas
{: #publishing-quotas }

The marketplace counts releases over a window, 24 hours by default, for each line, each account and in all. Over any of them, the release is refused and nothing is minted.

```
  The marketplace's publishing quota is spent.
  'my_spl' has had as many releases as it can in 24 hours.
  The next release can go at the latest in about 24 hours, when the oldest release it counts leaves its window.
```

Nothing says beforehand how much is left. A quota is not rate limiting, which clears on its own in a moment.

---

## Advanced

{: .note }
> The last step asks the forge to rebuild the marketplace index (`build-index.yml` in `splent-io/splent_index`, overridden by `SPLENT_INDEX_WORKFLOW`, `SPLENT_INDEX_REPO` and `SPLENT_INDEX_REF`). It needs `SPLENT_FORGE_TOKEN`, or `GITHUB_TOKEN`, with write access there. Without it, a yellow `index` line says the index catches up on its own, and the publication still succeeds.

{: .note }
> How the marketplace settles a mint it lost track of is in [Publishing your feature](/marketplace/publishing).

---

## Reference

### Options

| Option | Description |
|--------|-------------|
| `--registry URL` | The marketplace to publish to. Defaults to `SPLENT_MARKETPLACE_URL`, then `https://marketplace.splent.io` |
| `--dry-run` | Show what would be done, without touching the network or `metadata.toml` |

### Results

| Situation | Exit | What to do |
|-----------|------|------------|
| `This exact model was already published` | 0 | Nothing. You get its DOI |
| No local model | 1 | Create the model, or fetch it. The paths it looked in are listed |
| `Not logged in to <url>` | 1 | Run [`splent login`](/cli/marketplace/login) |
| Token expired or revoked | 1 | Log in again, or replace `SPLENT_MARKETPLACE_TOKEN` |
| `This marketplace is not accepting publications.` | 1 | Publishing is off there. Retrying will not help |
| Another release of the line is minting | 1 | Publish again once it settles |
| Publishing quota spent | 1 | See [Publishing quotas](#publishing-quotas) |
| Release refused, or not settled in time | 1 | See [Waiting for the DOI](#waiting-for-the-doi) |
| `The marketplace accepted the release but reported no DOI.` | 1 | Check the line's marketplace page before publishing again |
| No answer within 60 seconds of the upload | 1 | It may have completed. Publish again, it is safe |
| Stopped with Ctrl+C | 130 | Publish again to pick up the DOI |

---

## Requirements

- [`splent login`](/cli/marketplace/login) to that marketplace. A product may be selected or not.

---

## See also

- [`spl:fetch`](/cli/spl/fetch) reads a model by DOI, with no account.
- [`spl:outdated`](/cli/spl/outdated) lists the products that fell behind.
