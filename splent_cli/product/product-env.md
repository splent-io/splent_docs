---
layout: default
title: product:env
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/env
nav_order: 6
---

# product:env
{: .no_toc }

Generate or merge `.env` files for the active product (and optionally its features).

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

# Development environment

Used during local development.

## Generate `.env` for the product

```
splent product:env --generate --dev
```


Creates:

```
<product>/docker/.env
```


From:

- `.env.dev.example` (preferred)
- `.env.example`

---

## Generate `.env` for product and all features

```
splent product:env --generate --all --dev
```


This:

1. Generates the product `.env`
2. Generates `.env` for every declared feature

Internally calls:

```
splent feature:env <feature> --generate --dev
```


---

## Merge feature variables into product `.env`

```
splent product:env --merge --dev
```


This command:

- Loads the product `.env`
- Reads `.env` files from all features
- Adds missing variables to the product `.env`

Product variables are **never overridden**.

---

# Production environment

Used for deployment environments.

## Generate `.env` for the product

```
splent product:env --generate --prod
```


Creates:

```
<product>/docker/.env
```


From:

- `.env.prod.example` (preferred)
- `.env.example`

---

## Generate `.env` for product and features

```
splent product:env --generate --all --prod
```


Generates `.env` for:

- the product
- every declared feature

---

## Merge feature variables into the product `.env`

```
splent product:env --merge --prod
```


The merge process:

1. Uses the product `.env` as the base
2. Reads `.env` files from features
3. Adds missing keys to the product `.env`
4. **Adjusts feature port variables** to avoid collisions (see below)

Existing product variables remain unchanged.

---

## Port offset (automatic port adjustment)

When merging feature `.env` files, SPLENT adds a **product-specific offset** to port variables to prevent collisions between multiple products running on the same host.

For full details, examples, and rules for feature authors, see [Port offset](/foundations/port-offset).

---

# Requirements

- A product must be selected:

```
splent product:select <product>
```


- The product must contain:

```
pyproject.toml
docker/
```