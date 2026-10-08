---
layout: default
title: feature:discard
parent: Feature Lifecycle
grand_parent: SPLENT CLI
permalink: /cli/feature/discard
nav_order: 10
---

# feature:discard
{: .no_toc }

Delete the editable copy of a feature, the working copy at the workspace root.

---

## Usage

```
splent feature:discard <feature_name> [--namespace <namespace>]
```

### Example

```
splent feature:discard notepad
```

With explicit namespace.

```
splent feature:discard notepad --namespace splent_io
```

---

## Description

This command does the following.

- Removes only the working copy at `<workspace>/<feature_name>/`, where `feature:create`, `feature:unlock` and `feature:install --editable` put it.
- Scans all products in the workspace to detect if any product declares the feature in editable mode (no `@version`).
- If the feature is in use, asks for confirmation before deleting.
- Keeps all versioned snapshots (`feature@version`) in `.splent_cache/` intact.

This is intended to clean up local development copies safely. Discarding a working copy with unpushed commits loses them, so check `feature:git <feature> status` first. See [Editable and pinned features](/foundations/editable-and-pinned) for where each kind lives.

---

---

## Requirements

- A product must be selected (`SPLENT_APP` set).
