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

`feature:env` shows or creates the `.env` in a feature's `docker/` folder, in the copy the product runs.

```bash
splent feature:env splent-io/splent_feature_notes --dev
```

```
📍 Feature: splent-io/splent_feature_notes@v1.2.0
🔗 Symlink: /workspace/my_first_app/features/splent_io/splent_feature_notes@v1.2.0 → /workspace/.splent_cache/features/splent_io/splent_feature_notes@v1.2.0
🧾 Env file: (not created)
```

```bash
splent feature:env splent-io/splent_feature_notes --generate --dev
```

```
📄 Created splent-io/splent_feature_notes@v1.2.0/docker/.env from .env.dev.example
```

It copies `docker/.env.<env>.example`, or `docker/.env.example` when there is none for that environment. An existing `.env` is never overwritten.

---

## Reference

Write the feature as the product's `pyproject.toml` does, namespace included. The match is on the start of each entry.

| Option | Description |
|--------|-------------|
| `--generate` | Create `docker/.env`. Without it, only print the paths |
| `--dev` | Use the development features lists and template |
| `--prod` | Use the production features lists and template |

Without `--dev` or `--prod` it uses `SPLENT_ENV`, and stops when that is unset too.

It exits 1 when the feature is not declared, has no symlink (run [`product:resolve`](/cli/product/resolve)) or has no `docker/` folder. It needs a selected product (`SPLENT_APP`).

To build the product's `.env` from its features, use [`product:env`](/cli/product/env).
