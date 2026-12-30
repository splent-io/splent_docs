---
layout: default
title: SPLENT CLI
has_children: true
permalink: /cli
nav_order: 6
---

# SPLENT CLI
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

The first word of a command is the layer it manages. The second is what it does there.

<figure class="splent-figure">
<svg viewBox="0 0 560 116" role="img" aria-labelledby="cli-fig-command">
  <title id="cli-fig-command">The two words of a command</title>
  <rect x="20" y="16" width="250" height="56" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <rect x="306" y="16" width="234" height="56" rx="10" fill="var(--accent-soft)" stroke="var(--accent)" stroke-opacity="0.7"/>
  <text x="145" y="51" font-size="22" font-weight="600" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">product</text>
  <text x="288" y="52" font-size="24" font-weight="600" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-muted)">:</text>
  <text x="423" y="51" font-size="22" font-weight="600" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">release</text>
  <text x="145" y="100" font-size="16" text-anchor="middle" fill="var(--fg)">the layer it manages</text>
  <text x="423" y="100" font-size="16" text-anchor="middle" fill="var(--fg)">what it does there</text>
</svg>
<figcaption><code>splent product:release</code> releases a product</figcaption>
</figure>

So `splent feature:release` releases a feature, and `splent spl:release` a line. The [command index](/cli/commands) lists every command in alphabetical order.

---

## The four layers
{: #layers }

SPLENT builds applications out of features. Each layer is made of the one below it.

<figure class="splent-figure">
<svg viewBox="0 0 560 422" role="img" aria-labelledby="cli-fig-layers">
  <title id="cli-fig-layers">The four layers, from everything published down to one feature</title>
  <rect x="20" y="10" width="520" height="78" rx="10" fill="var(--brand-soft)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="280" y="42" font-size="19" font-weight="600" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">ecosystem<tspan fill="var(--fg-muted)">:</tspan></text>
  <text x="280" y="68" font-size="15.5" text-anchor="middle" fill="var(--fg)">everything published</text>
  <text x="280" y="108" font-size="13.5" text-anchor="middle" fill="var(--fg-muted)">is made of</text>
  <rect x="46" y="118" width="468" height="78" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="280" y="150" font-size="19" font-weight="600" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">spl<tspan fill="var(--fg-muted)">:</tspan></text>
  <text x="280" y="176" font-size="15.5" text-anchor="middle" fill="var(--fg)">one product line</text>
  <text x="280" y="216" font-size="13.5" text-anchor="middle" fill="var(--fg-muted)">is made of</text>
  <rect x="72" y="226" width="416" height="78" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="280" y="258" font-size="19" font-weight="600" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">product<tspan fill="var(--fg-muted)">:</tspan></text>
  <text x="280" y="284" font-size="15.5" text-anchor="middle" fill="var(--fg)">one application</text>
  <text x="280" y="324" font-size="13.5" text-anchor="middle" fill="var(--fg-muted)">is made of</text>
  <rect x="98" y="334" width="364" height="78" rx="10" fill="var(--bg-panel)" stroke="var(--brand)" stroke-opacity="0.45"/>
  <text x="280" y="366" font-size="19" font-weight="600" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" fill="var(--fg-strong)">feature<tspan fill="var(--fg-muted)">:</tspan></text>
  <text x="280" y="392" font-size="15.5" text-anchor="middle" fill="var(--fg)">one reusable piece</text>
</svg>
</figure>

| Layer | It manages | Start with |
|-------|------------|------------|
| [`ecosystem:`](/cli/ecosystem) | Every published feature, line and product at once | [`ecosystem:status`](/cli/ecosystem/status) |
| [`spl:`](/cli/spl) | A product line, its model and its releases | [`spl:list`](/cli/spl/list) |
| [`product:`](/cli/product) | An application, from its features to its server | [`product:create`](/cli/product/create) |
| [`feature:`](/cli/feature) | A feature, its code and its contract | [`feature:create`](/cli/feature/create) |

---

## The same verb in each layer
{: #verbs }

A verb means the same wherever it appears, so a command you know tells you the others.

| | Create | Test | Release | Upgrade |
|---|--------|------|---------|---------|
| Ecosystem | | | [`ecosystem:release`](/cli/ecosystem/release) | [`ecosystem:upgrade`](/cli/ecosystem/upgrade) |
| Line | [`spl:create`](/cli/spl/create) | [`spl:test`](/cli/spl/test) | [`spl:release`](/cli/spl/release) | |
| Product | [`product:create`](/cli/product/create) | [`product:test`](/cli/product/test) | [`product:release`](/cli/product/release) | [`product:upgrade`](/cli/product/upgrade) |
| Feature | [`feature:create`](/cli/feature/create) | [`feature:test`](/cli/feature/test) | [`feature:release`](/cli/feature/release) | [`feature:upgrade`](/cli/feature/upgrade) |

A line has no upgrade of its own. `spl:release` tests what is new and puts it in the next release.

---

## The layers underneath
{: #underneath }

These manage what the four stand on.

| Layer | It manages |
|-------|------------|
| [`workspace:`](/cli/workspace) | The folder you work in |
| [`db:`](/cli/database) | The database of the product |
| [`cache:`](/cli/cache) | The copies of features on your computer |
| [`env:`](/cli/env) | Variables and tokens |
| [`check:`](/cli/check) | Whether everything is in order |
| [`marketplace:`](/cli/marketplace) | The index of what is published, and your session there |
| [`release:`](/cli/release) | The releases of SPLENT itself, and the ones that stopped halfway |
| [`schedule:`](/cli/schedule) | The tasks a product runs on its own |
| [`clear:`](/cli/clear) | Logs, uploads and builds you no longer need |

A few commands have one word, such as [`login`](/cli/marketplace/login), [`doctor`](/cli/doctor) and [`version`](/cli/version). The [`make` targets](/cli/manage) run on your host, outside the CLI.
