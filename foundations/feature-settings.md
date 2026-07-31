---
layout: default
title: Feature settings
parent: Foundations
permalink: /foundations/feature-settings
nav_order: 12
---

# Feature settings
{: .no_toc }

A feature declares the variables it reads, and their defaults, in its own `pyproject.toml`. A product declares only the ones it decides differently. Neither writes them into a `.env`.
{: .fs-4 .fw-300 }

<details open markdown="block">
  <summary>Table of contents</summary>
  {: .text-delta }
- TOC
{:toc}
</details>

---

## Why it exists

A product's `docker/.env.example` is about infrastructure: where the database is, which port it listens on, what the app is called. Feature settings used to end up in there too, and that had two consequences.

The product carried variables it had no opinion about. A wiki that was perfectly happy with `SEARCH_PATH=search` still had to state it, so reading the file told you nothing about what that product had actually decided.

And a feature with no container had nowhere to state a default at all. `.env.example` lives under `docker/`, which only exists for features that bring a service. Features without one were creating an empty `docker/` directory containing a single `.env.example` and no compose file, just to have somewhere to put settings.

Both sides now declare in their own `pyproject.toml`, which is versioned, reviewed, and already the file that describes the feature.

---

## A feature declares

```toml
# splent_feature_search/pyproject.toml

[tool.splent.config]
# The word the search is served under.
SEARCH_PATH = "search"
# Candidates taken from each source, per source rather than in total.
SEARCH_LIMIT = 20
# Whether the header carries a search box.
SEARCH_NAV = true
# What the empty box invites a reader to do. Empty means the feature's own
# translated default.
SEARCH_PLACEHOLDER = ""
```

The value is the default, so the block doubles as the list of what the feature reads. Keep it in step with `config.py`: a default written here that disagrees with the `os.getenv` fallback is a setting whose behaviour depends on whether the merge has run.

Declare the variable even when its default is empty. An empty default still tells a reader the knob exists, which is the difference between a setting and a secret.

---

## A product decides

```toml
# egc_wiki/pyproject.toml

[tool.splent.config]
SITE_NAME = "egc.us.es"
SEARCH_PLACEHOLDER = "es:Buscar en esta wiki|en:Search this wiki"
AUTH_LOGIN_LAYOUT = "public_base.html"
COURSES_NAME_PREFIX = "EGC"
```

Only the differences. A product that agrees with a feature's default says nothing, and its file stays short enough to read as a statement of intent.

---

## Precedence

Weakest first.

| Source | Who owns it |
|--------|-------------|
| feature `docker/.env.example` | the feature, for settings that sit next to its compose file |
| feature `[tool.splent.config]` | the feature |
| product `[tool.splent.config]` | the product |
| product `.env.<env>.example` | the deployment |

A feature that states the same default in both of its own files is saying it twice; the `pyproject` wins, because that is where a product's override sits and the two should be readable side by side.

The product's env file is the last word. `product:env --merge` rebuilds `.env` from `.env.<env>.example` every run, so that example is where a value gets forced when a particular deployment needs it forced, whatever any `pyproject` says.

---

## Types

An env file has no types, so values are stringified on the way in.

| TOML | Reaches the environment as |
|------|----------------------------|
| `"cursos"` | `cursos` |
| `20` | `20` |
| `true` | `true` |
| `false` | `false` |
| `["Teoría", "Prácticas"]` | `Teoría,Prácticas` |

`true` and `false` become the words every SPLENT `config.py` already parses, so nothing in a feature needs to change to read a boolean declared this way.

---

## Ports

A key ending in `_HOST_PORT` gets the product's [port offset](/foundations/port-offset), exactly as it would if it came from a `.env.example`. A port declared in a `pyproject` collides between two products just as readily as one declared anywhere else.

---

## Where it is read

Both paths, and they agree by construction.

- `splent product:env --merge` for development, writing `docker/.env`.
- `splent product:build` for deployment, writing `docker/.env.deploy.example`.

A deploy template that disagreed with dev would only be discovered in production. This is the reason the two commands share the same precedence rules.

---

## Checking what a product decided

```bash
splent product:env --merge --dev
```

```
  product  resolved __PRODUCT__ in 1 variable(s) → egc_wiki
  declared 19 default(s) from feature pyprojects
  product  9 value(s) this product decides
  ports    adjusted 1 feature port(s) (+281)
```

Nine values is a number worth reading. A product that decides forty things about its features is usually a product that has copied defaults it agrees with.

---

## What stays in the env file

{: .important }
> Secrets, hostnames, ports, paths tied to a volume, and anything that differs between machines. `pyproject.toml` is committed; `docker/.env` is not.

`ARCHIVE_DIR` is the example worth keeping in mind. In development it is a plain path and belongs in the product's `[tool.splent.config]`. In production it is also the mount target of a named volume declared in `docker-compose.prod.yml`, so it stays in `.env.prod.example` next to the volume it has to match, and wins there.
