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


It creates this file.

```
<product>/docker/.env
```


From these templates.

- `.env.dev.example` (preferred)
- `.env.example`

---

## Generate `.env` for product and all features

```
splent product:env --generate --all --dev
```


This does the following.

1. Generates the product `.env`
2. Generates `.env` for every declared feature

Internally it calls the following.

```
splent feature:env <feature> --generate --dev
```


---

## Merge feature variables into product `.env`

```
splent product:env --merge --dev
```


This command does the following.

- Loads the product `.env`
- **Forces `SPLENT_ENV`** to match the target environment (`dev` or `prod`)
- Reads `.env` files from all features
- **Resolves `__FEATURE_HOST_DIR__`** placeholders in each feature's `.env` file to the real host path (so Docker Compose bind mounts work correctly)
- Adds missing variables to the product `.env`
- **Resolves `__PRODUCT__`** placeholders in the merged output to the actual product name

Product variables (other than `SPLENT_ENV`) are **never overridden**.

### Values with spaces are quoted

A generated value containing whitespace or `#` is written double-quoted
(`ABOUT_NAV_LABEL="Quiénes somos"`). Unquoted, a shell sourcing the file
stops right there and silently drops every variable after that line, while
docker compose and python-dotenv strip the quotes the same way the shell
does. Plain values stay bare, so existing files do not churn.

---

# Production environment

Used for deployment environments.

## Generate `.env` for the product

```
splent product:env --generate --prod
```


It creates this file.

```
<product>/docker/.env
```


From these templates.

- `.env.prod.example` (preferred)
- `.env.example`

---

## Generate `.env` for product and features

```
splent product:env --generate --all --prod
```


Generates `.env` for the following.

- the product
- every declared feature

---

## Merge feature variables into the product `.env`

```
splent product:env --merge --prod
```


The merge process.

1. Uses the product `.env` as the base
2. **Forces `SPLENT_ENV=prod`** in the merged output
3. Reads `.env` files from features
4. **Resolves `__FEATURE_HOST_DIR__`** in each feature's `.env` to the real host path
5. Adds missing keys to the product `.env`
6. **Resolves `__PRODUCT__`** placeholders to the actual product name
7. **Adjusts feature port variables** to avoid collisions (see below)

Existing product variables (other than `SPLENT_ENV`) remain unchanged.

---

## Port offset (automatic port adjustment)

When merging feature `.env` files, SPLENT adds a **product-specific offset** to port variables to prevent collisions between multiple products running on the same host.

For full details, examples, and rules for feature authors, see [Port offset](/foundations/port-offset).

---

# Requirements

- A product must be selected.

```
splent product:select <product>
```


- The product must contain the following.

```
pyproject.toml
docker/
```