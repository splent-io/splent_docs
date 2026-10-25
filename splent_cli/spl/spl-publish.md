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

Publishes the UVL model of an SPL **through the marketplace** and records the DOI it reports. The marketplace holds one UVLHub key for everybody, so you only need [`splent login`](/cli/marketplace/login) and never generate a key of your own. Publishing mints a DOI and moves no product.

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

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
1. TOC
{:toc}
</details>

---

## Example

```
splent spl:publish cms_spl

  Publishing cms_spl to https://marketplace.splent.io

  Release 3 accepted. Minting its DOI, which usually takes a minute or two.
  Still minting (30s).
  DOI         10.5281/zenodo.21610307
  Concept DOI 10.5281/zenodo.21610306
  Version     v3
  File        cms_spl.uvl
  Checked     the published file matches the model that was sent
  Recorded    /workspace/splent_spl_cms/metadata.toml

  'cms_spl' published (DOI 10.5281/zenodo.21610307).
```

Run it with `--dry-run` first to see the model it picked, the registry it resolved and whether you are logged in.

## Options

| Option | Description |
|--------|-------------|
| `--registry URL` | The marketplace to publish to. Defaults to `SPLENT_MARKETPLACE_URL`, then `https://marketplace.splent.io`. |
| `--dry-run` | Show what would be done without touching the network or `metadata.toml`. |

The model belongs to the workspace, not to a product, so it runs whether or not a product is selected and leaves the selection as it is. Before CLI 1.45 it ran only detached, and publishing meant deselecting the product every other command and agent of the workspace was using.

---

## What it does

