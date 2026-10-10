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


It creates this file, unless it already exists (then it is left alone).

```
<product>/docker/.env
```


From these templates.

- `.env.dev.example` (preferred)
- `.env.example`

When neither template exists, it prints `product  no .env template found in <docker dir>` and creates nothing.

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

If the env file of any feature cannot be generated, the command prints `<n> created, <m> failed` and exits 1, so `product:derive` stops.

---

## Merge feature variables into product `.env`

```
splent product:env --merge --dev
```


This command does the following.

- Rebuilds `<product>/docker/.env` from the product template (`.env.dev.example`, otherwise `.env.example`, otherwise the existing `.env`). Values edited by hand in `.env` are therefore replaced by the template's; change the template instead.
- **Forces `SPLENT_ENV`** to match the target environment (`dev` or `prod`)
- **Sets `SPLENT_NETWORK`** to the product's own Docker network
- For each declared feature, creates the feature's `docker/.env` from its template if missing, and **resolves `__FEATURE_HOST_DIR__`** in it to the real host path (so Docker Compose bind mounts work correctly)
- Adds the feature variables missing from the product `.env`, applying the port offset to port variables
- Applies what the features declare under `[tool.splent.config]` in their `pyproject.toml`, then what the product declares under its own `[tool.splent.config]`
- **Resolves `__PRODUCT__`** placeholders in the merged output to the actual product name

`pyproject.toml` is read before anything is written, so an invalid one leaves `docker/.env` (or `deploy/.env`) as it was. `SPLENT_ENV`, `SPLENT_NETWORK`, the product's `[tool.splent.config]` and `__PRODUCT__` are applied even when no features are declared.

From weakest to strongest, the layers are feature `docker/.env.example`, feature `[tool.splent.config]`, product `[tool.splent.config]` and product `.env.<env>.example`. A key stated in the product's own env template is never overridden. The two exceptions are keys the CLI always sets itself, `SPLENT_ENV` (the target environment) and `SPLENT_NETWORK` (the product's own Docker network, derived from the product name).

### Values the shell would misread are quoted

A generated value containing whitespace, `#` or a character the shell reads
as syntax (`<`, `>`, `|`, `&`, `;`, `(` or `)`) is written double-quoted
(`ABOUT_NAV_LABEL="Quiénes somos"`, `AUTODEPLOY_SECRET="<SET>"`). Unquoted, a
shell sourcing the file stops right there and silently drops every variable
after that line, and a bare `<SET>` is a redirection that stops it outright.
`product:restart` sources the file with bash before it starts the app, so
such a line kept the app from starting at all. docker compose and
python-dotenv strip the quotes the same way the shell does. Plain values
stay bare, so existing files do not churn.

A value that starts or ends with a quote is quoted too. Inside the quotes,
backslashes and double quotes are escaped (`\\` and `\"`), and reading the
file back undoes exactly that, so a value survives any number of rewrites
unchanged.

---

# Production environment

Used for deployment environments.

## Generate `.env` for the product

```
splent product:env --generate --prod
```


It creates this file, unless it already exists (then it is left alone). Note that it is the same `docker/.env` the dev mode generates.

```
<product>/docker/.env
```


From these templates.

- `.env.prod.example` (preferred)
- `.env.example`

When neither template exists, it prints `product  no .env template found in <docker dir>` and creates nothing.

---

## Generate `.env` for product and features

```
splent product:env --generate --all --prod
```


Generates `.env` for the following.

- the product
- every declared feature

If the env file of any feature cannot be generated, the command prints `<n> created, <m> failed` and exits 1.

---

## Merge feature variables into the product `.env`

```
splent product:env --merge --prod
```


The merge is the same as in dev, with four differences.

1. The base template is `.env.prod.example` (otherwise `.env.example`).
2. The result is written to `<product>/deploy/.env`, the settings of the [deploy bundle](/cli/product/deploy#the-deploy-bundle), not to `docker/.env`, so a `--prod` merge never overwrites the development `.env`. A deployment made before the bundle has its `docker/.env.deploy` moved to `deploy/.env` first, with every value in it, as `product:deploy` does.
3. An existing `deploy/.env` is merged with the same three-way merge `product:deploy` uses. Every value the operator set is kept, and a value the template changed that the operator never touched is updated (see [Environment sync strategy](/cli/product/deploy#environment-sync-strategy)). The previous file is saved as `deploy/.env.bak`, the merged template is recorded in `deploy/.env.base`, and all three files are written with mode 0600.
4. The optional production settings the file does not set (`SPLENT_TRUSTED_PROXIES`, `GUNICORN_WORKERS`, `GUNICORN_TIMEOUT`, `SPLENT_COOKIE_SECURE`, `SPLENT_IMAGE`, `SPLENT_WEB_PORT`, `SPLENT_DB_PORT`, `MAX_CONTENT_LENGTH`) are appended commented out with their explanation, and one the operator uncommented is kept, exactly as `product:build` and `product:deploy` write them. See [Environment files](/foundations/sources-of-truth/env-files#optional-settings-in-deployenv).

The template here is the product's own `.env.prod.example` merged with the features, not the `deploy/.env.example` that `product:build` writes. A secret the templates write as `<SET>` stays `<SET>` until the operator, or `product:deploy`, fills it in.

`SPLENT_ENV=prod` and `SPLENT_NETWORK` are always set.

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