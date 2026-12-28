---
layout: default
title: Feature state
parent: Sources of truth
grand_parent: Foundations
permalink: /foundations/sources-of-truth/feature-state
nav_order: 3
---

# Feature state (splent.manifest.json)
{: .no_toc }

## Table of contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

`<product>/splent.manifest.json` records whether each feature of your product is installed, migrated and active. The CLI and the app keep it for you, so never edit it. Read it with [`feature:status`](/cli/feature/status), whose output is in [Manifest](/foundations/feature-lifecycle/manifest).

```bash
splent feature:status
```

{: .note }
> The manifest never decides what loads. Every feature declared in `pyproject.toml` loads, whatever its recorded state.

---

## What it holds
{: #format }

```json
{
  "product": "sample_splent_app",
  "schema_version": "1",
  "updated_at": "2026-03-23T12:00:00Z",
  "features": {
    "splent_io/splent_feature_notes@v1.2.7": {
      "namespace": "splent_io",
      "name": "splent_feature_notes",
      "version": "v1.2.7",
      "mode": "pinned",
      "state": "declared",
      "declared_at": "2026-03-23T12:00:00Z",
      "installed_at": null,
      "migrated_at": null,
      "updated_at": "2026-03-23T12:00:00Z"
    }
  }
}
```

`version` is `null` for an editable feature, and `mode` follows the entry in `pyproject.toml`. `state` is `declared`, `installed`, `migrated`, `active` or `disabled`. [States](/foundations/feature-lifecycle/states) explains each one.

---

## What updates it
{: #when-it-is-updated }

| Operation | Change |
|-----------|--------|
| `feature:add`, `feature:attach` | Creates the entry as `declared` |
| `feature:remove`, `feature:detach` | Removes the entry |
| `product:resolve` | Removes entries `pyproject.toml` does not list, and adds a `declared` one for each missing feature |
| `00_install_features.sh` | Advances to `installed`, after checking with `pip show` |
| `db:upgrade`, `db:reset` | Advance to `migrated` |
| The app's start | Advances to `active` each feature at `migrated` or later, and each feature without migrations, once all have loaded. A failed start writes nothing |

The app updates the manifest only when the CLI is installed next to it. `doctor` cross-checks it against `pyproject.toml`.
