---
layout: default
title: What belongs in a line
parent: Foundations
permalink: /foundations/line-scope
nav_order: 18
---

# What belongs in a line
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

A line stays useful while everything in it is used and its products move together. These rules keep it that way.

| Question | Rule |
|----------|------|
| What goes in? | A feature that a real product of the line uses, or is about to use |
| What stays in the product? | What only that product needs. It goes in the line when a second product asks for it |
| What goes out? | A feature that no product has had for two releases. It stays on the forge |
| Which versions does a product have? | The ones of [the release](/foundations/line-releases) it follows. A version of its own is for something urgent, until the line has it |
| Who decides? | The owner of the line, who merges its releases |
| When can something break? | Only in a major release, with the steps for the products written down |

---

## The owner
{: #owner }

Write the forge account of the owner in the `metadata.toml` of the line.

```toml
[spl]
name = "my_spl"
owner = "ana"
```

The workflow of [`spl:ci`](/cli/spl/ci) assigns each release to that account.

---

## What needs a look
{: #look }

[`spl:release`](/cli/spl/release) lists what is out of the rules, and the weekly pull request has the same list.

```
  In no product
    captcha

  Not at the release of the line
    first_app has its own search v0.6.0
    second_app is at 1.1.0
    third_app follows no release
```

| It says | Do this |
|---------|---------|
| `In no product` | Take the feature out of the model, unless a product is about to use it |
| `has its own` | Move the product with `splent product:upgrade` once the line has that version |
| `is at` | Merge the pull request that its weekly workflow opens |
| `follows no release` | Run `splent product:upgrade my_spl` in the product |

The products are the ones in the marketplace. The list stops nothing, so the release goes on.
