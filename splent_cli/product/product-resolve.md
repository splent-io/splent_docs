---
layout: default
title: product:resolve
parent: Product Setup
grand_parent: SPLENT CLI
permalink: /cli/product/resolve
nav_order: 5
---

# product:resolve
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`product:resolve` links every feature your product declares into `<product>/features/`, cloning the pinned releases the cache does not have yet. It needs a selected product (`SPLENT_APP`). [`product:derive`](/cli/product/derive) runs it for you.

```bash
splent product:resolve --dev
```

```
  product:resolve  my_first_app

  Editable features (1)
    ✓  notes  workspace root  dev

  Pinned features (2)
    ✓  shop   v1.2.7  cached
    ✓  cache  v1.2.7  cloned

  Synced 3 features.
```

| Feature | Links to | The line says |
|---------|----------|---------------|
| Editable (no `@version`) | Its checkout at the workspace root | `workspace root` or `not found` |
| Pinned (`feature@version`) | `.splent_cache/features/<namespace>/<feature>@<version>/`, fetched from the forge when missing | `cached`, `cloned` or `clone failed` |

`dev` or `prod` marks a feature from an environment list.

It also removes the links no declared feature matches, updates the manifest, and brings the product's forge workflows in step with the features, as [`product:sync-template --ci`](/cli/product/sync-template) would.

---

## When a feature cannot be linked

The others are still linked, and the summary becomes `X of N features synced, K failed.` The exit code is 0 unless you pass `--strict`, which exits 1.

---

## Repairing a cached release

Every resolve compares the cached releases with their tag. A tracked file that differs, in content or in mode, is restored, and the line says `restored N file(s) to the release`. Untracked files are left alone.

For a cache that is beyond repair, clone every pinned release again.

```bash
splent product:resolve --force
```

---

## A feature with its own shell
{: #own-shell }

A feature that ships `templates/base_template.html`, such as `hub_shell`, draws the pages of the product. `product:resolve` then deletes what `product:create` wrote for that, which would hide it: `base_template.html`, `app.js`, `app.css` and the error pages the feature also has.

If you have changed your `base_template.html`, everything stays and your page is the one in use.

---

## Reference

| Option | Description |
|--------|-------------|
| `--dev` | Resolve the base list plus `features_dev` |
| `--prod` | Resolve the base list plus `features_prod` |
| `--strict` | Exit 1 when a feature could not be linked |
| `--force` | Delete each cached release and clone it again, asking for each folder |
| `-y`, `--yes` | Do not ask with `--force` |

Without `--dev` or `--prod` it uses `SPLENT_ENV`, and `dev` when that is unset.
