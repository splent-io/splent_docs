---
layout: default
title: product:derive
parent: Working with products
grand_parent: SPLENT CLI
permalink: /cli/product/derive
nav_order: 16
---

# product:derive
{: .no_toc }

Full SPL product derivation pipeline — sync, configure, build and launch the active product in one command.

---

## Usage

```
splent product:derive --dev
```

---

## Options

| Option | Description |
|--------|-------------|
| `--dev` | Derive in development mode. |
| `--prod` | Not yet available. |

---

## Description

`product:derive` is the super-command for product derivation in the SPLENT Software Product Line methodology. It runs the following steps in sequence:

| Step | Command | Description |
|------|---------|-------------|
| 1 | `product:sync` | Download and cache all versioned features declared in `pyproject.toml`. |
| 2 | `product:env --generate --all --dev` | Generate `.env` files for the product and all its features. |
| 3 | `product:env --merge --dev` | Merge feature environment variables into the product `.env`. |
| 4 | `product:up --dev` | Start all Docker Compose stacks (features + product). |
| 5 | `product:run --dev` | Run the product entrypoint inside its main container. |
| 6 | `product:port` | Display the running service ports and URLs. |

If any step fails, the pipeline stops at that point.

---

## Requirements

- `SPLENT_APP` must be set.
- Docker must be available.
- The product must contain `pyproject.toml` and a `docker/` directory.

---

## Notes

- `--prod` derivation is planned for a future release.
- Individual steps can always be run separately if you need finer control.
