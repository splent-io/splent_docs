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

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

An SPL is your product line. Its UVL model says which features exist and how they combine. These commands create, edit, query, test and publish it.

| Command | Description |
|---------|-------------|
| [spl:create](/cli/spl/create) | Start a new model in its own working copy |
| [spl:list](/cli/spl/list) | List the models this workspace knows |
| [spl:info](/cli/spl/info) | Show where one model lives and what points at it |
| [spl:features](/cli/spl/features) | List the features of a model |
| [spl:add-feature](/cli/spl/add-feature) | Add a feature, with the constraints its code implies |
| [spl:remove-feature](/cli/spl/remove-feature) | Remove a feature and the constraints naming it |
| [spl:add-constraints](/cli/spl/add-constraints) | Add the constraints the code needs and the model lacks |
| [spl:deps](/cli/spl/deps) | Show what a feature requires, or what requires it |
| [spl:configurations](/cli/spl/configurations) | Count and list the valid configurations |
| [spl:test](/cli/spl/test) | Test a sample of the products a line allows, and find which feature a failure depends on |
| [spl:release](/cli/spl/release) | Put together the next release of a line, with versions tested together |
| [spl:log](/cli/spl/log) | Show the releases of a line and what each changed |
| [spl:diff](/cli/spl/diff) | Compare two releases of a line |
| [spl:blame](/cli/spl/blame) | Say which release brought each feature to its version |
| [spl:ci](/cli/spl/ci) | Write the workflow that tests a line and prepares its releases |
| [spl:fetch](/cli/spl/fetch) | Download a model from UVLHub by DOI |
| [spl:publish](/cli/spl/publish) | Publish a model through the marketplace |
| [spl:pin](/cli/spl/pin) | Record the model's DOI in the active product |
| [spl:outdated](/cli/spl/outdated) | Report products pinned to an older model |

---

## Where a model lives
{: #where-a-model-lives }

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
</figure>

Every `spl:*` command, and every product derivation, looks for a model in this order.

| Place | Path | What it is |
|-------|------|------------|
| Working copy | `splent_spl_<name>/` | Your own repository, where you edit the model. Nothing overwrites it |
| Cache | `.splent_cache/spls/<name>@<version>/` | A downloaded release. Deleting it costs one download |
| UVLHub | by DOI | Where published models live. A download lands in the cache |

A trailing `_spl` is dropped from the working copy's directory, so `my_spl` lives in `splent_spl_my/`. A clone named `splent_spl_my_spl/` is found too, and so is a folder of any other name whose `metadata.toml` says `name = "my_spl"` under `[spl]`.

A cache entry is keyed on the version the pin records, else on the DOI (`my_spl@10.5281_zenodo.10000003/`), else on the bare name.

Downloading needs the DOI, which each product records in its `pyproject.toml` with [`spl:pin`](/cli/spl/pin).

{: .note }
> The CLI ships a pin for `sample_splent_spl`, the line the tutorials use, so `splent spl:fetch sample_splent_spl` works in a fresh workspace. Any product, working copy or cache entry that records something else for that name wins over it.

---

## Reading and writing

| To | Use | You need |
|----|-----|----------|
| Read a model | [`spl:fetch`](/cli/spl/fetch), straight from UVLHub | Nothing, no account |
| Publish a model | [`spl:publish`](/cli/spl/publish), through the marketplace | [`splent login`](/cli/marketplace/login) |

The marketplace holds the only UVLHub key, so you never create one.
