---
layout: default
title: feature:env
parent: Feature Development
grand_parent: SPLENT CLI
permalink: /cli/feature/env
nav_order: 6
---

# feature:env
{: .no_toc }

Manage `.env` files for a feature (based on the feature symlink inside the active product).

---

## Usage

Show resolved paths / status.

```
splent feature:env <feature_name>
```

Generate the feature `.env`.

```
splent feature:env <feature_name> --generate --dev
```

or

```
splent feature:env <feature_name> --generate --prod
```

### Example

```
splent feature:env splent_feature_auth --generate --dev
```

---

## Description

This command does the following.

- Reads the active product `pyproject.toml` and locates the matching feature entry (including version if present).
- Resolves the feature symlink in `<product>/features/`.
- Works with the feature `docker/` directory.
- When `--generate` is used, creates `docker/.env` from these sources.
  - `.env.<env>.example` if present (`dev` or `prod`)
  - otherwise `.env.example`

If `--dev` / `--prod` is not provided, it uses `SPLENT_ENV=dev|prod`, and stops if neither is set (also when only showing the status). An existing `docker/.env` is never overwritten.

{: .note }
The feature is matched against the **beginning** of each entry in `pyproject.toml`, so pass it as the entry is written, namespace included (for example `splent_io/splent_feature_auth`). A bare `splent_feature_auth` matches only entries written without a namespace.

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
- The feature must be declared in the product and linked under `<product>/features/`.
- The feature must contain a `docker/` directory.