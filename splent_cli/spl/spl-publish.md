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

`spl:publish` publishes your product line's model through the marketplace and records the DOI it gets. The marketplace holds one UVLHub key for everybody, so all you need is [`splent login`](/cli/marketplace/login). Publishing mints a DOI and moves no product.

```bash
splent spl:publish my_spl
```

```
  Publishing my_spl to https://marketplace.splent.io

  Release 3 accepted. Minting its DOI, which usually takes a minute or two.
  Still minting (30s).
  DOI        10.5281/zenodo.10000003
  Version    3
  File       my_spl.uvl
  Checked    the published file matches the model that was sent
  Recorded   /workspace/splent_spl_my/metadata.toml

  Products pinning this model, none of them updated here:
    my_product  2
  Move one forward with: SPLENT_APP=<product> splent spl:pin my_spl
  index    marketplace index rebuild requested, so this version appears there within a couple of minutes.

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

A new line gets a new DOI, a known line a new version of its DOI. A model already published is answered with its DOI, and nothing is minted.

---

## Checking before you publish

```bash
splent spl:publish my_spl --dry-run
```

```
  spl:publish my_spl (dry run)

  Local UVL  /workspace/splent_spl_my/my_spl.uvl
  Registry   https://marketplace.splent.io (default)
  Token      file /workspace/.splent/credentials.json

  Would POST the model to /api/v1/spls/<name>/releases and:
  ...
  Dry run: nothing was changed.
```

It shows the model it picked, the marketplace and the token, without touching the network or `metadata.toml`.

---

## Waiting for the DOI
{: #waiting-for-the-doi }

Minting can take minutes. The command asks the marketplace every five seconds, and prints `Still minting` every 30.

| The release | What the command does |
|-------------|-----------------------|
| Is published | Prints the DOI and records it |
| Is refused | Prints the reason, says nothing was minted and exits 1 |
| Is still minting after 20 minutes | Stops waiting and exits 1. The marketplace carries on |
| Lost track of its mint for 5 minutes | Stops waiting and exits 1. The marketplace keeps looking for the DOI |

Nothing local is written until the release is published, so stopping early, Ctrl+C included, loses nothing.

**Running the same command again is always safe.** The marketplace never mints two DOIs for the same model, and answers a published one with its DOI. It mints one release of a line at a time, so another model sent meanwhile is refused until the first settles.

---

## Where the model is read from

The working copy, `splent_spl_my/my_spl.uvl`, is published whenever it exists. The cache is used only without one, which lets a machine that never authored the model publish a fix.

The file must be named exactly `<spl>.uvl`. A working copy holding `model.uvl` instead is refused before any network call, `--dry-run` included, with `Rename the model to my_spl.uvl to publish it.`

---

## What it records

The DOI goes to the working copy's `metadata.toml`, under `[spl.uvl]`, as `doi` and `file`, plus `concept_doi` and `version` when the marketplace reports them. Comments and formatting survive.

The cache is never written, since clearing it would lose the DOI. Without a working copy, nothing local records it and the command says so.

{: .warning }
> If the DOI cannot be recorded, it is still minted. The command prints the `doi`, `file` and any `concept_doi` and `version` lines to add by hand under `[spl.uvl]`, and exits 0.

---

## Moving your products to the new version

```bash
SPLENT_APP=my_product splent spl:pin my_spl
```

Every product keeps the version it pins, and the command lists them. Move each one with [`spl:pin`](/cli/spl/pin) when you are ready. `SPLENT_APP=<product>` names the product for [this one command](/cli/product/select#another-product-for-one-command) and keeps your selection.

---

## Publishing to another marketplace

```bash
splent spl:publish my_spl --registry http://localhost:5818
```

Without `--registry`, `SPLENT_MARKETPLACE_URL` decides, then `https://marketplace.splent.io`. Log in to that marketplace first.

---

## Publishing quotas
{: #publishing-quotas }

The marketplace counts releases over a window, 24 hours by default, for each line, for each account and for the whole marketplace. A release over any of them is refused and nothing is minted.

```
  The marketplace's publishing quota is spent.
  'my_spl' has had as many releases as it can in 24 hours.
  The next release can go at the latest in about 24 hours, when the oldest release it counts leaves its window.
  Nothing was published, and nothing is wrong with your sign-in: the quota counts
  releases, not attempts to sign in.
```

The second line comes from the marketplace and names the spent quota. Nothing says beforehand how much is left, so `--dry-run` only warns that a real run may be refused. A quota is not rate limiting, which clears on its own in a moment.

---

## Advanced

{: .note }
> The last step asks the forge to rebuild the marketplace index (`build-index.yml` in `splent-io/splent_index`, overridden by `SPLENT_INDEX_WORKFLOW`, `SPLENT_INDEX_REPO` and `SPLENT_INDEX_REF`). It needs `SPLENT_FORGE_TOKEN`, or `GITHUB_TOKEN`, with write access there. Without it, a yellow `index` line says the index catches up on its own schedule, and the publication still succeeds.

{: .note }
> Reading a model needs no account, see [`spl:fetch`](/cli/spl/fetch). How the marketplace settles a mint it lost track of is in [Publishing your feature](/marketplace/publishing).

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
| `This exact model was already published` | 0 | Nothing. You get the DOI it already had |
| No local model | 1 | It lists every path it looked in. Create the model or fetch it |
| `Not logged in to <url>` | 1 | Run [`splent login`](/cli/marketplace/login) |
| Token expired or revoked | 1 | Log in again. A token from `SPLENT_MARKETPLACE_TOKEN` must be replaced there |
| `This marketplace is not accepting publications.` | 1 | Publishing is switched off there. Retrying will not help |
| Another release of the line is minting | 1 | Wait until it settles, then publish again |
| Publishing quota spent | 1 | Wait for the window, see [Publishing quotas](#publishing-quotas) |
| Release refused, or not settled in time | 1 | See [Waiting for the DOI](#waiting-for-the-doi) |
| `The marketplace accepted the release but reported no DOI.` | 1 | Check the line's page on the marketplace before publishing again |
| No answer within 60 seconds of the upload | 1 | The release may have completed. Publish again, it is safe |
| Stopped with Ctrl+C | 130 | Publish again to pick up the DOI |

---

## Requirements

- [`splent login`](/cli/marketplace/login) to the marketplace you publish to.
- Nothing else. It runs with or without a product selected, and leaves the selection as it is.

---

## See also

- [`spl:fetch`](/cli/spl/fetch) reads a model by DOI, with no account.
- [`spl:pin`](/cli/spl/pin) moves a product onto the new model.
- [`spl:outdated`](/cli/spl/outdated) lists the products that fell behind.
