---
layout: default
title: Ecosystem
parent: SPLENT CLI
has_children: true
permalink: /cli/ecosystem
nav_order: 13.5
---

# Ecosystem
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

These commands look after everything published at once, the features, the lines and the products, instead of one of them.

| Command | What it does |
|---------|--------------|
| [`ecosystem:status`](/cli/ecosystem/status) | Shows what everything published was proven with, and what is behind |
| [`ecosystem:release`](/cli/ecosystem/release) | Brings the features to the newest framework and releases the ones that pass |
| [`ecosystem:upgrade`](/cli/ecosystem/upgrade) | Has the lines and products that are behind catch up |

---

## The order
{: #order }

A new framework reaches a product through its features and its line.

1. `ecosystem:status` says what is behind.
2. `ecosystem:release` releases the features that pass with the new framework.
3. `ecosystem:upgrade` tests the lines with what is new. Each one publishes the versions that pass.
4. `ecosystem:upgrade` again, once those releases are out, opens a pull request in each product. [Publishing it](/cli/product/release) is up to you.

The [CI of a line](/cli/spl/ci) and the one of a product do steps 3 and 4 on their own, every hour and every day.
