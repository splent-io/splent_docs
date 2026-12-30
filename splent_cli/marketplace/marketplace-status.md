---
layout: default
title: marketplace:status
parent: Marketplace
grand_parent: SPLENT CLI
permalink: /cli/marketplace/status
nav_order: 1.7
---

# marketplace:status
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`marketplace:status` shows the framework and the CLI every published feature, line and product was proven with, and what is behind.

```bash
splent marketplace:status
```

```
  marketplace:status
  The newest are framework 1.47.0 and CLI 1.95.2

  Lines, with the framework and the CLI of their release
    shop_spl  1.1.0  1.47.0  1.95.2  up to date
    wiki_spl  1.1.1  1.46.0  1.95.2  2 behind
      framework 1.46.0 -> 1.47.0
      theme v0.19.0 -> v0.20.0

  Products, with the release each one follows
    first_app   v0.2.0  shop_spl 1.1.0  1.47.0  1.95.2  up to date
    first_wiki  v0.4.0  wiki_spl 1.1.0  1.46.0  1.95.2  wiki_spl is at 1.1.1

  Features behind in a line
    theme  v0.20.0  1 of 2 lines have an older one

  91 of 92 features have their newest version in every line that uses them
```

It reads the marketplace index and PyPI, and changes nothing.

---

## What proven means
{: #proven }

Every configuration in a [release of a line](/foundations/line-releases) was tested with one framework, one CLI and one version of each feature. A feature is proven with those of the releases that have it. The `splent_framework>=` of its `pyproject.toml` is only the oldest one it accepts.

---

## What it says
{: #says }

| It says | What to do |
|---------|------------|
| `N behind`, in a line | Something newer is published. The line takes it in its [next release](/cli/spl/ci) |
| `does not pass`, next to a version | The line [tested it and left it out](/cli/spl/release#publish), and that is the first test it breaks |
| `N not in a release`, in a line | The feature is in the model and the newest release does not have it yet |
| `LINE is at X`, in a product | [`product:upgrade`](/cli/product/upgrade) moves it to that release |
| `follows no release of its line` | The product pins its features one by one. [Move it to a release](/foundations/line-releases) |
| `has versions of its own` | The product changed a version its release fixes |
| `in no release of a line` | Nobody has tested the feature together with others |

---

## Options

| Argument / Option | Description |
|-------------------|-------------|
| `NAME` | Only this feature, line or product, with what concerns it |
| `--all` | List what is up to date too, and everything a line is behind on |
| `--json` | Print it as JSON |
