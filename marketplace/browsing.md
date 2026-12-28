---
layout: default
title: Browsing the catalog
parent: SPLENT Marketplace
permalink: /marketplace/browsing
nav_order: 1
---

# Browsing the catalog
{: .no_toc }

---

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

## Introduction

The marketplace web app at [marketplace.splent.io](https://marketplace.splent.io) is a read-only view of the published index. Every card is a rendered feature contract, so what you read is what the feature's code declares. Each card also says which host the feature comes from.

---

## Finding a feature
{: #the-catalog }

The landing page is a grid of every indexed feature, with a search box and two filters.

| Filter | Values | Comes from |
|--------|--------|------------|
| Archetype | `full`, `light`, `service`, `config` | The contract, inferred from the source |
| Category | Such as `content`, `infrastructure`, `integration` | The `category` the author sets in the contract |

The search matches name, repository, description and tags. When the marketplace runs with a search engine, it switches to full-text search with fuzzy matching, and falls back to memory when the engine is away. That is a [soft dependency](/marketplace/architecture#dependency-kinds). [`marketplace:search`](/cli/marketplace/search) does the same offline.

---

## Reading a feature sheet
{: #the-feature-sheet }

| Section | Shows |
|---------|-------|
| What it provides | Routes, models, services, hooks, signals, commands, translations and Docker services |
| Hard requirements | The features that must be in the product. `feature:install` enforces them |
| Works better with | The optional dependencies, never enforced |
| Used by | The features that require this one |
| Collisions | Features that provide the same route, service or model, which cannot share a product unless the line puts them in an `alternative` group |
| Origin | The host the code lives on, such as `git.splent.io` or `github.com` |
| Distribution | The latest tag, the PyPI state and the repository |
| Install command | The [`feature:install`](/cli/feature/install) line to copy, with the host in front for a feature outside SPLENT's own forge |

[`feature:info`](/cli/feature/info) shows the same in the terminal.

A sheet's address is the feature's full address, the way pkg.go.dev names a package by its path. `/marketplace/github.com/acme/splent_feature_newsletter` and `/marketplace/splent-io/splent_feature_newsletter` are two different features. When only one feature carries a short name, `/marketplace/newsletter` opens it too.

---

## Trying a product
{: #products }

The **Products** page lists the applications built from the product lines. The page of a product is the `README.md` of its repository, with how to start it on your computer and how to put it in production, next to its line and its features. To change what it says, change that `README.md`. The marketplace shows it within the hour.

The relation goes both ways. A line shows the products built from it, and a feature the products that use it.

---

## Exploring product lines
{: #product-lines }

The **Product lines** page lists every line with its model, its mandatory and optional features and its `alternative` groups. When the marketplace offers its configurator, each line has a *Configure this line* button that opens [the configurator](/marketplace/configurator).
