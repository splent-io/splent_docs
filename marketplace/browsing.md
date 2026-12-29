---
layout: default
title: Browsing the catalog
parent: SPLENT Marketplace
permalink: /marketplace/browsing
nav_order: 1
---

# Browsing the catalog
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

[marketplace.splent.io](https://marketplace.splent.io) shows the published index. What you read about a feature comes from its contract, generated from its code.

---

## Finding a feature
{: #the-catalog }

The landing page lists every indexed feature, with a search box and two filters. The search matches name, repository, description and tags.

| Filter | Values | Comes from |
|--------|--------|------------|
| Archetype | `full`, `light`, `service`, `config` | The contract, inferred from the source |
| Category | Such as `content`, `infrastructure`, `integration` | The `category` the author sets in the contract |

[`marketplace:search`](/cli/marketplace/search) does the same in the terminal, also offline.

---

## Reading a feature sheet
{: #the-feature-sheet }

| Section | Shows |
|---------|-------|
| What it provides | Routes, models, services, hooks, signals, commands, translations and Docker services |
| Hard requirements | The features that must be in the product. `feature:install` enforces them |
| Works better with | The optional dependencies, never enforced |
| Used by | The features that require this one |
| Collisions | Features that provide the same route, service or model. They cannot share a product unless the line puts them in an `alternative` group |
| Origin | The host the code lives on, such as `git.splent.io` or `github.com` |
| Distribution | The latest tag, the PyPI state and the repository |
| Install command | The [`feature:install`](/cli/feature/install) line to copy, with the host in front for a feature outside SPLENT's own forge |

[`feature:info`](/cli/feature/info) shows the same in the terminal.

The address of a sheet is the full address of the feature, so `/marketplace/github.com/acme/splent_feature_newsletter` and `/marketplace/splent-io/splent_feature_newsletter` are two different features. When only one feature has a short name, `/marketplace/newsletter` opens it too.

---

## Trying a product
{: #products }

The **Products** page lists the applications built from the product lines. A product's page shows the `README.md` of its repository, with how to start it and how to put it in production, next to its line and its features. A change to that `README.md` shows within the hour.

The page of a line lists the products built from it, and the page of a feature the products that use it.

---

## Exploring product lines
{: #product-lines }

The **Product lines** page lists every line with its model, its mandatory and optional features and its `alternative` groups. *Configure this line* opens [the configurator](/marketplace/configurator), when the marketplace has it installed.

### The releases of a line
{: #releases }

A line with [releases](/foundations/line-releases) shows the newest one, and the button opens the list. Each release says which features are new, which moved and from what version, which left, and the products that follow it. The page of a product says the release it follows, and the newest one when it is behind.