1. Finds the local model (see [where the model is read from](#where-the-model-is-read-from)).
2. Sends it to the marketplace with the token `splent login` stored.
3. Waits for the DOI, polling every five seconds (see [waiting for the DOI](#waiting-for-the-doi)).
4. Records the DOI in the working copy's `metadata.toml`.
5. Names the products that pin the model, without changing any.
6. Asks for a marketplace index rebuild.

Reading a model needs no account. [`spl:fetch`](/cli/spl/fetch) downloads it from UVLHub by DOI, and `UVLHUB_URL` points those reads at another instance. Nothing reads a `UVLHUB_API_KEY` variable.

### On the marketplace

| The marketplace sees | What it does |
|----------------------|--------------|
| A line it has never seen | Creates a dataset and mints a DOI |
| A line it knows | Publishes a new version of the DOI it holds |
| Bytes it has already published | Answers with that DOI, reported as `idempotent` |

It checks the published file byte for byte against what was sent and reports `match`, `mismatch`, `pending`, `unknown` or `imported`, which the command prints in plain words on the `Checked` line. It mints one release of a line at a time, each on top of the one before, so a second model sent while the first is minting is refused until the first settles.

---

## Waiting for the DOI
{: #waiting-for-the-doi }

Minting is UVLHub waiting on Zenodo, six calls in a row for a new version, which can take minutes. So the command asks the marketplace to answer as soon as the release is reserved (`Prefer: respond-async`) and then asks every five seconds how it is going. A marketplace that ignores the header answers once the DOI exists, and the command handles both answers.

```
  Release 3 accepted. Minting its DOI, which usually takes a minute or two.
  Still minting (30s).
  Still minting (1m 00s).
```

| The release | What the command does |
|-------------|-----------------------|
| Is published | Prints the DOI and records it |
| Is refused | Says nothing was minted, prints the reason and exits 1 |
| Is still minting after 20 minutes | Stops waiting and exits 1. The marketplace carries on |
| Lost track of its mint for 5 minutes | Stops waiting and exits 1. The marketplace keeps looking for the DOI |

Nothing local is written until the release is published, so stopping early loses nothing, Ctrl+C included (exit 130).

**Running the same command again is always safe.** The marketplace never mints two DOIs for the same bytes. A published model is answered with its DOI, a model still minting is refused until it settles, and a model whose mint lost track is looked for first.

### When a mint loses track

If UVLHub does not answer the minting call, or the marketplace restarts during it, nobody knows whether a DOI exists. The marketplace does not send the model again. It walks the versions of the line's dataset on UVLHub, downloads every DOI it has not recorded, and settles the release as published only when the served bytes hash to the bytes you sent. It looks again each time somebody asks about the release (at most once a minute) and each time the same model is sent. An administrator can reconcile every such release at once with `splent feature:spl_registry reconcile`, the command of the marketplace's [splent_feature_spl_registry](https://git.splent.io/splent-io/splent_feature_spl_registry).

---

## Where the model is read from

1. **The working copy**, `splent_spl_<name>/<spl>.uvl`. While it exists it is the only place looked at, since the cache may hold an older model and publishing it would record the new DOI next to bytes that are not there.
2. **The cache**, `.splent_cache/spls/<spl>@<version or DOI>/<spl>.uvl` (plain `<spl>/` when the pin records neither), only when there is no working copy. This lets a machine that never authored the model push a fix.

When neither exists, the command lists every path it looked in and stops.

Only `spl:publish` needs the file named exactly `<spl>.uvl`. Every other `spl:*` command and product derivation accept any `*.uvl` in the working copy. A working copy whose model has another name is refused before any network call, `--dry-run` included, with exit code 1.

```
  No cms_spl.uvl in the working copy /workspace/splent_spl_cms.
     Found cms.uvl.
     Rename the model to cms_spl.uvl to publish it. While a working copy exists it is what gets published, never the cache.
```

With no `*.uvl` at all, the second and third lines are replaced by this one.

```
     Put the model there as cms_spl.uvl. While a working copy exists the cache is never published.
```

---

## What it writes locally

Only the working copy's `metadata.toml`, only under `[spl.uvl]`, and only when the marketplace reports the name of the file it stored.

- `doi` and `file`, the file name the server reports, which may differ from the local one.
- `concept_doi` and `version` when reported. Empty values are skipped, so a recorded concept DOI is never erased.

A working copy without `metadata.toml` gets one with the name, `doi`, `concept_doi`, `version` and `file`. The edit is text level, so comments and formatting survive. It is backed by a `.bak` copy, written atomically and re-parsed to confirm the values, and the original is restored on any failure.

The cache is never written, since a DOI there would be lost when the cache is cleared. Without a working copy nothing local records the DOI and the command says so. Products that derive from the line need it in their own `[tool.splent.spl_model]`, see [`spl:pin`](/cli/spl/pin).

## Products are not moved

Every product keeps deriving from the version it pins. The command ends by naming them.

```
  Products pinning this model, none of them updated here:
    innosoft_app  v2
    diversolab_app  v2
  Move one forward with: SPLENT_APP=<product> splent spl:pin cms_spl
```

`SPLENT_APP=<product>` names the product for that one command, see [Another product for one command](/cli/product/select#another-product-for-one-command).

See [`spl:pin`](/cli/spl/pin) and [`spl:outdated`](/cli/spl/outdated).

## The index rebuild

The last step asks the forge to run the index build workflow, `build-index.yml` in `splent-io/splent_index` (override with `SPLENT_INDEX_REPO`, `SPLENT_INDEX_WORKFLOW` and `SPLENT_INDEX_REF`), so the model shows in the marketplace within minutes. It needs `SPLENT_FORGE_TOKEN`, or `GITHUB_TOKEN`, with write access to the index repository. It is best effort. Without a token, or when the forge refuses, a yellow `index` line says the index will catch up on its own schedule, and the publication still succeeds.

---

## Special cases

| Situation | What happens |
|-----------|--------------|
| No local model | Every candidate path is listed, with how to create or fetch one |
| Not logged in | Refused before sending anything, pointing at `splent login` |
| Token expired or revoked | Reported, and the stored credential is dropped so the next run says "not logged in". A token from `SPLENT_MARKETPLACE_TOKEN` is only reported, since the CLI does not manage it |
| Publishing switched off on that marketplace | Reported apart from a server error, since retrying will not help |
| Another release of the line still minting | Refused until it settles |
| A publishing quota is spent | Refused with nothing minted, see [Publishing quotas](#publishing-quotas) |
| Published but no DOI reported | A failure, since nothing usable came back |
| The DOI cannot be recorded | The DOI is minted, so the command prints what to record by hand under `[spl.uvl]` and exits 0 |
| Upload sent, no answer within 60 seconds | Not reported as unreachable, since the release may have completed. Publishing again is safe |

```
  The DOI could not be recorded in /workspace/splent_spl_cms/metadata.toml (<reason>).
     Record it by hand under [spl.uvl] in that file.
       doi = "10.5281/zenodo.21610307"
       file = "cms_spl.uvl"
       concept_doi = "10.5281/zenodo.21610306"
       version = "v3"
```

The `concept_doi` and `version` lines appear only when the marketplace reported them.

```
  Unexpected marketplace error (no status).
  The upload of cms_spl was sent to the marketplace at https://marketplace.splent.io but no answer came back within 60 seconds. The release may have completed. Publishing the same model again is safe. The marketplace answers it with the DOI it minted and never mints a second one.
  Retry the command, and report it if it happens again.
```

## Publishing quotas

The marketplace publishes on one UVLHub key for everybody, so it counts releases over a window, 24 hours by default: those of each product line, of each account and of the whole marketplace. A release over any of them is refused with `429` and nothing is minted. The command names the quota the marketplace says is spent, and when the next release can go at the latest, which is the window the marketplace sends.

```
  The marketplace's publishing quota is spent.
  'openhubs_spl' has had as many releases as it can in 24 hours.
  The next release can go at the latest in about 24 hours, when the oldest release it counts leaves its window.
  Nothing was published, and nothing is wrong with your sign-in: the quota counts
  releases, not attempts to sign in.
```

A quota is not throttling, which the command reports as rate limiting and which a retry in a moment clears. The marketplace has no endpoint that says how much of a quota is left, so `--dry-run` only says a real run may be refused for one.

## See also

- [`spl:fetch`](/cli/spl/fetch) reads a model by DOI, with no account.
- [`spl:pin`](/cli/spl/pin) moves a product onto the new model.
- [`spl:outdated`](/cli/spl/outdated) lists the products that fell behind.
