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

Shows or creates the `.env` in a feature's `docker/` directory, for a feature the selected product declares. It reaches the feature through its symlink under `<product>/features/`, so it works on the copy the product runs, editable or pinned.

---

## Example

```bash
splent feature:env splent-io/splent_feature_notes
splent feature:env splent-io/splent_feature_notes --generate --dev
```

Pass the feature as the product's `pyproject.toml` writes it, namespace included. The name is matched against the beginning of each entry, so a bare `splent_feature_notes` matches only an entry written without a namespace.

## Options

| Option | Description |
|--------|-------------|
| `--generate` | Create `docker/.env`. Without it the command prints the entry, the symlink and the `.env` path. |
| `--dev` | Use the development features and template. |
| `--prod` | Use the production features and template. |

Without `--dev` or `--prod` it uses `SPLENT_ENV`, and stops when that is not set either, also when only showing the paths.

---

## What it does

1. Finds the feature's entry in the product's `pyproject.toml`, version included.
2. Resolves its symlink in `<product>/features/<namespace>/`.
3. With `--generate`, copies `docker/.env.<env>.example` to `docker/.env`, or `docker/.env.example` when there is no file for that environment. An existing `docker/.env` is never overwritten.

## Requirements

- A selected product (`SPLENT_APP`) that declares and links the feature.
- A `docker/` directory in the feature.
